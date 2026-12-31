"""Find possible echoes of a part in the original, left and right apart, and compare them with a trial. Needs Python 3 and ffmpeg.

usage: echo_sides.py song.mid original.wav[@BAR1] [trial.wav[@BAR1]] --track SOURCE --bpm 120
                     --with NAME,NAME|none [--bars 9-40] [--gaps 24] [--limit DB]
SOURCE is the track whose echo is searched: its notes must be in the MIDI already, the echo itself need not be.
original.wav is the separated original that holds this part; trial.wav your own sound with the same instruments in it.
--with    the other tracks of the MIDI that sound in these files, or none. A part that is not in the files must not be named: it
          would hide echoes. A part that is in them and not named can look like an echo
--bars    bars to use, default all; choose bars without voice
--gaps    longest distance to search, in sixteenths, default 24
Only pitches are measured that no other note of the MIDI covers at that moment, and never later than the next note of the same
pitch in SOURCE; distances where fewer than a quarter of the notes can be measured are left out and named as "not measured":
an echo can be there all the same. For each other distance: how much quieter than the source note the left and the right are,
middle of all notes.
A repeat is an echo candidate on a side when the pitch starts there again (it rises by more than 8 dB) and is 4-26 dB quieter.
An echo that goes left and right in turn looks like fewer repeats in the middle when both sides are measured together.
Check for a fresh attack of the same instrument before attributing a candidate to a delay.
Exit status: without trial.wav, 0 if any candidate is found and 1 otherwise. With a trial, 0 requires at least one
reference candidate, all matched on the same sides, and level differences within --limit (default 4 dB) at all
candidate positions in either file. Otherwise 1. Exit 2 means unusable input or insufficient measurements.
No candidate in the measured range does not rule out a delayed repeat.
"""
import argparse, collections, statistics
from midi_notes import read_midi, stop
from sound import RISE, bars_of, hertz, load, must_reach, source, spread_out, tone

ECHO, FEWEST, NEAR = (4, 26), .25, (0, -2, -1, 1, 2, 12, 19, 24, 28, 31)     # dB; part of the notes; what covers a pitch: itself, its neighbours, overtones
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("original"); parser.add_argument("trial", nargs="?")
parser.add_argument("--track", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--with", dest="others", required=True, type=lambda text: [] if text == "none" else text.split(",")); parser.add_argument("--bars", type=bars_of)
parser.add_argument("--gaps", type=int, default=24); parser.add_argument("--limit", type=float, default=4)
args = parser.parse_args(); args.gaps > 1 or stop("--gaps must be 2 or more"); tracks, cell = read_midi(args.midi), 15 / args.bpm
for name in [args.track, *args.others]: tracks.get(name) or stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}")
covering, own = collections.defaultdict(list), collections.defaultdict(set)
for name in args.others:
    if name != args.track:
        for start, length, pitch, _ in tracks[name]:
            for step in NEAR: covering[pitch + step].append((start * 4, (start + length) * 4))
for start, length, pitch, _ in tracks[args.track]:
    own[pitch].add(round(start * 4))
    for step in NEAR[1:]: covering[pitch + step].append((start * 4, (start + length) * 4))
asked, asking = [], 0
for start, _, pitch, _ in tracks[args.track]:
    i = round(start * 4)
    if args.bars and i // 16 + 1 not in args.bars: continue
    asking += 1
    for gap in range(2, args.gaps + 1):
        if any(i + step in own[pitch] for step in (gap - 1, gap, gap + 1) if step): break
        if not any(first < i + gap + .9 and last + .6 > i + gap - 1 for first, last in covering[pitch]): asked.append((gap, i, pitch))
if not asking: stop(f"{args.track} has no notes in these bars")
if not asked: stop("every note is covered by another one: nothing can be measured")

def repeats(text):
    """{gap: (notes, [level left, level right] against the source, [rise left, rise right])}"""
    sound = load(*source(text)); must_reach(sound, max(i for _, i, _ in asked) * cell, text)
    def measure(task):
        gap, i, pitch = task; hz, size = hertz(pitch), cell - .004; first = max(tone(side, i * cell + .004, size, hz) for side in sound)
        now, then = ([tone(side, (i + gap) * cell + offset, size, hz) for side in sound] for offset in (.004, -size - .002)); return gap, first, now, then
    table = collections.defaultdict(list)
    for gap, first, now, then in spread_out(measure, asked): table[gap].append((first, now, then))
    if max(first for rows in table.values() for first, _, _ in rows) < -60: stop(f"{text}: silent at the notes, check BAR1")
    found = {gap: (len(rows), *([statistics.median(f(first, now[side], then[side]) for first, now, then in rows) for side in (0, 1)] for f in (lambda a, b, c: b - a, lambda a, b, c: b - c)))
            for gap, rows in sorted(table.items()) if len(rows) >= max(8, FEWEST * asking)}
    return found or stop(f"{asking} notes, and no distance at which enough of them can be measured: choose more bars")

def echoes(found): return {(gap, side): level[side] for gap, (_, level, rise) in found.items() for side in (0, 1) if rise[side] > RISE and ECHO[0] <= -level[side] <= ECHO[1]}
results, bad = [(text, repeats(text)) for text in (args.original, args.trial) if text], 0
for text, found in results:
    print(f"{text}\n  sixteenths later  notes    left  right   (dB against the source; * echo candidate)")
    marks = echoes(found)
    for gap, (count, level, _) in found.items():
        if min(-value for value in level) <= ECHO[1] and any((gap, side) in marks for side in (0, 1)): print(f"  {gap:16d}  {count:5d}  " + " ".join(f"{level[side]:+6.0f}{'*' if (gap, side) in marks else ' '}" for side in (0, 1)))
    print("  echo: " + (", ".join(f"{gap} later {'left right'.split()[side]} {value:+.0f}" for (gap, side), value in marks.items()) or "none found in the measured range"))
    spans = []
    for gap in range(2, args.gaps + 1):
        if gap in found: continue
        if spans and spans[-1][1] == gap - 1: spans[-1][1] = gap
        else: spans.append([gap, gap])
    if spans: print("  not measured, too few notes are free there: " + ", ".join(f"{a}-{b}" if a < b else str(a) for a, b in spans) + " later")
first = echoes(results[0][1])
if not args.trial: raise SystemExit(0 if first else 1)
second, level = echoes(results[1][1]), [found for _, found in results]
for gap, side in sorted(first.keys() | second.keys()):
    one, two = (found[gap][1][side] if gap in found else -99 for found in level); name = f"{gap} later {'left right'.split()[side]}"
    if (gap, side) not in second:
        bad += 1
        print(f"candidate only in the original: {name}, original {one:+.0f} dB, trial {two:+.0f} dB")
    elif (gap, side) not in first and abs(two - one) > args.limit:
        bad += 1
        print(f"candidate only in the trial: {name}, original {one:+.0f} dB, trial {two:+.0f} dB")
    elif abs(two - one) > args.limit: bad += 1; print(f"{name}: trial {two - one:+.0f} dB against the original")
if not first: print("no reference candidate in the measured range: check the source and search limits")
if bad: print(f"{bad} differences")
elif first: print(f"candidate levels agree within {args.limit:g} dB at {len(first)} reference positions")
raise SystemExit(0 if first and not bad else 1)
