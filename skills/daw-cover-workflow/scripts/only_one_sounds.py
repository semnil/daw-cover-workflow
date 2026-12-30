"""Where does a part sound in the original and not in yours, or in yours and not in the original? The whole song. Needs Python 3 and ffmpeg.

usage: only_one_sounds.py original.wav[@BAR1] mine.wav[@BAR1] [mine2.wav[@BAR1] ...] --bpm 120 [--louder DB]
Give the part split from the original, and all of your own parts that lie in it; they are added up. BAR1: second where bar 1 begins.
--louder  how much quieter yours was made on purpose; it is raised by this before comparing
A repeating pattern that was copied to the end of the song still sounds where the original has stopped. Scripts that compare your sound with
your own notes cannot see that, because the notes are wrong too, and the middle of all repeats hides the one that is different.
Every sixteenth is looked at once. Listed is what sounds for 4 sixteenths or longer (less than 30 dB below the loudest sixteenth of that
file) where the other one is 15 dB weaker or more, in the middle of that place.
"only in mine": before you delete it, measure the same place in the song before it was split. A split can lose a sound.
"only in the original": a note or an echo that is missing, or another instrument that the split left in this file. Do not take it for the
latter because you have the same pitch somewhere: check_notes.py with --song and --mix tells whether yours is loud enough.
Not seen: a sound shorter than 4 sixteenths, and a second pitch while another note of yours sounds. check_notes.py finds both.
Exit status: 0 none, 1 some, 2 could not measure. Assumes 4/4 and one tempo.
"""
import argparse, array, math, statistics
from midi_notes import stop
from sound import RATE, SILENT, decibel, load, place, power, source, spread_out

LEAST, DEEP, WEAKER = 4, 30, 15        # sixteenths; dB below the loudest; dB

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("mine", nargs="+"); parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--louder", type=float, default=0)
args = parser.parse_args()
if not 0 < args.bpm < 1000: stop("--bpm must be between 0 and 1000")
if not abs(args.louder) < 100: stop("--louder must be less than 100 dB")
STEP = 15 / args.bpm

def levels(files):
    """dB of every sixteenth, left and right together, of one file or the sum of several"""
    total = None
    for path, at in files:
        pair = load(path, at)
        if total:
            pair, total = sorted((pair, total), key=lambda sides: len(sides[0])); size = len(pair[0])          # the longer one keeps its end
            for long, short in zip(total, pair): long[:size] = array.array("f", map(float.__add__, long[:size], short))
        else: total = [array.array("f", side) for side in pair]
    return [decibel(sum(power(side, k * STEP, STEP) for side in total) / 2) for k in range(math.ceil(len(total[0]) / RATE / STEP - .01))]

old, new = spread_out(levels, [[source(args.original)], [source(text) for text in args.mine]])
for name, values in ((args.original, old), (" + ".join(args.mine), new)):
    if max(values) < -90: stop(f"nothing sounds in {name}")
ends = len(old); count = max(len(old), len(new)); old += [SILENT] * (count - len(old)); new = [value + args.louder for value in new] + [SILENT] * (count - len(new)); some = 0
for name, one, other in (("only in mine", new, old), ("only in the original", old, new)):
    top = max(one); alone = [a > top - DEEP and a - b >= WEAKER for a, b in zip(one, other)] + [False]; first = None; places = []
    for k, hit in enumerate(alone):
        if hit and first is None: first = k
        if hit or first is None: continue
        if k - first >= LEAST: places.append((first, k - 1))
        first = None
    print(f"{name}: {len(places)} places" + ("" if places else ", none")); some += len(places)
    for first, last in places:
        loud, weak = (statistics.median(values[first:last + 1]) for values in (one, other))
        print(f"  {place(first)} to {place(last)}: {top - loud:.0f} dB below the loudest, the other one " + ("is silent" if weak < -90 else f"{loud - weak:.0f} dB weaker") + (", after the end of the original file" if first >= ends else ""))
raise SystemExit(1 if some else 0)
