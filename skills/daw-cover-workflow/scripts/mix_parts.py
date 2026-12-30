"""Add exported parts to one sound file, with the place, fader and pan of each. Needs Python 3 and ffmpeg.

usage: mix_parts.py part.wav[@BAR1][=GAIN[,PAN]] [part.wav[@BAR1][=GAIN[,PAN]] ...] --out OUT.wav [--replace] [--like earlier.wav[@BAR1]]
A region that a DAW exports begins where the region begins, and can lack the fader and the pan of its track.
@BAR1   where bar 1 begins in that file, in seconds; negative when the file starts later (from bar 9 at 120 BPM: @-16)
=GAIN   in dB, left and right: =-5, or =-6/1 when they differ. Default 0
PAN     the number at a pan knob that goes from -64 (left) to 63 (right) and only makes the other side quieter: =0,-32. At -32
        the right side is multiplied by 1 - 32/64, squared (-12 dB), and at -64 it is gone. For a DAW whose knob works in
        another way, find both sides with --like and write them as =LEFT/RIGHT. A knob that moves sound to the other side does not fit
--like  an earlier mix of the SAME parts, with faders: finds the gains that fit best, left and right, prints them, uses them,
        and measures what is left when both are subtracted. Only for parts that play recorded sounds, such as drums: a
        synth starts its waves anew on every export, so nothing cancels
OUT.wav begins at bar 1. When it is there already, it stays as it is, and 2 comes back; --replace writes over it.
The last line tells how loud its loudest moment is: a file with 16 or 24 bits cuts off what is above 0 dB. Exit status: 0 written (with --like: nothing is left over), 1 written, but the
parts are not those of the earlier mix: at more than two sixteenths of a second the rest is above -45 dB (or 30 dB below the
loudest moment of a quiet mix), or a part is NOT IN THE MIX (needs less than -60 dB) or UPSIDE DOWN; 2 the input could not
be used.
"""
import argparse, math, operator, pathlib, re, subprocess
from midi_notes import stop, unused
from sound import RATE, SILENT, decibel, dot, load, source, spread_out

REST, BELOW, GONE, STEP = -45, 30, -60, RATE // 16        # dB, dB, dB, samples
LEFT, RIGHT = 64, 63                                      # the ends of the pan knob
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("parts", nargs="+"); parser.add_argument("--out", required=True); parser.add_argument("--like"); parser.add_argument("--replace", action="store_true")
args = parser.parse_args()
parts, gains, given = [], [], False
for text in args.parts:
    where, _, gain = text.rpartition("=") if re.search(r"=[-+.\d/,]+$", text) else (text, "", "0"); given |= where != text
    gain, comma, pan = gain.partition(",")
    try: sides = [float(side) for side in gain.split("/")]; sides[2:] and float("more than two"); parts.append(source(where)); pan = float(pan) if comma else 0
    except ValueError: stop(f"{text}: write the gain as =-5 or =-6/1, and with the pan as =0,-32")
    if not -LEFT <= pan <= RIGHT: stop(f"{text}: the pan goes from {-LEFT} to {RIGHT}")
    gains.append([10 ** (sides[0] / 20) * (1 - max(0, pan) / RIGHT) ** 2, 10 ** (sides[-1] / 20) * (1 + min(0, pan) / LEFT) ** 2])
if args.like and given: stop("give either gains or --like, not both")
if pathlib.Path(args.out).resolve() in [pathlib.Path(path).resolve() for path, _ in parts] + ([pathlib.Path(source(args.like)[0]).resolve()] if args.like else []): stop(f"{args.out} is one of the inputs")
unused(args.out, args.replace)

def solve(rows):
    """Gauss elimination: [[a, b, ..., result], ...] -> the unknowns; a part that is silent gets 0"""
    size = len(rows)
    for k in range(size):
        best = max(range(k, size), key=lambda n: abs(rows[n][k])); rows[k], rows[best] = rows[best], rows[k]
        if abs(rows[k][k]) < 1e-9: rows[k] = [float(n == k) for n in range(size)] + [0.0]; continue
        for n in range(size):
            if n != k: factor = rows[n][k] / rows[k][k]; rows[n] = [a - factor * b for a, b in zip(rows[n], rows[k])]
    return [rows[k][-1] / rows[k][k] for k in range(size)]

