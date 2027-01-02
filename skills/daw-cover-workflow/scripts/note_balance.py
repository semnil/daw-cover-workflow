"""Is every note of one part as loud as in the original? Looked at inside the whole mix, the note itself and its overtones. Needs Python 3 and ffmpeg.

usage: note_balance.py no-voice.wav[@BAR1] mix.wav[@BAR1] --part part.wav[@BAR1] --midi song.mid --track NAME[,NAME] --bpm 120
                       [--voice TRACK,TRACK] [--bars 9-40] [--louder DB] [--notes]
For the time after the user has said that known differences are to be corrected. It is no reason to begin with single notes on your own.
no-voice.wav  the original without its voice
mix.wav       all of your own parts together, from mix_parts.py. part.wav is one of the files it was made from. Fader and pan need not be given: how
              loud the part is in the mix, left and right, is calculated, within about half a dB. An effect on the whole mix has to be off.
              Compare the first line with the fader: another track with the same notes and the same instrument is counted in, and the level
              comes out too high
BAR1          where bar 1 begins in that file, in seconds. The same mistake in all of them is not noticed if it is two beats or less, or less than
              the length of the notes
--track       the part; with commas if it is split into tracks that are added up in part.wav
--voice       the tracks that hold the melody of the voice. A note that the voice sings too is not judged: taking the voice away left a hole or a rest of it
--louder      how much mix.wav is raised before comparing. Left out, it is made as loud as the original over the whole song, also with --bars
--notes       list all notes to change, not only the 40 that are farthest away
All numbers are dB, mix minus original. For every pitch the middle of its judged notes: over the whole note ("all"), at its beginning and from 0.3 s on
("start", "later"), and for the overtones 2 to 10 together, as the ear weighs them ("over"). "apart" is how far the notes of that pitch lie from their middle.
  One pitch stands out from those beside it: the habit of the instrument. An EQ at its Hz mends it. Try that by calculation first
  Only "later" differs: the sound fades otherwise. Neither an EQ nor the strength of the notes mends that
  "over" differs at most pitches: the tone. An EQ or another sound
Then the notes to change. "second" counts from bar 1, "share" is the part against everything else at that pitch (30: alone), "move" how much louder the note
should be. A note is listed if it is 2 dB or more away and the part has a say there (share above -5 dB). "move" is 70 % of what is missing, of which no more
than 8 dB up and 7 dB down count: every note changes what the others meet. No move: only its overtones are more than 5 dB too strong or too weak.
Not judged: too high (above 7300 Hz); silent, where part.wav plays nothing: a key that only switches the instrument, a note that is missing in the
export, or a wrong --bpm or BAR1; sung; covered by the other parts; faint, 20 dB below the middle of the notes in the original; contradictory, where
the mix is too loud although the part is too soft, or the other way round, because two parts cancel each other. A note that is missing or too many in
the original is not found here: run check_notes.py and only_one_sounds.py first.
The last line is what the calculation expects after these moves. Turn dB into the strength of a note by the instrument's own curve, which has to be
measured first. Written for 4/4 and one tempo, like the other scripts with --bpm.
The limits were chosen with one song. Its user accepted the corrected version, but did not compare it with the one before.
Exit status: 0 no note to change, 1 some are listed or silent, 2 nothing could be judged, or the input could not be used, such as notes that are not where
part.wav plays them: a wrong --bpm or BAR1.
"""
import sys; sys.dont_write_bytecode = True
import argparse, math, statistics
from equal_loud import loudness, numbers, rhythm, runs_with
from midi_notes import pitch_name, read_midi, stop
from sound import RATE, bars_of, decibel, dot, ear, hertz, load, must_reach, power, source, spectrum, spread_out

