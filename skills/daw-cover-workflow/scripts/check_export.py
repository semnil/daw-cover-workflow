"""Check exported parts: silent parts, sound where no note is, and tracks that play in the mix but were not exported. Needs Python 3 and ffmpeg.

usage: check_export.py song.mid --bpm 120 TRACK=part.wav[@BAR1] [TRACK=part.wav[@BAR1] ...] [--mix mix.wav] [--bar1 SECONDS]
TRACK is the name in the MIDI file. --bar1 is where bar 1 begins in the exports; negative when they start later. An exported
region begins where the region begins, so parts can differ: @BAR1 gives it for one part (from bar 9 at 120 BPM: @-16).
Such files can also lack the fader and pan of the track: add them with mix_parts.py before comparing a sum with the original.
Listed: a part that is silent in a bar where it has notes; a part that sounds in a bar without notes (the bar after a
note may ring); with --mix, a bar in which the mix is more than 3 dB louder than its parts together, so something else
is playing, such as a soloed original or a metronome; a bar in which the parts sound and the mix does not; and a track with
notes for which no part was given (without --mix it is named, but does not count). Run this first: it also shows a wrong
--bar1, which the other checks may not. It does not hear whether a file is the right part: two swapped files can pass. Parts
without their faders are louder together than in the mix, so a quiet leak passes too.
Exit status: 0 nothing listed, 1 something listed, 2 the input could not be used. Pitches are checked by check_notes.py,
drum hits by check_hits.py, sound of the original by check_original.py. Assumes 4/4 and one tempo.
"""
import argparse
from midi_notes import read_midi, stop
from sound import RATE, decibel, dot, load, source

QUIET, LOUDER = -65, 3       # dB: below this a bar counts as silent; the mix may be this much louder than its parts

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("parts", nargs="+"); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--mix"); parser.add_argument("--bar1", type=float, default=0)
args = parser.parse_args()
tracks, bar = {name: notes for name, notes in read_midi(args.midi).items() if notes}, 240 / args.bpm

def bars(text):
    """Power of every bar, left and right together"""
    path, bar1 = source(text, args.bar1); sound, size = load(path, bar1), bar * RATE
    return [sum(dot(part, part) for side in sound if (part := side[round(k * size):round((k + 1) * size)])) / size / 2 for k in range(int(len(sound[0]) / size + .5))]

def spans(numbers):
    text, numbers = [], sorted(numbers)
    for number in numbers:
        if text and text[-1][1] == number - 1: text[-1][1] = number
        else: text.append([number, number])
    return ", ".join(f"{first}-{last}" if last > first else str(first) for first, last in text)

total, listed, given = [], 0, []
def tell(name, what, numbers):
    global listed
    if numbers: listed += len(numbers); print(f"{name}: {what} in bar {spans(numbers)}")
for text in args.parts:
    name, _, path = text.partition("=")
    if name not in tracks or not path: stop(f"{text}: write TRACK=file; tracks with notes: {', '.join(tracks)}")
    if name in given: stop(f"{name} is given twice")
    given.append(name); levels = bars(path); total = [a + b for a, b in zip(total + [0] * (len(levels) - len(total)), levels + [0] * (len(total) - len(levels)))]
    notes, ringing = set(), set()
    for start, length, *_ in tracks[name]:
        first, last = int(start // 4), int((start + length - .01) // 4)
        if start % 4 < 3.9: notes.add(first)
        ringing |= set(range(first, last + 2))
    loud = {k for k, value in enumerate(levels) if decibel(value) > QUIET}
    if not loud: listed += 1; print(f"{name}: silent from start to end"); continue
    final = max(int(start // 4) for start, *_ in tracks[name])
    if final >= len(levels): listed += 1; print(f"{name}: the file ends at bar {len(levels)}, the notes at bar {final + 1}")
    tell(name, "silent although it has notes", {k + 1 for k in notes - loud if k < len(levels)})
    tell(name, "sound without notes", {k + 1 for k in loud - ringing})
if args.mix:
    mix = bars(args.mix); total += [0] * (len(mix) - len(total)); mix += [0] * (len(total) - len(mix))
    tell("mix", "silent or already over, although a part sounds", {k + 1 for k, value in enumerate(total) if decibel(value) > QUIET > decibel(mix[k])})
    tell("mix", f"more than {LOUDER} dB louder than all parts together", {k + 1 for k, value in enumerate(mix) if decibel(value) > max(QUIET, decibel(total[k]) + LOUDER)})
for name in tracks.keys() - set(given): listed += bool(args.mix); print(f"{name}: has notes, but no part was given" + ("" if args.mix else " (not counted without --mix)"))
print(f"{len(args.parts)} parts checked" + ("" if listed else ", nothing to report")); raise SystemExit(1 if listed else 0)