if args.like:
    sounds = [load(path, bar1) for path, bar1 in parts] + [load(*source(args.like))]; size = max(len(sound[0]) for sound in sounds)
    for sound, name in zip(sounds, [*args.parts, args.like]): any(map(any, sound)) or stop(f"{name}: silent from start to end")
    def products(task): side, one, two = task; a, b = sounds[one][side], sounds[two][side]; n = min(len(a), len(b)); return dot(a[:n], b[:n])
    tasks = [(side, one, two) for side in (0, 1) for one in range(len(parts)) for two in range(one, len(parts) + 1)]; found = dict(zip(tasks, spread_out(products, tasks)))
    for side in (0, 1):
        for part, gain in zip(gains, solve([[found[side, min(one, two), max(one, two)] for two in range(len(parts) + 1)] for one in range(len(parts))])): part[side] = gain

def word(left, right): return "NOT IN THE MIX" if max(abs(left), abs(right)) < 10 ** (GONE / 20) else "UPSIDE DOWN" if min(left, right) < -.001 else ""
graph = []
for k, ((path, bar1), (left, right)) in enumerate(zip(parts, gains)):
    about = subprocess.run(["ffmpeg", "-hide_banner", "-i", path], capture_output=True, text=True).stderr; mono = re.search(r"Audio:.*\bmono\b", about)
    if "Audio:" not in about: stop(f"cannot read {path}")
    clock = re.search(r"Duration: (\d+):(\d+):([\d.]+)", about); ends = int(clock[1]) * 3600 + int(clock[2]) * 60 + float(clock[3]) if clock else math.inf
    if bar1 >= ends: stop(f"{path}: ends at {ends:.1f} s, before bar 1 at {bar1:g} s")
    move = f"atrim=start={bar1},asetpts=PTS-STARTPTS" if bar1 >= 0 else f"adelay=delays={round(-bar1 * 48000)}S:all=1"
    graph.append(f"[{k}:a]aresample=48000,pan=stereo|c0={left:.6f}*c0|c1={right:.6f}*c{0 if mono else 1},{move}[p{k}]")
    print(f"{pathlib.Path(path).name:24s} left {20 * math.log10(abs(left) + 1e-9):+7.2f} dB  right {20 * math.log10(abs(right) + 1e-9):+7.2f} dB{'  ' + word(left, right) if word(left, right) else ''}")
graph.append("".join(f"[p{k}]" for k in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0:duration=longest")
done = subprocess.run(["ffmpeg", "-v", "error", "-y", *(word for path, _ in parts for word in ("-i", path)), "-filter_complex", ";".join(graph), "-c:a", "pcm_f32le", args.out], capture_output=True, text=True)
if done.returncode: stop(done.stderr.strip())
told = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", args.out, "-af", "astats=measure_perchannel=none:measure_overall=Peak_level", "-f", "null", "-"], capture_output=True, text=True).stderr
peak = re.search(r"Peak level dB: (\S+)", told) or stop(f"cannot measure {args.out}")
if peak[1] == "-inf": stop(f"every part is silent, and so is {args.out}")
top = f"its loudest moment is {float(peak[1]):+.1f} dB" + (", so a file with 16 or 24 bits would cut it off" if float(peak[1]) > 0 else "")
if not args.like: print(f"{len(parts)} parts in {args.out}; {top}"); raise SystemExit(0)

result, like = load(args.out), sounds[-1]; loud = []; wrong = sum(bool(word(*pair)) for pair in gains)
line = min(REST, max(decibel(max(dot(side[i:i + STEP], side[i:i + STEP]) for side in like) / STEP) for i in range(0, len(like[0]), STEP)) - BELOW)
for i in range(0, size, STEP):
    rest = 0
    for one, two in zip(result, like):
        a, b = one[i:i + STEP], two[i:i + STEP]; n = min(len(a), len(b)); apart = list(map(operator.sub, a[:n], b[:n])) + list(a[n:]) + list(b[n:]); rest = max(rest, dot(apart, apart) / STEP)
    if decibel(rest) > line: loud.append((i / RATE, decibel(rest)))
for at, level in loud[:20]: print(f"{at:7.2f} s after bar 1: the rest is {level:.0f} dB")
print(f"{len(parts)} parts in {args.out}; {top}; the rest is above {line:.0f} dB at {len(loud)} places" + (f"; {wrong} parts do not fit" if wrong else "")); raise SystemExit(1 if len(loud) > 2 or wrong else 0)
