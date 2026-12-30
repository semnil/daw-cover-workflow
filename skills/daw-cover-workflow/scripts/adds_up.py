"""Do these files, played together, give exactly that file? Needs Python 3 and ffmpeg.

usage: adds_up.py whole.wav part.wav part.wav [part.wav ...]
For files that are handed over as a set, such as a song without the guide, the guide alone, and both together: whoever plays
the parts at the same time must hear what the whole one holds. All must have the same length, sample rate, number of
channels and bits; then the parts are subtracted from the whole.
Two exports of one project do not pass when a synth plays in them: it starts its waves anew each time. Use lost_notes.py.
Exit status: 0 same form, and nothing but rounding is left over; 1 not so; 2 the input could not be used.
"""
import argparse, math, re, subprocess
from midi_notes import stop
from sound import RATE, decibel, dot, form, load

STEPS = 4               # steps of the coarsest file: rounding can leave this much
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("whole"); parser.add_argument("parts", nargs="+"); args = parser.parse_args()
paths = [args.whole, *args.parts]
if len(paths) < 3: stop("give the whole file and at least two parts")
if len(set(paths)) < len(paths): stop("a file is given twice")

forms = [form(path) for path in paths]
for path, (rate, channels, length, bits) in zip(paths, forms): print(f"{path.rpartition('/')[2]:32s} {rate} Hz  {channels} channels  {bits} bits  {length / rate:.3f} s")
if len(set(forms)) > 1: print("not the same form: the parts cannot simply be played together"); raise SystemExit(1)

minus = f"[0:a]volume=-1[n];[n]" + "".join(f"[{k}:a]" for k in range(1, len(paths))) + f"amix=inputs={len(paths)}:normalize=0,astats=measure_perchannel=none:measure_overall=Peak_level"
told = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *(word for path in paths for word in ("-i", path)), "-filter_complex", minus, "-f", "null", "-"], capture_output=True, text=True).stderr
peak = re.search(r"Peak level dB: (\S+)", told) or stop(f"cannot subtract: {told.strip()[-300:]}")
rest, line = float(peak[1]), 20 * math.log10(STEPS / 2 ** (min(one[3] for one in forms) - 1))
if rest <= line: print(f"the parts together are the whole file; the rest is {rest:.0f} dB, which is rounding"); raise SystemExit(0)
whole, *parts = [load(path) for path in paths]; levels = []
for i in range(0, len(whole[0]), RATE):
    apart = [[a - sum(more) for a, *more in zip(side[i:i + RATE], *(part[k][i:i + RATE] for part in parts))] for k, side in enumerate(whole)]
    levels.append((decibel(sum(dot(side, side) for side in apart) / len(apart[0]) / 2), i // RATE))
first = next((second for level, second in levels if level > max(levels)[0] - 20), 0)
print(f"NOT the same: the rest is {rest:.1f} dB at its peak, loudest at {max(levels)[1]} s ({max(levels)[0]:.0f} dB), from {first} s on. find_gains.py tells the level of each part and a shift")
raise SystemExit(1)
