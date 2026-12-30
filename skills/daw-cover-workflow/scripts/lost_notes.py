"""Is every note of a part still there in the mix? Needs Python 3 and ffmpeg.

usage: lost_notes.py mix.wav[@BAR1] part.wav[@BAR1] --midi song.mid --track NAME --bpm 120 [--all]
part.wav is the part on its own, mix.wav any sound that holds it: the finished song, or a second export of the same project.
BAR1 is where bar 1 begins in that file, in seconds; negative when it starts later. A fader or pan between the two does not
matter: the middle of all notes is taken as the level of the part in the mix, for each side. Below -40 dB on both sides the
whole part is missing.
Every note is measured at its own pitch and at two overtones, left and right apart. Two sounds on one pitch can cancel each
other, so a note that is weak on one side only is not missing. Listed:
  missing    pitch and overtones are more than 10 dB too weak on both sides
  thin       the pitch is, but an overtone is not: another sound cancels it. Two parts in unison, both in the middle, do this
  one side   weak on one side, there on the other: only counted, --all lists them too
A synth starts its waves anew on every export: subtracting two exports leaves a loud rest although nothing is wrong. Compare
them with this script, or with band_levels.py.
For parts with a pitch. Not seen: a missing note whose pitch something else plays at that moment (in a full
mix that can be one note in five). Notes shorter than 0.12 s are left out.
Exit status: 0 no note missing or thin, 1 at least one, 2 the input could not be used. Assumes 4/4 and one tempo.
"""
import argparse, statistics
from midi_notes import pitch_name, read_midi, stop
from sound import hertz, load, must_reach, place, source, spread_out, tone

WEAK = -10              # dB against the middle of all notes
FAR, FAINT = 6, 30      # dB: a side or an overtone this far below the loudest one of the note does not count
SHORT, LONG = .1, .4    # seconds that are measured of a note
ABSENT = -40            # dB: the whole part this far below its own file is not in the mix

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("mix"); parser.add_argument("part"); parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--all", action="store_true")
args = parser.parse_args(); beat, tracks = 60 / args.bpm, read_midi(args.midi)
if not tracks.get(args.track): stop(f"no notes in {args.track}; tracks: {', '.join(name for name in tracks if tracks[name])}")
every = sorted(tracks[args.track]); notes = [note for note in every if note[1] * beat - .02 >= SHORT] or stop("every note is too short to be measured; use same_as_trial.py or band_levels.py")
sounds = [load(*source(text)) for text in (args.mix, args.part)]
for text, sound in zip((args.mix, args.part), sounds): must_reach(sound, notes[-1][0] * beat, text)

def measure(note):
    """[mix, part], each [[level at the pitch, at overtone 2, at overtone 3] left, [...] right]"""
    start, length, pitch, _ = note
    return [[[tone(side, start * beat + .01, min(LONG, length * beat - .02), hertz(pitch) * n) for n in (1, 2, 3)] for side in sound] for sound in sounds]
found = spread_out(measure, notes)
top = statistics.median(max(part[side][0] for side in (0, 1)) for _, part in found)
if top < -80: stop(f"{args.part}: silent at the notes of {args.track}, check BAR1")
gain = [statistics.median(mix[side][0] - part[side][0] for mix, part in found if part[side][0] > top - FAINT) if any(part[side][0] > top - FAINT for _, part in found) else 0 for side in (0, 1)]

if max(gain[side] for side in (0, 1) if any(part[side][0] > top - FAR for _, part in found)) < ABSENT: print(f"{args.track}: {max(gain):.0f} dB, not in this mix at all"); raise SystemExit(1)

counts, lines = dict.fromkeys(("missing", "thin", "one side"), 0), []
for (start, _, pitch, _), (mix, part) in zip(notes, found):
    due = [[level + gain[side] for level in part[side]] for side in (0, 1)]
    gaps = [max(mix[0][n], mix[1][n]) - max(due[0][n], due[1][n]) for n in range(3)]
    heard = [n for n in range(3) if max(due[0][n], due[1][n]) > max(map(max, due)) - FAINT]
    sides = [mix[side][0] - due[side][0] for side in (0, 1) if due[side][0] > max(due[0][0], due[1][0]) - FAR]
    kind = "missing" if all(gaps[n] < WEAK for n in {0, *heard}) else "thin" if gaps[0] < WEAK else "one side" if min(sides) < WEAK else ""
    if kind: counts[kind] += 1
    if kind and (kind != "one side" or args.all):
        lines.append(f"{place(round(start * 4)):14s} {pitch_name(pitch):4s} {kind:9s} left {mix[0][0] - due[0][0]:+6.1f}  right {mix[1][0] - due[1][0]:+6.1f}  louder side {gaps[0]:+6.1f} dB, overtones " + " ".join(f"{gap:+.1f}" for gap in gaps[1:]))
print("\n".join(lines[:40]) + ("\n" if lines else "") + (f"and {len(lines) - 40} more\n" if len(lines) > 40 else "")
      + f"{args.track}: {len(notes)} of {len(every)} notes measured; in the mix the part is {gain[0]:+.1f} dB left, {gain[1]:+.1f} dB right; " + ", ".join(f"{count} {kind}" for kind, count in counts.items()))
raise SystemExit(1 if counts["missing"] or counts["thin"] else 0)
