"""Does a sound play every note of its chords? Finds synth settings that play one note at a time. Needs Python 3 and ffmpeg.

usage: whole_chords.py part.wav[@BAR1] --midi song.mid --track NAME --bpm 120 [--bars 25-28]
part.wav  the chord part alone, played with the setting to be tested. Not a mix, and not a sound split from the original
BAR1      where bar 1 begins in that file, in seconds; negative when the file starts later (from bar 24 at 120 BPM: @-46)
--bars    the bars that the file holds, if it is not the whole song. Take bars with the largest chords: a synth that can
          play four notes at a time passes with chords of four
A chord is two notes or more that start together. Each note is looked for at its own pitch and one octave below and above,
because a setting can play another octave. It is heard if one of the three is no more than 20 dB below the loudest note,
stands out from the pitches beside it, and is not an overtone of another note of the chord.
Printed: every chord with a note that is not heard, then how many chords are whole.
"cannot tell": two notes of the chord are an octave or more apart so that one hides in the overtones of the other. They are
counted, not judged. Echo and reverb of the chord before can hide a missing note that both chords have.
Exit status: 0 every note that can be judged is heard, 1 at least one is not, 2 the input could not be used.
"""
import argparse, statistics
from midi_notes import pitch_name, read_midi, stop
from sound import SILENT, bars_of, hertz, load, must_reach, place, source, spread_out, tone

TOGETHER = .1               # beats: notes that start closer than this are one chord
AFTER = .02                 # seconds: the attack is left out
SHORTEST, LONGEST = .2, .5  # seconds: a shorter window cannot tell semitones apart, a longer one says nothing more
FAR = 20                    # dB below the loudest note: not heard
BLUR = 2                    # semitones: closer than this, low notes run together
OCTAVES = -12, 0, 12
OVERTONES = 0, 12, 19, 24, 28, 31, 34, 36

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("part"); parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--bars", type=bars_of)
args = parser.parse_args()
chords = []
for start, length, pitch, _ in read_midi(args.midi).get(args.track) or stop(f"no notes in {args.track}"):
    if args.bars and int(start // 4) + 1 not in args.bars: continue
    if chords and start - chords[-1][0] < TOGETHER: chords[-1][2].add(pitch); chords[-1][1] = min(chords[-1][1], length)
    else: chords.append([start, length, {pitch}])
chords = [(start * 60 / args.bpm, length * 60 / args.bpm, sorted(pitches)) for start, length, pitches in chords if len(pitches) > 1]
if not chords: stop(f"{args.track}: no notes that start together" + (" in these bars" if args.bars else ""))
path, bar1 = source(args.part); sound = load(path, bar1); must_reach(sound, max(start for start, _, _ in chords) + AFTER + SHORTEST, path)

def measure(chord):
    """{(note, octave): (level on the louder side, does it stand out from the pitches beside it)}"""
    start, length, pitches = chord; window = min(LONGEST, max(SHORTEST, length)); levels = {}
    for pitch in {own + octave + step for own in pitches for octave in OCTAVES for step in (-1, 0, 1)}:
        levels[pitch] = max(tone(side, start + AFTER, window, hertz(pitch)) for side in sound)
    return {(own, octave): (levels[own + octave], all(levels[own + octave] >= levels[own + octave + step] for step in (-1, 1) if own + step not in pitches))
            for own in pitches for octave in OCTAVES}

rows = spread_out(measure, chords)
def played(octave):
    """How loud this octave of the notes is, without the places where another note of the chord sounds"""
    found = [[level for (own, where), (level, _) in row.items() if where == octave and all(abs(own + octave - other) > BLUR for other in pitches if octave)]
             for (_, _, pitches), row in zip(chords, rows)]
    return statistics.median([max(levels) for levels in found if levels] or [SILENT])
loudest = {octave: played(octave) for octave in OCTAVES}
if max(loudest.values()) < SILENT / 2: stop(f"{path}: none of the notes sounds where the chords are: check @BAR1, --bpm and --track")
lowest = min(octave for octave in OCTAVES if loudest[octave] > max(loudest.values()) - FAR)      # the lowest octave that this setting plays
whole = heard = judged = unclear = 0
for (start, _, pitches), row in zip(chords, rows):
    top = max(level for level, _ in row.values()); lost = []
    for own in pitches:
        clear = [octave for octave in OCTAVES if octave >= lowest and not any(own + octave - other - lowest in OVERTONES for other in pitches if other != own)]
        if not clear: unclear += 1; continue
        good = top > SILENT / 2 and any(row[own, octave][1] and row[own, octave][0] > top - FAR for octave in clear)
        judged += 1; heard += good
        if not good: lost.append(own)
    whole += not lost
    if lost: print(f"{place(start * args.bpm / 15 + .001):14s} {len(lost)} of {len(pitches)} notes not heard: {' '.join(map(pitch_name, lost))}")
if not judged: stop("every note could be an overtone of another one: use a part with other chords")
print(f"{whole} of {len(chords)} chords are whole, {heard} of {judged} notes heard" + (f"; {unclear} cannot tell" if unclear else ""))
raise SystemExit(1 if heard < judged else 0)
