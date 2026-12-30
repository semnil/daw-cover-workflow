"""Compare the loudness of a trial with the original, band by band, before asking anyone to listen. Needs Python 3 and ffmpeg.

usage: band_levels.py original.wav[@START] trial.wav[@START] [--seconds LENGTH] [--at SECOND,SECOND,...] [--louder DB] [--limit DB] [--side [--low]]
START and LENGTH are in seconds, so two parts of one comparison file can be measured too.
--at      measure several places in one run: each is added to both STARTs. Give all places that will be listened to
--louder  how much quieter the trial was made on purpose; it is raised by this before comparing
--limit   largest gap that passes, default 2 dB, with --side 5 dB
--side    measure how wide the sound is instead of how loud: left minus right, halved. What is equal on both sides is gone
          then. All below 120 Hz is cut off first and has no column: kick, snare and bass are often in the middle on purpose
--low     with --side: keep what is below 120 Hz and give it its column, to make the lowest range as wide as the original
"gap" is the trial minus the original in dB; "*" marks a gap over the limit, "." a band that is more than 50 dB below
the whole sound in both files, too quiet to matter. "crest" is the peak minus the average: a
trial with a higher crest sounds quieter than the original at the same average level, and has to be limited before it
can be raised. With --at only the gaps are printed, one line for each place.
A file that is silent, or that ends before a place does, is refused. With --side a trial whose left and right are equal is a
finding ("no width"); an original like that is refused, because it says nothing about the width.
Exit status: 0 every gap is within the limit, 1 at least one is not, 2 a file could not be measured.
"""
import argparse, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from midi_notes import WORKERS, stop
from sound import source

BANDS = {"all": "", "below 120 Hz": "lowpass=f=120", "120-500 Hz": "highpass=f=120,lowpass=f=500",
         "500-2000 Hz": "highpass=f=500,lowpass=f=2000", "2-6 kHz": "highpass=f=2000,lowpass=f=6000",
         "above 6 kHz": "highpass=f=6000"}

SIDE = "aformat=channel_layouts=stereo,pan=mono|c0=0.5*c0-0.5*c1"
NO_LOW = ",firequalizer=gain='if(lt(f,120),-90,0)':delay=0.1"
ONLY_LOW = "firequalizer=gain='if(lt(f,120),0,-90)':delay=0.1"      # steep: the width just above 120 Hz is far louder and would leak in
LIMIT, WIDE, NOTHING = 2, 5, -90       # dB: largest gap in loudness, largest gap in width, silence

def measure(task):
    text, at, seconds, band, side = task; path, start = source(text); begin = start + at
    if begin < 0: return f"{text}: the place begins before the file does"
    command = ["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{begin:.6f}", *(["-t", str(seconds)] if seconds else []),
               "-i", path, "-af", ",".join(filter(None, (side, band, "volumedetect"))), "-f", "null", "-"]
    log = subprocess.run(command, capture_output=True, text=True).stderr
    clock = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log); ends = int(clock[1]) * 3600 + int(clock[2]) * 60 + float(clock[3]) if clock else 0
    if clock and begin + (seconds or 0) > ends + .05: return f"{text}: ends at {ends:.1f} s, but {begin + (seconds or 0):.1f} s is needed"
    found = {kind: float(value) for kind, value in re.findall(r"(mean|max)_volume: (-?[\d.]+)", log)}
    if not band and found.get("mean", 0) < NOTHING:
        if not side: return f"{text} is silent at {at:g} s"
        plain = measure((text, at, seconds, "", ""))
        if isinstance(plain, str): return plain
    return (found["mean"], found["max"]) if len(found) == 2 else f"cannot measure {text} at {at:g} s:\n{log[-400:]}"

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("trial"); parser.add_argument("--seconds", type=float)
parser.add_argument("--at", type=lambda text: [float(part) for part in text.split(",")]); parser.add_argument("--louder", type=float, default=0)
parser.add_argument("--limit", type=float); parser.add_argument("--side", action="store_true"); parser.add_argument("--low", action="store_true")
args = parser.parse_args(); places = args.at or [0]
if args.limit is None: args.limit = WIDE if args.side else LIMIT
if args.low and not args.side: stop("--low needs --side")
if args.low: BANDS["below 120 Hz"] = ONLY_LOW
elif args.side: del BANDS["below 120 Hz"]
if args.at and not args.seconds: stop("--at needs --seconds")
tasks = [(text, at, args.seconds, band, (SIDE if args.low else SIDE + NO_LOW) if args.side else "") for at in places for band in BANDS.values() for text in (args.original, args.trial)]
with ThreadPoolExecutor(WORKERS) as pool: values = list(pool.map(measure, tasks))
for value in values: isinstance(value, str) and stop(value)
flat = [[at for at, value in zip(places, values[k::2 * len(BANDS)]) if args.side and value[0] < NOTHING] for k in (0, 1)]
if flat[0]: stop(f"{args.original} at {flat[0][0]:g} s: left and right are equal, so it says nothing about the width. Is it a mono file?")
pairs = [(one, (two[0] + args.louder, two[1] + args.louder)) for one, two in zip(values[::2], values[1::2])]
gaps = [two[0] - one[0] for one, two in pairs]; whole = [pairs[k - k % len(BANDS)] for k in range(len(pairs))]
quiet = [all(mean < all_mean - 50 for (mean, _), (all_mean, _) in zip(pair, both)) for pair, both in zip(pairs, whole)]
marks = ["." if faint else "*" if abs(gap) > args.limit else " " for gap, faint in zip(gaps, quiet)]; far = marks.count("*")
if args.at:
    print("place  " + "".join(f"{name:>14s}" for name in BANDS))
    for k, at in enumerate(places): print(f"{at:6.1f} " + "".join(f"{gap:+13.1f}{mark}" for gap, mark in list(zip(gaps, marks))[k * len(BANDS):(k + 1) * len(BANDS)]))
else:
    print(f"{'band':14s} original   trial     gap   crest original / trial")
    for name, ((mean1, peak1), (mean2, peak2)), gap, mark in zip(BANDS, pairs, gaps, marks):
        print(f"{name:14s} {mean1:8.1f} {mean2:7.1f} {gap:+7.1f}{mark}  {peak1 - mean1:.1f} / {peak2 - mean2:.1f}")
if flat[1]: print("no width, left and right of the trial are equal: at " + ", ".join(f"{at:g} s" for at in flat[1]))
print(f"{far} bands are more than {args.limit:g} dB apart (*)" if far else f"every band within {args.limit:g} dB"); raise SystemExit(1 if far else 0)
