"""List which pitches start where in a repeating pattern of the original, before any note is written. Needs Python 3 and ffmpeg.

usage: pitch_table.py stem.wav --bpm 120 --repeat 25-40/4 [--against 41-56/4] [--bar1 SECONDS] [--range C3-C7]
--repeat   bars that repeat the same pattern, and the length of the pattern in bars
--against  another part of the song with a pattern of the same length; the pitches that start clearly in only one of
           the two are listed at the end. Check for a change in playing before assigning another instrument
--range    lowest and highest pitch, default C2-C7
All repeats are laid on top of each other. For each sixteenth the pitches are listed that start in at least half of the
repeats, with the level (middle of the repeats that have it, the louder side), L or R if one side is 6 dB louder, and "3/4" when only
3 of 4 repeats have it. "over" marks a pitch that may be only an overtone of a louder one; "echo" one that is the same
pitch as one gap before, only quieter (the gap is named at the end). Treat "only in" and "echo" as candidates.
Compare another strike of the same sound with a delay before adding a track or note.
Exit status: 0, or 2 when the input could not be used. Below C3 neighbours run together.
"""
import argparse, collections, re, statistics
from midi_notes import pitch_name, stop
from sound import RISE, hertz, load, must_reach, patterns, spread_out, tone

FLOOR = 26     # dB below the loudest start: quieter ones are not listed
ECHO = 4, 25   # dB: how much quieter than its source an echo is
CLEAR = 14     # dB below the loudest start: the starts that are searched for echoes and compared between scenes

def number(name):
    found = re.fullmatch(r"([A-G])(#?)(-?\d)", name) or stop(f"--range: {name} is not a pitch such as C3 or F#4")
    return {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[found[1]] + len(found[2]) + 12 * int(found[3]) + 12
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("sound"); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--repeat", required=True); parser.add_argument("--against")
parser.add_argument("--bar1", type=float, default=0); parser.add_argument("--range", default="C2-C7")
args = parser.parse_args()
low, high = map(number, args.range.split("-", 1)) if args.range.count("-") == 1 else stop("--range: write it as C3-C7")
if low >= high: stop("--range: the lower pitch first, as in C3-C7")
cell, sound = 15 / args.bpm, load(args.sound, args.bar1)

def measure(i):
    row = []
    for pitch in range(low - 1, high + 2):
        length = cell * (1 if pitch >= 64 else 1.28)
        after, before = ([tone(side, i * cell + offset, length, hertz(pitch)) for side in sound] for offset in (.004, -length - .002))
        row.append((*after, after[0] - before[0], after[1] - before[1]))
    return row

def starts(text):
    """{(sixteenth in the pattern, pitch): (level, side, repeats)}"""
    repeats = patterns(text); must_reach(sound, repeats[-1][0] * cell, args.sound); wanted = sorted(i for repeat in repeats for i in repeat); table = dict(zip(wanted, spread_out(measure, wanted))); found = {}
    level = lambda i, pitch: max(table[i][pitch - low + 1][:2])
    top = max(statistics.median(level(i, pitch) for i in cells) for cells in zip(*repeats) for pitch in range(low, high + 1))
    for position, cells in enumerate(zip(*repeats)):
        for pitch in range(low, high + 1):
            there = [i for i in cells if level(i, pitch) > top - FLOOR and level(i, pitch) >= max(level(i, pitch - 1), level(i, pitch + 1))
                     and any(table[i][pitch - low + 1][side + 2] > RISE and table[i][pitch - low + 1][side] > level(i, pitch) - 6 for side in (0, 1))]
            if 2 * len(there) < len(cells): continue
            left, right = (statistics.median(table[i][pitch - low + 1][side] for i in there) for side in (0, 1))
            found[position, pitch] = max(left, right), "L" if left > right + 6 else "R" if right > left + 6 else "", f"{len(there)}/{len(cells)}" if len(there) < len(cells) else ""
    return found, len(repeats[0])

here, size = starts(args.repeat); other = {}
if args.against:
    other, other_size = starts(args.against)
    if not other: stop(f"{args.sound}: nothing starts in --against {args.against}")
    if other_size != size: stop("--repeat and --against need patterns of the same length")
top = max(level for level, _, _ in here.values()) if here else stop(f"{args.sound}: nothing starts in --repeat, check --bar1")
def over(found, position, pitch): return any(found.get((position, pitch - step), (-999,))[0] > found[position, pitch][0] + 3 for step in (12, 19, 24, 28, 31))
def clear(found): return {key for key, (level, _, _) in found.items() if level > top - CLEAR and not over(found, *key)}
def fall(key, gap): return here.get(key, (-999,))[0] - here.get(((key[0] + gap) % size, key[1]), (999,))[0]
def follows(gap): return [fall(key, gap) for key in clear(here) if ECHO[0] <= fall(key, gap) <= ECHO[1]]
gap = max(range(1, 9), key=lambda gap: (len(follows(gap)), -gap)); quieter = follows(gap)
echo = gap if 5 * len(quieter) >= 2 * len(clear(here)) and len(quieter) > 4 else 0
for position in range(size):
    line = [" ".join(filter(None, (f"{pitch_name(pitch)}{side} {level:.0f}", some, "over" if over(here, at, pitch) else "",
                                   "echo" if echo and ECHO[0] <= fall(((at - echo) % size, pitch), echo) <= ECHO[1] else "")))
            for (at, pitch), (level, side, some) in sorted(here.items()) if at == position]
    if line: print(f"{position // 16 + 1}:{position % 16 // 4 + 1}-{position % 4 + 1}  " + ", ".join(line))
print('Treat "only in" and "echo" as candidates. Check for a fresh strike of the same sound before adding a track or note.')
print(f"echo: {len(quieter)} of {len(clear(here))} clear starts come back {gap} sixteenths later, {statistics.median(quieter):.0f} dB quieter" if echo else "echo: none found")
if args.against:
    for text, one, two in ((args.repeat, here, other), (args.against, other, here)):
        only = collections.Counter(pitch for at, pitch in clear(one) if not any((at + step, pitch) in two for step in (-1, 0, 1)))
        print(f"only in {text}: " + (", ".join(f"{pitch_name(pitch)} at {number} places" for pitch, number in sorted(only.items())) or "nothing"))
