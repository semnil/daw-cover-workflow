"""Compare an exported part with the trial that was accepted by ear, note by note, left and right. Needs Python 3 and ffmpeg.

usage: same_as_trial.py trial.wav[@BAR1] export.wav[@BAR1] --midi song.mid --track NAME[,NAME] --bpm 120 [--bars 25-40]
trial.wav is the sound that was played to the user and accepted, saved before it was mixed with anything else. Keep one
such file for every new or changed part: then the DAW settings can be fitted to it without asking for another listening.
export.wav holds the same parts. BAR1 is where bar 1 begins in that file, in seconds.
--bars    compare only these bars: needed when the trial is a short piece (one that begins at bar 25 of 120 BPM: trial.wav@-48)
Levels below -80 dB count as -80. Notes of one velocity and length are one group (repeats of an echo differ in velocity). For every group: the level in the
trial, and export minus trial, middle (lowest .. highest), left and right. Listed with "*":
  the louder side of a group is more than 1.5 dB off, or the quieter one more than 4 dB if it is at least 6 dB below the louder
  a single note whose louder side is more than 2.5 dB off
Exit status: 0 nothing marked, 1 something marked, 2 the input could not be used. Loudness only: tone_compare.py compares
overtones and decay, note_times.py start and end.
"""
import argparse, collections, statistics
from midi_notes import pitch_name, read_midi, stop
from sound import bars_of, decibel, load, must_reach, place, power, source

LOUD, QUIET, SIDE, ONE, FLOOR = 1.5, 4, 6, 2.5, -80     # dB
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("trial"); parser.add_argument("export"); parser.add_argument("--midi", required=True)
parser.add_argument("--track", required=True); parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--bars", type=bars_of)
args = parser.parse_args(); beat, tracks, marked = 60 / args.bpm, read_midi(args.midi), 0
sounds = [load(*source(text)) for text in (args.trial, args.export)]
for name in args.track.split(","):
    notes, groups = tracks.get(name) or stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}"), collections.defaultdict(list)
    notes = [note for note in notes if not args.bars or int(note[0] // 4) + 1 in args.bars] or stop(f"{name} has no notes in these bars")
    for text, sound in zip((args.trial, args.export), sounds): must_reach(sound, max(notes)[0] * beat, text)
    for start, length, pitch, velocity in notes:
        size = min(.09, max(.03, length * beat - .004))
        groups[velocity, round(length, 2)].append((start, pitch, *([max(FLOOR, decibel(power(side, start * beat + .004, size))) for side in sound] for sound in sounds)))
    if max(max(one) for found in groups.values() for _, _, one, _ in found) <= FLOOR: stop(f"{args.trial}: silent at the notes of {name}, check BAR1")
    print(f"{name}: velocity  length  notes   trial L / R      left, export minus trial      right")
    for (velocity, length), found in sorted(groups.items()):
        level = [statistics.median(one[side] for _, _, one, _ in found) for side in (0, 1)]; cells = []
        for side in (0, 1):
            gaps = [two[side] - one[side] for _, _, one, two in found]; middle = statistics.median(gaps)
            over = abs(middle) > (QUIET if level[side] < max(level) - SIDE else LOUD); marked += over
            cells.append(f"{middle:+6.1f} ({min(gaps):+.1f} .. {max(gaps):+.1f}){'*' if over else ' '}")
        print(f"{'':{len(name)}s}  {velocity:8d}  {length:6g}  {len(found):5d}  {level[0]:6.0f} /{level[1]:4.0f}  {cells[0]:>27s} {cells[1]:>27s}")
    single = [(start, pitch, max(two) - max(one)) for found in groups.values() for start, pitch, one, two in found if abs(max(two) - max(one)) > ONE]; marked += len(single)
    for start, pitch, gap in sorted(single)[:12]: print(f"* {place(round(start * 4))} {pitch_name(pitch)} {gap:+.1f} dB")
    if len(single) > 12: print(f"* and {len(single) - 12} more notes")
print(f"{marked} marked (*)" if marked else "the export sounds as loud as the trial, note by note"); raise SystemExit(1 if marked else 0)
