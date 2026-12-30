"""Check that equal notes of one exported part are equally loud all along the song. Needs Python 3 and ffmpeg.

usage: note_levels.py song.mid part.wav[@BAR1] --track NAME --bpm 120 [--bar1 SECONDS] [--limit DB]
Notes with the same pitch, length and velocity should come out equally loud. If they do not, two waves of a synth are
beating against each other, or a knob is moving. One place measured alone does not show it. Notes that start together
are measured as one chord. Left out: a note that starts while an earlier one still sounds, and a very soft one right after
a much louder one, because the end of the loud note covers it.
--bar1    where bar 1 begins in part.wav, default 0; negative when the export starts later
Prints the groups of equal notes, the widest swing first. Exit status: 0 every swing is within --limit (default 3 dB) and no
note is silent, 1 not so, 2 the input could not be used. Assumes 4/4 and one tempo.
"""
import argparse, math
from midi_notes import pitch_name, read_midi, stop
from sound import RATE, decibel, dot, load, must_reach, source

TAIL, MUCH, GONE = .1, 4, -90       # seconds after the end of a note; velocity against the next note; dB: silent
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("sound"); parser.add_argument("--track", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--bar1", "--start", type=float, default=0)
parser.add_argument("--limit", type=float, default=3)
args = parser.parse_args()
tracks = read_midi(args.midi)
if not tracks.get(args.track): stop(f"no notes in {args.track}; tracks: {', '.join(name for name in tracks if tracks[name])}")
path, bar1 = source(args.sound, args.bar1); sound = load(path, bar1); must_reach(sound, max(tracks[args.track])[0] * 60 / args.bpm, path)

chords, groups, ringing, skipped, covered, silent, loud = {}, {}, 0, 0, 0, [], []
for start, length, pitch, velocity in tracks[args.track]:
    chords.setdefault(round(start, 2), []).append((pitch, round(length, 1), velocity, length))
for start, notes in sorted(chords.items()):
    busy = ringing > start + .02; ringing = max(ringing, *(start + note[3] for note in notes))
    first = round(start * 60 / args.bpm * RATE)
    size = int(min(.25, *(note[3] for note in notes)) * 60 / args.bpm * RATE)      # at most the first sixteenth
    power = sum(dot(side[first:first + size], side[first:first + size]) for side in sound) / max(size, 1) / 2
    under = any((start - end) * 60 / args.bpm < TAIL and strong >= MUCH * max(note[2] for note in notes) for end, strong in loud)
    loud = [(end, strong) for end, strong in loud if (start - end) * 60 / args.bpm < TAIL] + [(start + note[3], note[2]) for note in notes]
    if under and not busy: covered += 1; continue
    if busy: skipped += 1; continue
    if decibel(power) < GONE: silent.append(int(start // 4) + 1); continue
    groups.setdefault(tuple(sorted(note[:3] for note in notes)), []).append((10 * math.log10(power), int(start // 4) + 1))
groups = {key: sorted(found) for key, found in groups.items() if len(found) > 4}
if not groups: stop(f"{len(silent)} notes are silent" if silent else "no note comes back at least 5 times on its own, so nothing can be compared")
print(f"left out: {skipped} over another note; {covered} soft, right after a loud one"); wide = 0
for key, found in sorted(groups.items(), key=lambda item: item[1][0][0] - item[1][-1][0]):
    swing = found[-1][0] - found[0][0]; wide += swing > args.limit
    print(f"{swing:5.1f} dB  {'over' if swing > args.limit else 'ok':4s}  {len(found):3d} times  quietest bar {found[0][1]}, loudest bar {found[-1][1]}  "
          f"{' '.join(pitch_name(note[0]) for note in key)}, {key[0][1]:g} beats")
if silent: print(f"{len(silent)} notes are silent, the first in bar {silent[0]}, the last in bar {silent[-1]}")
print(f"{wide} of {len(groups)} groups swing by more than {args.limit:g} dB"); raise SystemExit(1 if wide or silent else 0)
