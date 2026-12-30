"""Check a listening file that joins several places: every segment must sound, and no two may be the same. Needs Python 3 and ffmpeg.

usage: check_joined.py check.wav --every 8 [--length 7.5] [--start 0]
--every   seconds from the start of one segment to the start of the next
--length  seconds of sound in a segment, default: --every
Prints the level of each segment. A last segment that is cut short is reported too. Two segments are the same when what is left after subtracting them is 40 dB quieter.
Exit status: 0 all segments sound and differ, 1 at least one is silent, repeated or cut short, 2 the file could not be used.
"""
import argparse
from midi_notes import stop
from sound import RATE, decibel, dot, load

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("sound"); parser.add_argument("--every", type=float, required=True)
parser.add_argument("--length", type=float); parser.add_argument("--start", type=float, default=0)
args = parser.parse_args()
length, sound = args.length or args.every, load(args.sound, args.start)
if not 0 < length <= args.every: stop("--length must be above 0 and at most --every")
size, step = round(length * RATE), args.every * RATE
segments = [[side[round(k * step):round(k * step) + size] for side in sound] for k in range(int((len(sound[0]) - size * .1) // step) + 1)]
if len(segments) < 2: stop(f"{args.sound}: only {len(segments)} segment of {args.every:g} s")

def energy(segment): return sum(dot(side, side) for side in segment)
def same(one, two):
    a, b = energy(one), energy(two); both = sum(dot(x[:len(y)], y[:len(x)]) for x, y in zip(one, two))
    return a + b - 2 * both < 1e-4 * max(a, b)

bad = 0
for k, segment in enumerate(segments):
    level, twin = decibel(energy(segment) / len(segment[0]) / 2), next((other for other in range(k) if same(segments[other], segment)), None)
    wrong = f"only {len(segment[0]) / RATE:.1f} s long" if len(segment[0]) < size * .9 else "silent" if level < -60 else f"the same as segment {twin + 1}" if twin is not None else ""; bad += bool(wrong)
    print(f"segment {k + 1:2d} at {args.start + k * args.every:6.1f} s  {level:6.1f} dB  {wrong or 'ok'}")
raise SystemExit(1 if bad else 0)
