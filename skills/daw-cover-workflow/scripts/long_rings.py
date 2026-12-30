"""Tell a cymbal that rings on from a hit that only sounds like one at its start. Needs Python 3 and ffmpeg.

usage: long_rings.py drums.wav --bpm 120 --at 9:1-1,33:1-1 --repeat 9-40/2 [--repeat 49-72/2 ...] [--bar1 SECONDS]
drums.wav is the drum stem before it is split into single drums.
--at      the places to judge, as BAR:BEAT-SIXTEENTH: everywhere a cymbal may have been struck
--repeat  bars that repeat the same drum pattern, and its length in bars; every place must lie in one of them
A cymbal is judged by what is left after its start: in each of the 3rd to 14th sixteenths after the hit, the quietest
moment above 6 kHz, between the hits of the other drums, is compared with the same place in the other repeats.
"rings" = at least 12 dB more in the middle of these twelve. Put a long cymbal only there. A
separation can lose a cymbal, so try each one you have.
Exit status: 0 every place rings, 1 at least one does not, 2 the input could not be used. Assumes 4/4 and one tempo.
"""
import argparse, re, statistics
from midi_notes import stop
from sound import APART, SILENT, decibel, load, must_reach, patterns, power

RATE, AFTER = 44100, range(3, 15)              # sixteenths after the hit
QUIET = [.03 + k * .012 for k in range(7)]     # seconds in the sixteenth: windows of 12 ms, the quietest one counts

def place(text):
    found = re.fullmatch(r"(\d+):([1-4])-([1-4])", text) or stop(f"--at {text}: write it as 9:1-1")
    return (int(found[1]) - 1) * 16 + (int(found[2]) - 1) * 4 + int(found[3]) - 1
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("sound"); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--at", type=lambda text: text.split(","), required=True)
parser.add_argument("--repeat", action="append", required=True); parser.add_argument("--bar1", type=float, default=0)
args = parser.parse_args()
cell, places = 15 / args.bpm, {place(text): text for text in args.at}
sides = load(args.sound, args.bar1, "highpass=f=6000,highpass=f=6000", RATE)
level = lambda i: decibel(min(sum(power(side, i * cell + start, .012, RATE) for side in sides) / 2 for start in QUIET if start + .012 <= cell))
silent = 0
for i, text in places.items():
    found = next(((repeats, repeat.index(i)) for part in args.repeat for repeats in [patterns(part)] for repeat in repeats if i in repeat), None)
    if not found: stop(f"--at {text} is in none of the --repeat bars")
    repeats, position = found; others = [repeat[position] for repeat in repeats if repeat[position] not in places]
    if len(others) < 3: stop(f"--at {text}: only {len(others)} other repeats to compare with")
    must_reach(sides, (max(i, *others) + AFTER[-1] + 1) * cell, args.sound, RATE)
    usual = [statistics.median(level(other + step) for other in others) for step in AFTER]; more = [level(i + step) - value for step, value in zip(AFTER, usual)]
    if statistics.median(usual) <= SILENT: stop(f"{args.sound}: silent in the other repeats of {text}, check --bar1")
    middle = statistics.median(more); silent += middle < APART
    print(f"{text:>8s}  {middle:+5.1f} dB after the hit  {'rings' if middle >= APART else 'does not ring'}")
raise SystemExit(1 if silent else 0)
