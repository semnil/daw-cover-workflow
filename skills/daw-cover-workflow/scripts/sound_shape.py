"""Does a new sound swell and die away like the old one? Needs Python 3 and ffmpeg.

usage: sound_shape.py NAME=old.wav[@BAR1],new.wav[@BAR1] [NAME=... ...] --bpm 120
Two sounds with the same average loudness, even in every range of pitch, can move differently: a noise that swells for a second and
a half against one that jumps up at the end, a cymbal that is cut off, an echo or a reverb that is missing. Use it for effects and
cymbals first, then for every part that got another sound. old.wav is the accepted sound, or the separated original.
@BAR1     where bar 1 begins in the file, default 0; negative when the export starts later
The loudness is read every 0.1 s, left and right together. The usual difference between the two files is taken off first, so a fader
does not matter. Quieter than 30 dB below the loud places of a file counts as silent.
Printed: for each part the share of its sounding time in which the two are more than 10 dB apart, then the places where that lasts
0.4 s or longer: "weaker" or "stronger" is the new sound. Exit status: 0 no such place, 1 found some, 2 could not measure.
1 is not yet a fault: listen to the place in the whole song. It does not notice a different tone (band_levels.py), a different width
(band_levels.py --side) or an echo more than 30 dB below the sound itself. Assumes 4/4 and one tempo.
"""
import argparse, statistics
from midi_notes import stop
from sound import RATE, SILENT, decibel, load, place, power, source, spread_out

STEP, DEEP, APART, LASTS, SHOWN = .1, 30, 10, 4, 5     # seconds; dB; dB; steps; places to print for each part

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("parts", nargs="+", metavar="NAME=old.wav,new.wav"); parser.add_argument("--bpm", type=float, required=True)
args = parser.parse_args(); jobs = []
if args.bpm <= 0: stop("--bpm must be more than 0")
for item in args.parts:
    name, equal, files = item.partition("="); old, comma, new = files.partition(",")
    if not (equal and comma and old and new): stop(f"write it as NAME=old.wav,new.wav: {item}")
    jobs.append((name, source(old), source(new)))

def levels(file):
    sound = load(*file); steps = int(len(sound[0]) / RATE / STEP)
    found = [decibel(sum(power(side, k * STEP, STEP) for side in sound) / 2) for k in range(steps)]
    heard = sorted(level for level in found if level > SILENT + 40)
    if not heard: stop(f"{file[0]}: silent")
    floor = heard[int(len(heard) * .95)] - DEEP                      # the loud places, without a single peak
    return [max(level, floor) - floor for level in found]            # 0: silent, DEEP: as loud as the loud places

def look(job):
    name, old, new = job; one, two = levels(old), levels(new); size = max(len(one), len(two))
    one, two = (values + [0] * (size - len(values)) for values in (one, two))
    both = [b - a for a, b in zip(one, two) if a and b]
    if not both: return name, 1, [(0, size, None)]
    usual = statistics.median(both); apart = [b - a - usual if a or b else 0 for a, b in zip(one, two)]
    # where one file is silent, only the part of the difference that is above the floor of both can be known
    apart = [min(0, d) if not b and a else max(0, d) if not a and b else d for a, b, d in zip(one, two, apart)]
    spans, k = [], 0
    while k < size:
        end = k
        while end < size and abs(apart[end]) > APART and apart[end] * apart[k] > 0: end += 1
        if end - k >= LASTS: spans.append((k, end, statistics.mean(apart[k:end])))
        k = max(end, k + 1)
    return name, sum(abs(d) > APART for d in apart) / sum(1 for a, b in zip(one, two) if a or b), spans

bad = 0
for name, share, spans in spread_out(look, jobs):
    bad += bool(spans); print(f"{name:14s} {'differs' if spans else 'ok':8s} apart {share * 100:3.0f} % of the time, {len(spans)} places")
    for first, end, much in sorted(spans, key=lambda span: span[0] - span[1])[:SHOWN]:
        at = first * STEP; print(f"    {place(at * args.bpm / 15):12s} {at:6.1f} s for {(end - first) * STEP:4.1f} s: " + ("the two never sound at the same time" if much is None else f"{'stronger' if much > 0 else 'weaker'} by {abs(much):.0f} dB"))
print(f"{len(jobs)} parts, {bad} move differently"); raise SystemExit(1 if bad else 0)
