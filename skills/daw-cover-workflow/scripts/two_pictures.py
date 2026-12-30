"""Draw the original and a trial one above the other, over the same seconds, to see where each begins and ends. Needs Python 3 and ffmpeg.

usage: two_pictures.py original.wav[@START] trial.wav[@START] --seconds LENGTH --out pair.png [--replace]
Above the original, below the trial. Across is time, up is pitch (0 to 5000 Hz), bright is loud; both are drawn equally loud.
A line every half second, from the left edge on. 4 to 12 seconds: a longer piece is too narrow to read.
Loudness alone takes the sound of another instrument, left over by the split, for the end of a voice. In the picture a voice has
many lines one above the other that bend together, and a low instrument has one or two straight ones at the bottom.
Then look at the picture and write down begin and end of every group of words. A picture that is there already
stays as it is, and 2 comes back; --replace draws over it. Exit status: 0 drawn, 2 the input could not be used.
"""
import argparse, pathlib, re, subprocess
from midi_notes import stop, unused
from sound import form, one_channel, source

WIDE, HIGH, SHORT, LONG = 1500, 380, 4, 12
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("trial"); parser.add_argument("--seconds", type=float, required=True)
parser.add_argument("--out", required=True, type=pathlib.Path); parser.add_argument("--replace", action="store_true"); args = parser.parse_args()
if not SHORT <= args.seconds <= LONG: stop(f"--seconds must be {SHORT} to {LONG}")
if args.out.suffix.lower() != ".png": stop("--out must end in .png")
unused(args.out, args.replace)
inputs, drawn = [], []
for number, text in enumerate((args.original, args.trial)):
    path, start = source(text); rate, _, length, _ = form(path)
    if start < 0: stop(f"{path}: START must not be negative")
    if start + args.seconds > length / rate + .001: stop(f"{path} ends at {length / rate:.2f} s, before {start + args.seconds:.2f} s")
    piece = ["-ss", f"{start:.6f}", "-t", f"{args.seconds:.6f}", "-i", path]
    told = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *piece, "-af", f"{one_channel(path)},highpass=f=150,volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    peak = float((re.search(r"max_volume: (\S+) dB", told) or stop(f"cannot read {path}: {told.strip()[-200:]}"))[1])
    if peak < -80: stop(f"{path} is silent there")
    inputs += piece; line = WIDE / args.seconds / 2
    drawn.append(f"[{number}:a]{one_channel(path)},volume={-peak:.1f}dB,showspectrumpic=s={WIDE}x{HIGH}:legend=0:stop=5000:scale=log:drange=60,drawgrid=w={line:.4f}:h={HIGH}:t=1:c=white@0.35[p{number}]")
done = subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(drawn) + ";[p0][p1]vstack", "-frames:v", "1", str(args.out)], capture_output=True, text=True)
if done.returncode: stop(f"cannot draw: {done.stderr.strip()[-300:]}")
print(f"{args.out}: above {args.original}, below {args.trial}, {args.seconds:g} s across, one line every half second")
