"""Find the moment at which a sung or bowed note has slid to its next pitch, in 5 ms steps. Needs Python 3 and ffmpeg.

usage: glide_end.py voice.wav --bpm 120 --to A3 --at 20:3-3,36:3-3 [--from B3] [--bar1 SECONDS] [--ruler MS] [--within SIXTEENTHS]
--at      where the second note is thought to begin, as BAR:BEAT-SIXTEENTH (3-4.5 is half a sixteenth after
          3-4); give every repeat of the same words
--from    pitch before the slide, default: any other pitch. Octaves are ignored, so a doubled voice does no harm
--ruler   the delay of this measurement itself. Run the script first on an exported guide whose notes lie exactly on
          --at: the middle that it prints is the ruler. It is subtracted
--within  how far around --at to search, default 3
Prints the time of the arrival for each place, against --at, and the nearest 32nd note for the middle of all.
Exit status: 0 more than half of the places (two at least) agree within 25 ms, 1 they do not or there is only one place,
2 unusable input. A wrong --bar1 only moves the result, so check it with another script first.
"""
import argparse, math, re, statistics
from midi_notes import stop
from sound import RATE, dot, load, spread_out

STEP, WINDOW, NEAR, CLEAN = .005, .04, .6, .25      # seconds, seconds, semitones from the goal, 0 is a pure tone and 1 is noise
LOWEST, HIGHEST = 80, 900                           # Hz

def number(name):
    found = re.fullmatch(r"([A-G])(#?)(-?\d)", name) or stop(f"{name} is not a pitch such as F3 or C#4")
    return {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[found[1]] + len(found[2]) + 12 * int(found[3]) + 12
def place(text):
    found = re.fullmatch(r"(\d+):([1-4])-([1-4](?:\.5)?)", text) or stop(f"--at {text}: write it as 46:3-3")
    return (int(found[1]) - 1) * 16 + (int(found[2]) - 1) * 4 + float(found[3]) - 1
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("sound"); parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--to", type=number, required=True)
parser.add_argument("--at", type=lambda text: text.split(","), required=True); parser.add_argument("--from", type=number, dest="before")
parser.add_argument("--bar1", type=float, default=0); parser.add_argument("--ruler", type=float, default=0)
parser.add_argument("--within", type=float, default=3)
args = parser.parse_args()
cell, places = 15 / args.bpm, list(map(place, args.at))
voice = [x + y for x, y in zip(*load(args.sound, args.bar1, "highpass=f=80,lowpass=f=2500"))]

def pitch_at(at):
    """Pitch as a MIDI number with fractions around one moment, None where there is no clear tone (YIN method)"""
    size, longest = round(WINDOW * RATE), RATE // LOWEST; first = round(at * RATE) - (size + longest) // 2
    part = voice[max(0, first):first + size + longest + 1]
    if first < 0 or len(part) <= size + longest: return None
    head = part[:size]; own = dot(head, head)
    if own / size < 1e-7: return None
    moved, total, scaled = own, 0, [1.0]
    for lag in range(1, longest + 1):
        moved += part[lag + size - 1] ** 2 - part[lag - 1] ** 2
        difference = own + moved - 2 * dot(head, part[lag:lag + size]); total += difference; scaled.append(difference * lag / total if total > 0 else 1)
    shortest = RATE // HIGHEST
    lag = next((k for k in range(shortest, longest) if scaled[k] < CLEAN and scaled[k] <= scaled[k + 1]), None)
    if lag is None: return None
    left, middle, right = scaled[lag - 1:lag + 2]; bend = left - 2 * middle + right
    return 69 + 12 * math.log2(RATE / (lag + (.5 * (left - right) / bend if bend > 0 else 0)) / 440)

def off(pitch, goal): return abs((pitch - goal + 6) % 12 - 6)
def arrival(sixteenth):
    """Milliseconds from --at to the first moment at the goal, after the note before it"""
    steps = range(round(-args.within * cell / STEP), round(args.within * cell / STEP) + 1); before, found = 0, []
    for k in steps:
        pitch = pitch_at(sixteenth * cell + k * STEP)
        if pitch is None: continue
        if off(pitch, args.to) < NEAR: found += [k * STEP * 1000] if before >= 4 else []; before *= bool(found)
        elif args.before is None or off(pitch, args.before) < NEAR: before, found = before + 1, []
        if len(found) == 4: return found[0]       # 20 ms on another pitch, then 20 ms here
    return None

found = [None if value is None else value - args.ruler for value in spread_out(arrival, places)]
for text, value in zip(args.at, found): print(f"{text:>8s}  " + ("no slide found" if value is None else f"{value:+5.0f} ms"))
good = [value for value in found if value is not None]
if not good: stop("no slide found at any place; check --to, --from and --bar1")
middle = statistics.median(good); half = cell * 500; nearest = round(middle / half)
close = sum(abs(value - middle) <= 25 for value in good)
print(f"middle {middle:+.0f} ms: nearest is {abs(nearest)} thirty-seconds {'after' if nearest > 0 else 'before'} --at" if nearest else f"middle {middle:+.0f} ms: --at itself is nearest")
print(f"{close} of {len(places)} places agree within 25 ms"); raise SystemExit(0 if close >= 2 and 2 * close > len(places) else 1)