SIZES, APART = (1280, 2560, 5120, 10240, 20480), 34      # samples measured at once; so many cycles of a note tell it from the next semitone
SKIP, TAIL, START, SPOTS = .005, .05, .3, 12             # seconds left out at the start of a note, added after its end, and until "later"; places looked at in a long note
NEAR, TOP, OVERTONES = .03, .475, range(2, 11)           # half of the width of a tone as a ratio; highest frequency as a share of the samples in a second
SAY, FAINT, SUNG = -5, 20, .3                            # dB of the part against the rest; dB below the middle note of the original; share of a note that the voice sings too
LEAST, PART, UP, DOWN, LEFT = 2, .7, 8, 7, 9             # dB that are left alone; share moved at once; most dB that count up and down; the part has to fill at least what lies this many dB below the original
SMALL, LINES = 1, 40                                     # dB: a smaller move is not worth it; lines printed without --notes
OVER, LEADS = 5, 0                                       # dB: overtones; the part must be as loud as the rest there
PIECE, STEADY = 5, 1                                     # seconds, and dB by which the level of the part in the mix may differ between such pieces
MANY, AROUND, STEP, SLOW, BETTER = 60, 8, .25, 2, 1.5    # notes tried at other places; beats: farthest, between two, and by how much a sound that swells may come late; dB by which another place has to fit better
RING, LEAST_ROWS, SILENT = 1, .25, 60                    # beats for which a note may ring on; share of the notes that another place has to be judged by; dB below the loudest moment of the part where it plays nothing

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("mix"); parser.add_argument("--part", required=True); parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--voice", default=""); parser.add_argument("--bars", type=bars_of); parser.add_argument("--louder", type=float); parser.add_argument("--notes", action="store_true")
args = parser.parse_args()
if not args.bpm > 0: stop("--bpm must be above 0")
beat, tracks = 60 / args.bpm, read_midi(args.midi); names, voices = ([name for name in text.split(",") if name] for text in (args.track, args.voice))
for name in names + voices: tracks.get(name) or stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}")
notes = {(round(start, 3), pitch): (start, length, pitch, velocity) for name in names for start, length, pitch, velocity in tracks[name] if not args.bars or int(start // 4) + 1 in args.bars}
notes = [notes[key] for key in sorted(notes)] or stop(f"no note of {args.track} in these bars"); sung = [note for name in voices for note in tracks[name]]

files = [source(text) for text in (args.original, args.mix, args.part)]; original, mix, part = sounds = [numbers(load(*file), file[0]) for file in files]
for sound, (path, _) in zip(sounds, files): must_reach(sound, max(start for start, *_ in notes) * beat, path)
runs_with(rhythm(mix), rhythm(original), files[1][0], files[0][0])

def inside(mine, whole):
    """How strong one side of the part is in the same side of the mix, measured in pieces: what the other parts add to it by chance goes up as often as down"""
    size, step = min(len(mine), len(whole)), PIECE * RATE; pairs = [(mine[at:at + step], whole[at:at + step]) for at in range(0, size, step)]
    return [dot(a, b[:len(a)]) / dot(a, a) for a, b in ((a[:len(b)], b) for a, b in pairs) if dot(a, a) > len(a) * 1e-9]
pieces = [inside(*pair) for pair in zip(part, mix)]; GAINS = [max(0., statistics.median(side)) if side else 0. for side in pieces]
if not any(GAINS): stop(f"{files[2][0]} is silent, or it is not in {files[1][0]}")
steady = statistics.median(abs(20 * math.log10(gain / whole)) if gain > 0 else 99 for side, whole in zip(pieces, GAINS) for gain in side if whole)
if steady > STEADY: stop(f"{files[2][0]} is not in {files[1][0]} at one level (its pieces differ by {steady:.1f} dB): make the mix from this very file with mix_parts.py, and check BAR1 of both")
end = max(start + length for track in tracks.values() for start, length, *_ in track) * beat
louder = args.louder if args.louder is not None else loudness(*files[0], [(0, end)]) - loudness(*files[1], [(0, end)]); RAISE = 10 ** (louder / 20)

def sizes(hz, long): return max((one for one in SIZES if one <= min(next((size for size in SIZES if size >= APART / hz * RATE), SIZES[-1]), long)), default=SIZES[0])
def places_of(hz, size): return sorted({*range(math.ceil(hz * (1 - NEAR) * size / RATE), math.floor(hz * (1 + NEAR) * size / RATE) + 1), round(hz * size / RATE)})
def strike(note, shift):
    """How strong the part alone is at the pitch of a note, where it is written or so many beats later"""
    start, length, pitch, _ = note; hz = hertz(pitch); size = sizes(hz, length * beat * RATE); first = round(((start + shift) * beat + SKIP) * RATE)
    return None if first < 0 else decibel(sum(value * value for value in spectrum(part, first, size, places_of(hz, size))))
written = {}
for name in names:
    for start, length, pitch, _ in tracks[name]: written.setdefault(pitch, []).append((start, start + length))
def expected(note, shift):
    """Is there a sound at this pitch anyway, so many beats later? From a note that is written there, or that has just ended: of the same pitch, or an octave lower with its overtone"""
    start, length, pitch, _ = note; at = start + shift; size = sizes(hertz(pitch), length * beat * RATE) / RATE / beat
    return any(first < at + size and at < last + RING for one in (pitch, pitch - 12) for first, last in written.get(one, ()))
def fit(rows, shift): return statistics.fmean(found) if (found := [max(levels[shift], top - 40) for levels in rows if levels[shift] is not None]) else -math.inf
shifts = [k * STEP for k in range(round(-AROUND / STEP), round(AROUND / STEP) + 1)]; close = [shift for shift in shifts if -STEP <= shift <= SLOW]
low = [note for note in notes if hertz(note[2]) * (1 + NEAR) < TOP * RATE - RATE / SIZES[0]]
loudest = max(decibel(2 * sum(power(side, at / 4, 1 / 4) for side in part)) for at in range(int(4 * len(part[0]) / RATE) + 1))      # of the whole part: the bars asked for may be silent
def strongest(note):
    """How strong the part alone is at the pitch of a note, at the strongest place between its start and its end: what comes later belongs to the next note"""
    last = max(0, note[1] - (sizes(hertz(note[2]), note[1] * beat * RATE) / RATE + SKIP) / beat); count = min(SPOTS, 1 + math.ceil(last / STEP))
    return max(strike(note, last * k / max(1, count - 1)) for k in range(count))
silent = [note for note, level in zip(low, spread_out(strongest, low)) if level < loudest - SILENT]
for some in (low, low[2 * len(low) // 3:]):              # with a wrong tempo the last notes are farthest away
    some = some if len(some) <= MANY else [some[round(k * (len(some) - 1) / (MANY - 1))] for k in range(MANY)]
    if not some: continue
    tried = [(note, {shift: strike(note, shift) for shift in shifts}) for note in some]; top = max(level for _, levels in tried for level in levels.values() if level is not None); better = []
    for shift in shifts:                                 # how loud a note is played must not count: only places where nothing is written tell that the notes are elsewhere
        rows = [levels for note, levels in tried if levels[shift] is not None and not expected(note, shift)]
        if len(rows) >= max(2, LEAST_ROWS * len(some)) and fit(rows, shift) > max(fit(rows, one) for one in close) + BETTER: better.append(shift)
    if better: best = max(better, key=lambda shift: fit([levels for _, levels in tried], shift)); stop(f"the notes of {args.midi} are not where {files[2][0]} plays them: they fit better about {abs(best):g} beats {'later' if best > 0 else 'earlier'}. Check --bpm, and that bar 1 is the same in both")
if silent and silent == low: stop(f"{files[2][0]} plays nothing where {args.midi} has these notes. Check --bpm, that bar 1 is the same in both, and the export")

def hear(note):
    """For the note itself and for its overtones: [original, mix, part, rest, mix after the move] as power, for the whole note, then the note itself at the start and later"""
    start, length, pitch, _ = note; hz = hertz(pitch); long = (length * beat + TAIL - SKIP) * RATE; first = round((start * beat + SKIP) * RATE)
    size = sizes(hz, long)
    at = list(range(first, max(first, first + int(long) - size) + 1, size // 2)); at = at if len(at) <= SPOTS else [at[round(k * (len(at) - 1) / (SPOTS - 1))] for k in range(SPOTS)]
    def heard(spot, overtones):
        rows = []
        for h in overtones:
            places = places_of(h * hz, size)
            if places[-1] > TOP * size: break
            weight = 10 ** ((ear(h * hz) - ear(hz)) / 20); one, two, mine = (spectrum(sound, spot, size, places) for sound in sounds); half = len(mine) // 2
            mine = [value * gain for value, gain in zip(mine, [GAINS[0]] * half + [GAINS[1]] * half)]; rows.append([[value * weight * loud for value in values] for values, loud in ((one, 1), (two, RAISE), (mine, RAISE))])
        return [[value for row in rows for value in row[k]] for k in range(3)]
    def sums(cells): return [sum(dot(x, x) for x in column) / max(1, len(cells)) for column in zip(*((one, two, mine, [a - b for a, b in zip(two, mine)]) for one, two, mine in cells))] or [0.] * 4
    own = [heard(spot, (1,)) for spot in at]; whole = sums(own); need = decibel(max(whole[0] - whole[3], whole[0] * 10 ** (-LEFT / 10))) - decibel(whole[2]); move = PART * max(-DOWN, min(UP, need)); more = 10 ** (move / 20) - 1
    after = sum(sum((a + more * b) ** 2 for a, b in zip(two, mine)) for _, two, mine in own) / len(own)
    return whole, after, move, sums(own[:1]), sums([cell for spot, cell in zip(at, own) if spot - first >= START * RATE]), sums([heard(spot, OVERTONES) for spot in at])

def gap(powers): return decibel(powers[1]) - decibel(powers[0])
found = spread_out(hear, notes); middle = statistics.median(decibel(whole[0]) for note, (whole, *_) in zip(notes, found) if note not in silent); judged, left = [], dict.fromkeys(("too high", "silent", "sung", "covered", "faint", "contradictory"), 0)
for note, (whole, after, move, start, later, over) in zip(notes, found):
    first, length, pitch, _ = note; off, share = gap(whole), min(30, decibel(whole[2]) - decibel(whole[3]))
    if hertz(pitch) * (1 + NEAR) > TOP * RATE - RATE / SIZES[0]: left["too high"] += 1; continue
    if note in silent: left["silent"] += 1; continue
    if sum(max(0, min(first + length, a + b) - max(first, a)) for a, b, key, _ in sung if key == pitch) >= SUNG * length: left["sung"] += 1; continue
    if decibel(whole[0]) < middle - FAINT: left["faint"] += 1; continue
    if share < SAY: left["covered"] += 1; continue
    if abs(off) >= LEAST and off * move > 0: left["contradictory"] += 1; continue
    rich = gap(over) if over[0] > 1e-12 and decibel(over[2]) - decibel(over[3]) >= LEADS else None; moved = move if abs(off) >= LEAST and abs(move) >= SMALL else 0
    judged.append((note, off, gap(start), gap(later) if later[1] > 0 else None, rich, share, moved, decibel(after) - decibel(whole[0]) if moved else off))
if not judged: stop(f"no note of {args.track} could be judged: " + ", ".join(f"{count} {name}" for name, count in left.items()))

print(f"{files[2][0]} is in the mix at {', '.join(f'{decibel(gain * gain):+.1f}' if gain > 0 else 'nothing' for gain in GAINS)} dB (left, right). The mix was raised by {louder:+.1f} dB\npitch    Hz notes judged    all  start  later   over  apart")
def mid(values): values = [value for value in values if value is not None]; return f"{statistics.median(values):+6.1f} " if values else "     . "
for pitch in sorted({note[2] for note in notes}):
    rows = [row for row in judged if row[0][2] == pitch]; offs = [row[1] for row in rows]
    print(f"{pitch_name(pitch):5s}{hertz(pitch):6.0f} {sum(note[2] == pitch for note in notes):5d} {len(rows):6d} " + "".join(mid([row[k] for row in rows]) for k in (1, 2, 3, 4)) + (f"{statistics.fmean(abs(off - statistics.median(offs)) for off in offs):6.1f}" if len(offs) > 1 else "     ."))
change = [row for row in judged if row[6] or row[4] is not None and abs(row[4]) > OVER]; shown = change if args.notes else sorted(sorted(change, key=lambda row: -max(abs(row[1]), abs(row[4] or 0)))[:LINES])
if change: print(f"\n{'where':20s}{'second':>7s} pitch strength    all  start  later   over  share   move")
def one(value): return "     ." if value is None else f"{value:+6.1f}"
for (start, _, pitch, velocity), off, begin, later, rich, share, move, _ in shown:
    print(f"bar {int(start // 4) + 1} beat {round(start % 4 + 1, 2):g}".ljust(20) + f"{start * beat:7.1f} {pitch_name(pitch):5s} {velocity:8d} " + " ".join(map(one, (off, begin, later, rich, share, move or None))))
if len(shown) < len(change): print(f"... the {len(shown)} largest of {len(change)}; --notes lists all")
middles = {pitch: statistics.median(row[1] for row in judged if row[0][2] == pitch) for pitch in {row[0][2] for row in judged}}
def far(values): values = [abs(value) for value in values]; return f"{statistics.fmean(values):.1f} dB away on average, {100 * sum(value > 3 for value in values) / len(values):.0f} % more than 3 dB"
print(f"\n{len(judged)} of {len(notes)} notes judged" + "".join(f", {count} {name}" for name, count in left.items() if count) + (f"\nsilent: the first in bar {int(silent[0][0] // 4) + 1} beat {round(silent[0][0] % 4 + 1, 2):g}" if silent else "") + f"\nfrom the original: {far(row[1] for row in judged)}\nfrom the middle of their own pitch: {far(row[1] - middles[row[0][2]] for row in judged)}")
moved = sum(bool(row[6]) for row in judged); print(f"{moved} notes to play louder or softer, {len(change) - moved} only for their overtones" + (f"\nexpected after these moves: {far(row[7] for row in judged)}" if moved else ""))
raise SystemExit(1 if change or silent else 0)
