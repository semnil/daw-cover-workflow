"""What rings on between the notes: how loud every sixteenth of the bar is, left and right apart. Needs Python 3 and ffmpeg.

usage: step_levels.py original.wav[@BAR1] mine.wav[@BAR1] [mine2.wav[@BAR1] ...] --bpm 120 --bars 9-16 [--period 1] [--louder DB] [--limit DB]
Finds an echo or a ringing that is missing, or too much of it, when echo_sides.py cannot: it needs no notes, so chords that hide each
other can be measured too. Give the separated original, and all of your own parts that lie in it; they are added up.
--bars    bars where the same rhythm repeats, without voice; at least 3 repeats
--period  after how many bars the rhythm repeats
--louder  how much quieter yours was made on purpose; it is raised by this before comparing
--limit   largest difference that passes, default 10 dB
For each of four ranges of pitch, the middle of all repeats. "original": dB against its loudest sixteenth. "mine": mine minus the original;
"." where both are more than 30 dB below the loudest. The columns are the sixteenths of the bar, 1-1 to 4-4.
Last come the sixteenths where mine is further away than --limit in two ranges or more. "weaker" on one side only, 3, 4 or 6 sixteenths after
a note, is an echo that is missing; on both sides it can also be a note. Look there for pitches before adding anything: the same
chord as before is an echo, other pitches are notes that were not written down.
Exit status: 0 none, 1 some, 2 could not measure. A quiet place that another instrument covers in the song does not have to be mended.
Assumes 4/4 and one tempo.
"""
import argparse, array, statistics
from midi_notes import stop
from sound import RATE, bars_of, decibel, load, must_reach, power, source, spread_out

RANGES, DEEP, AGREE = [(150, 600), (600, 1500), (1500, 4000), (4000, 7900)], 30, 2      # Hz; dB; ranges

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("mine", nargs="+"); parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--bars", required=True)
parser.add_argument("--period", type=int, default=1); parser.add_argument("--louder", type=float, default=0); parser.add_argument("--limit", type=float, default=10)
args = parser.parse_args(); bars = bars_of(args.bars)
if args.bpm <= 0 or args.period < 1 or args.limit <= 0: stop("--bpm, --period and --limit must be more than 0")
if len(bars) % args.period or len(bars) // args.period < 3: stop(f"{len(bars)} bars are not at least 3 repeats of {args.period}")
if any(bar < 1 for bar in bars): stop("bars start at 1")
groups = [bars[k:k + args.period] for k in range(0, len(bars), args.period)]
if any(group[-1] - group[0] != args.period - 1 for group in groups): stop("a repeat has a gap in it: check --bars and --period")
STEP = 15 / args.bpm; COUNT = args.period * 16

def levels(job):
    """[left, right], each with the middle level of every step, for one file or the sum of several"""
    files, (low, high) = job; sides = None
    for path, at in files:
        pair = load(path, at, f"highpass=f={low}:p=2,highpass=f={low}:p=2,lowpass=f={high}:p=2,lowpass=f={high}:p=2"); must_reach(pair, max(bars) * 16 * STEP - .05, path)
        size = min(len(pair[0]), len(sides[0]) if sides else len(pair[0])); sides = [array.array("f", map(float.__add__, a[:size], b[:size])) for a, b in zip(sides, pair)] if sides else pair
    return [[statistics.median(decibel(power(side, ((group[0] - 1) * 16 + k) * STEP, STEP)) for group in groups) for k in range(COUNT)] for side in sides]

sources = [[source(args.original)], [source(text) for text in args.mine]]
found = spread_out(levels, [(files, band) for band in RANGES for files in sources]); apart = {}
for row, band in enumerate(RANGES):
    old, new = found[2 * row], found[2 * row + 1]; top = max(map(max, old))
    if top < -90 or max(map(max, new)) < -90: stop(f"nothing sounds between {band[0]} and {band[1]} Hz in " + (args.original if top < -90 else " + ".join(args.mine)))
    print(f"{band[0]}-{band[1]} Hz")
    for side, a, b in zip(("left", "right"), old, new):
        gaps = [None if max(x, y + args.louder) < top - DEEP else max(y + args.louder, top - DEEP - 10) - max(x, top - DEEP - 10) for x, y in zip(a, b)]
        for bar in range(args.period):
            part = slice(bar * 16, bar * 16 + 16); print(f"  {side:5s} original " + " ".join(f"{max(x - top, -99):4.0f}" for x in a[part])); print("        mine     " + " ".join("   ." if g is None else f"{g:+4.0f}" for g in gaps[part]))
        for k, gap in enumerate(gaps):
            if gap is not None and abs(gap) > args.limit: apart.setdefault((k, side, gap > 0), []).append((band, gap))
bad = {key: rows for key, rows in sorted(apart.items()) if len(rows) >= AGREE}
for (k, side, more), rows in bad.items():
    print(f"{f'bar {k // 16 + 1} of {args.period}, ' if args.period > 1 else ''}{k % 16 // 4 + 1}-{k % 4 + 1} {side}: {'stronger' if more else 'weaker'} in {len(rows)} ranges, " + ", ".join(f"{band[0]}-{band[1]} Hz {gap:+.0f}" for band, gap in rows))
print(f"{len(groups)} repeats, {len(bad)} sixteenths apart"); raise SystemExit(1 if bad else 0)
