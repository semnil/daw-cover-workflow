"""Find where bar 1 begins in a file, from another file of the same song where it is known. Needs Python 3 and ffmpeg.

usage: find_bar1.py known.wav[@BAR1] other.wav [other.wav ...]
Files made from one song do not all begin at the same moment: a stem written by a DAW may already be moved to bar 1, one
split by another app is not. Measuring with a wrong BAR1 gives no error, only slightly wrong numbers. This slides each file
along the known one at three places and prints the BAR1 to write after its @. Not for your own recreation of the song: it can be 5 ms wrong
there, with exit status 0. A file of your own begins where its export begins.
Exit status: 0 all found, 1 the three places disagree by more than 1 ms, or the sounds are not alike (another
tempo, the wrong song), 2 the input could not be used. Searches up to 0.25 s before and after. "likeness" is 1 for the
same sound; a stem against the whole song can be as low as 0.1. A low one is no doubt: three places must agree to 1 ms.
"""
import argparse
from midi_notes import stop
from sound import dot, load, source, spread_out

RATE, REACH, LONG, ALIKE, APART = 8000, .25, 2, .1, .001      # Hz, seconds, seconds; least likeness; seconds
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("known"); parser.add_argument("others", nargs="+")
args = parser.parse_args(); reach, size = round(REACH * RATE), LONG * RATE
def mono(path, start): left, right = load(path, start, "lowpass=f=1000", RATE); left[:] = type(left)("f", map(lambda a, b: a + b, left, right)); return left

path, bar1 = source(args.known); known, bad = mono(path, bar1), 0
if not any(known): stop(f"{path} is silent")
for name in args.others:
    other = mono(name, -REACH); length = min(len(known), len(other)) - size - 2 * reach; places = []
    for k in (1, 2, 3):                 # the loudest two seconds in each quarter
        span = range(max(0, length) * k // 4 - max(0, length) // 8, max(1, length * k // 4 + length // 8), size); at = max(span, key=lambda i: dot(known[max(0, i):max(0, i) + size], known[max(0, i):max(0, i) + size])); places.append(max(0, at))
    if not any(other): stop(f"{name} is silent")
    if length <= 0: stop(f"{name}: too short to compare")
    def slide(at):
        part = known[at:at + size]; own = dot(part, part); best, shift = max((dot(part, other[at + move:at + move + size]), move) for move in range(2 * reach) if at + move + size <= len(other))
        there = other[at + shift:at + shift + size]; return best / ((own * dot(there, there)) ** .5 or 1), shift / RATE - REACH
    found = spread_out(slide, places); shifts = sorted(shift for _, shift in found); fine = shifts[-1] - shifts[0] <= APART and min(like for like, _ in found) >= ALIKE; bad += not fine
    print(f"{name}: " + (f"bar 1 at {shifts[1]:.4f} s, likeness {min(like for like, _ in found):.2f}" if fine else "NOT FOUND, " + ", ".join(f"{shift:+.4f} s with likeness {like:.2f}" for like, shift in found)))
raise SystemExit(1 if bad else 0)
