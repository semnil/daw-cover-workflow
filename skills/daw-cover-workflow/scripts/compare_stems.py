"""Find where a separated voice drops out, and compare separations from different apps. Needs Python 3 and ffmpeg.

usage: compare_stems.py --bpm 120 [--bar1 SECONDS] [--at BAR,BAR] [--repeat FIRST-LAST=COPY] name=voice.wav [name=voice.wav ...]
--bar1    where bar 1 starts in the files, in seconds
--at      three bars or more in which the same words are sung; prints the level of every 16th note and names the
          16th notes more than 12 dB quieter than the median as possible gaps in the voice.
          A shared gap is counted separately. It could be a rest or a sound lost by every separation.
--repeat  the same recording heard twice, for example 9-24=41 for bars 9-24 that return at bar 41. Prints how many
          sung 16th notes differ by more than 6 dB. Verify that the two passages use the same recording.
Give --at or --repeat, or both. Levels are in dB against the loud notes of each voice (louder than nine in ten of its
16th notes that sound), so a quieter file is judged alike; "." is more than 26 below. Assumes 4/4 and one tempo.
Exit status: 0 no individual gap flags and at most 5 % differing 16th notes per voice, 1 either check flags a voice,
2 input could not be used. Check candidates and coverage against the unsplit original before choosing a separation.
"""
import argparse, statistics
from midi_notes import stop
from sound import RATE, SILENT, bars_of, decibel, load, power

SUNG, FAR, DROPPED, LIMIT = -14, 6, 12, .05      # dB against the loud notes, dB, dB, share of the 16th notes

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--bar1", type=float, default=0)
parser.add_argument("--at", type=bars_of, default=[]); parser.add_argument("--repeat", action="append", default=[])
parser.add_argument("voices", nargs="+")
args = parser.parse_args(); bars, cell, copies = args.at, 15 / args.bpm, []
for text in args.repeat:
    span, _, copy = text.partition("=")
    if not copy.isdigit(): stop(f"--repeat {text}: write it as 41-56=105")
    copies.append((bars_of(span), int(copy)))
if not bars and not copies: stop("nothing to compare: give --at, --repeat or both")
if bars and len(bars) < 3: stop("--at: give at least three bars with the same words; with two nobody can say which one is wrong")

def levels(path):
    left, right = load(path, args.bar1, "highpass=f=120"); voice = left.__class__("f", ((x + y) / 2 for x, y in zip(left, right)))
    found = [decibel(power(voice, i * cell, cell)) for i in range(int(len(voice) / RATE / cell))]
    needed = max([*bars, *(copy + len(span) - 1 for span, copy in copies), *(span[-1] for span, _ in copies)])
    if len(found) < needed * 16 - 15: stop(f"{path}: ends in bar {len(found) // 16 + 1}, but bar {needed} is needed")
    sounding = sorted(value for value in found if value > -60) or stop(f"{path}: silent")
    loud = sounding[len(sounding) * 9 // 10]; return [value - loud for value in found] + [SILENT] * 16

voices = {}
for text in args.voices:
    name, _, path = text.partition("=")
    if not path: stop(f"{text}: write it as name=voice.wav")
    voices[name] = levels(path)
width, counts, over, rests = max(map(len, voices)), dict.fromkeys(voices, 0), 0, 0
for bar in bars:
    for name, level in voices.items():
        print(f"bar {bar:4d} {name:{width}s}", " ".join(f"{x:4.0f}" if x > -26 else "   ." for x in level[(bar - 1) * 16:bar * 16]))
for k in range(16) if bars else ():
    cells = {(bar, name): level[(bar - 1) * 16 + k] for bar in bars for name, level in voices.items()}
    middle, gaps = statistics.median(cells.values()), {}
    for (bar, name), value in cells.items():
        if middle > SUNG and value < middle - DROPPED: gaps.setdefault(bar, {})[name] = middle - value
    for bar, names in gaps.items():
        if len(names) == len(voices) > 1:
            rests += 1
            print(f"quiet in every voice at bar {bar} {k // 4 + 1}-{k % 4 + 1}: check for a rest or shared gap")
            continue
        for name, gap in names.items():
            counts[name] += 1
            over = 1
            print(f"{name:{width}s} possible gap at bar {bar} {k // 4 + 1}-{k % 4 + 1}: {gap:.0f} dB quieter than the median")
if rests: print(f"shared quiet positions: {rests}")
if bars:
    for name in voices:
        print(f"{name}: {counts[name]} possible gaps ({16 * len(bars)} sixteenths requested, shared gaps excluded from the count)")
for name, level in voices.items() if copies else ():
    pairs = [(level[i], level[i + (copy - span[0]) * 16]) for span, copy in copies for bar in span for i in range((bar - 1) * 16, bar * 16)]
    pairs = [pair for pair in pairs if max(pair) > SUNG] or stop(f"{name}: nothing is sung in --repeat")
    far = sum(abs(one - two) > FAR for one, two in pairs)
    over |= far > LIMIT * len(pairs)
    print(f"{name:{width}s} {far} of {len(pairs)} sung 16th notes differ by more than {FAR} dB between the two copies")
print("Check coverage and candidates against the unsplit original. Fewer differences can mean missing sound.")
raise SystemExit(over)
