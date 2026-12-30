"""Did an exported part move by the wanted number of semitones, at every note? Needs Python 3 and ffmpeg.

usage: check_key.py before.wav[@BAR1] after.wav[@BAR1] --midi song.mid --track NAME --bpm 120 --shift -2
before.wav is the export of the same part in the old key, after.wav in the new one. BAR1 is where bar 1 begins in that
file, in seconds; an export that starts at a region in bar 24 of 120 BPM is after.wav@-46
--midi    the notes in the old key. Only their times are used, so it works for chords and drums too
--shift   semitones, negative is lower. 0 for the parts that must stay as they are, such as drums
At every moment where notes begin, the levels of all semitones are compared between the two files, for every move from -14
to +14. Listed: moments where another move than the wanted one fits best, where no move fits (another sound: a transposed
drum part plays other drums), and where after.wav alone is silent.
Exit status: 0 all moved as wanted, 1 some did not, 2 the input could not be used, or the wanted move cannot be told from the
others at half of the moments (noise without a pitch).
Loudness and tone are not judged. Listen to the new key once: a filter or an effect that does not follow the notes sounds different.
"""
import argparse, collections
from midi_notes import read_midi, stop
from sound import hertz, load, must_reach, place, source, spread_out, tone

LOW, HIGH, REACH = 28, 112, 14      # semitones: the range that is measured, and the farthest move that is tried
WINDOW, SHORT = .2, .06             # seconds after a note
DEPTH = 40                          # dB: anything further below the loudest semitone of this note counts as silence
CLEAR = 1.5                         # dB, mean over the sounding semitones: the best move must fit better than any other by this
FAR = 8                             # dB, mean over the sounding semitones: no move fits (the right one: up to 4)
QUIET = -100                        # dB, loudest semitone: nothing sounds

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("before"); parser.add_argument("after"); parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--shift", type=int, required=True)
args = parser.parse_args(); beat, tracks = 60 / args.bpm, read_midi(args.midi)
if abs(args.shift) >= REACH: stop(f"--shift must be smaller than {REACH}")
notes = tracks.get(args.track) or stop(f"no notes in {args.track}; tracks: {', '.join(name for name in tracks if tracks[name])}")
times = sorted({start for start, *_ in notes}); sounds = [load(*source(text)) for text in (args.before, args.after)]
for text, sound in zip((args.before, args.after), sounds): must_reach(sound, times[-1] * beat, text)

def profile(sound, at, size):
    row = [max(tone(side, at, size, hertz(pitch)) for side in sound) for pitch in range(LOW, HIGH + 1)]; top = max(row)
    return top, [max(0, level - top + DEPTH) for level in row]

def fit(k):
    at = times[k] * beat + .005; size = max(SHORT, min(WINDOW, (times[k + 1] - times[k]) * beat - .005 if k + 1 < len(times) else WINDOW))
    size = round(size, 2); (loud, old), (new_loud, new) = (profile(sound, at, size) for sound in sounds)
    if loud < QUIET: return None
    if new_loud < loud - DEPTH: return "silent"
    gaps = {}
    for move in range(-REACH, REACH + 1):
        pairs = [(old[i], new[i + move]) for i in range(REACH, len(old) - REACH)]
        gaps[move] = sum(abs(a - b) for a, b in pairs) / max(1, sum(a > 0 or b > 0 for a, b in pairs))     # only where one of them sounds
    return gaps

found, told, bad = spread_out(fit, range(len(times))), 0, []
for at, gaps in zip(times, found):
    if gaps is None: continue
    if gaps == "silent": told += 1; bad.append((at, "silent")); continue
    best, second = sorted(gaps, key=gaps.get)[:2]
    if gaps[best] > FAR: bad.append((at, "another sound"))
    elif gaps[second] - gaps[best] < CLEAR: continue
    elif best != args.shift: bad.append((at, f"moved by {best:+d}"))
    told += 1
heard = sum(gaps is not None for gaps in found)
if not heard: stop(f"{args.before}: silent at the notes of {args.track}, check BAR1")
if told * 2 < heard: stop(f"{args.track}: the move can be told at {told} of {heard} moments only: too much noise without a pitch for this check")
rows = []
for at, what in bad:                # neighbours with the same finding become one line
    if rows and rows[-1][2] == what and at - rows[-1][1] <= 16: rows[-1][1:4:2] = at, rows[-1][3] + 1
    else: rows.append([at, at, what, 1])
for first, last, what, count in rows[:20]: print(f"{place(round(first * 4))} to {place(round(last * 4))}: {what}, {count} moments")
if len(rows) > 20: print(f"and {len(rows) - 20} more places")
kinds = ", ".join(f"{count} {what}" for what, count in collections.Counter(what for _, what in bad).most_common(6))
print(f"{args.track}: {heard} of {len(times)} moments sound in the old key, {heard - told} cannot be told, " + (f"{len(bad)} did not move by {args.shift:+d}: {kinds}" if bad else f"all others moved by {args.shift:+d}"))
raise SystemExit(1 if bad else 0)
