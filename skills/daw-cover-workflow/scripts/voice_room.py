"""Is there room for a voice in this backing? Needs Python 3 and ffmpeg. No sound is written.

usage: voice_room.py backing.wav[@BAR1] voice.wav[@BAR1] [--at 0,2,4]
Use it before a backing is given to people who sing to it: many of them add the voice without turning the backing down.
The voice is brought to the loudness of the whole backing (0), or to that many dB above it (--at), and the two are added.
BAR1 is where bar 1 begins in each file, in seconds. A voice that was split from the original song will do: it is only
measured. A voice as it was recorded has higher peaks than a finished one, so read the line for 4 dB as well.
Nobody sings to the millisecond, and a shift of 0.002 s can move the highest peak by more than 2 dB. So the voice is
added 31 times, up to 0.06 s earlier and later. One of these alone says little about the singers to come.
For each line: the highest peak of the sum (between the samples too) in the middle and in the worst of the 31, in how many of
them it reaches 0 dB, and for how many seconds of the song at most a sample goes over 0 dB. A peak a little over 0 dB can lie
between two samples only: then that last number is 0. It takes about 10 seconds for each line with a song of 4.5 minutes.
Exit status: 0 the first line of --at stays below 0 dB each time, 1 it reaches 0 dB, 2 the input could not be used.
"""
import argparse, math, re, statistics, subprocess
from concurrent.futures import ThreadPoolExecutor
from midi_notes import stop
from sound import WORKERS, form, source

SILENT = -70                # LUFS: what the meter says when it heard nothing, or less than 0.4 s
SHIFTS = [step / 250 for step in range(-15, 16)]       # seconds the voice begins later than written
FULL = -.005                # dB: the meter gives peaks in steps of 0.009 dB here, so from this on 0 dB is reached

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("backing"); parser.add_argument("voice"); parser.add_argument("--at", default="0,2,4")
args = parser.parse_args()
try: above = [float(text) for text in args.at.split(",")]
except ValueError: above = [math.nan]
if not all(map(math.isfinite, above)): stop(f"--at {args.at}: write numbers with commas between them")
(backing, start), (voice, voice_start) = source(args.backing), source(args.voice)

def measure(graph, *paths):
    """Loudness, highest peak in dB, and the seconds with a sample over 0 dB, of what the graph gives"""
    # The summary of the meter is rounded to 0.1 dB, so the values it writes to each piece of 0.1 s are read. The silence at the end fills the last piece.
    meter = "apad=pad_dur=0.2,ebur128=peak=true:metadata=1:framelog=quiet,astats=metadata=1:reset=1:measure_perchannel=none:measure_overall=Peak_level,ametadata=print:file=-"
    done = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *(word for path in paths for word in ("-i", path)), "-filter_complex", f"{graph},{meter}", "-f", "null", "-"], capture_output=True, text=True)
    if done.returncode: stop(done.stderr.strip()[-400:])
    def values(name): return [float(number) for number in re.findall(rf"^lavfi\.{name}=(-?[\d.]+|-?inf|nan)$", done.stdout, re.M)]
    loud, peaks, samples = values(r"r128\.I"), values(r"r128\.true_peak"), values(r"astats\.Overall\.Peak_level")
    if not loud or not peaks: stop("ffmpeg gave no loudness")
    return loud[-1], 20 * math.log10(max(*peaks, 1e-9)), len({at // 10 for at, level in enumerate(samples) if level > 0})

def both(path):
    """ffmpeg makes a sound with one channel 3 dB quieter when it turns it into two, but a DAW plays it at its full level on both sides"""
    return "pan=stereo|c0=c0|c1=c0" if form(path)[1] == 1 else "aformat=channel_layouts=stereo"

def lane(number, path, begin, gain):
    cut = f"atrim=start={begin}" if begin >= 0 else f"adelay={-begin * 1000}:all=1"
    return f"[{number}:a:0]{cut},asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=dbl,{sides[path]},volume={gain:.2f}dB:precision=double"

sides = {path: both(path) for path in (backing, voice)}
own, sung = measure(lane(0, backing, start, 0), backing), measure(lane(0, voice, voice_start, 0), voice)
for path, found in ((backing, own), (voice, sung)):
    if found[0] <= SILENT: stop(f"{path}: silent, or shorter than half a second after bar 1")
print(f"backing alone: {own[0]:.1f} LUFS, highest peak {own[1]:+.2f} dB")
def add(line): more, shift = line; return measure(f"{lane(0, backing, start, 0)}[one];{lane(1, voice, voice_start - shift, own[0] + more - sung[0])}[two];[one][two]amix=inputs=2:normalize=0:duration=first", backing, voice)
with ThreadPoolExecutor(WORKERS) as pool: sums = list(pool.map(add, [(more, shift) for more in above for shift in SHIFTS]))
for at, more in enumerate(above):
    peaks, over = zip(*(found[1:] for found in sums[at * len(SHIFTS):][:len(SHIFTS)])); full = sum(peak > FULL for peak in peaks)
    print(f"voice {more:+g} dB against the backing: highest peak {statistics.median(peaks):+.2f} dB, worst {max(peaks):+.2f} dB, reaches 0 dB in {full} of {len(peaks)}, over 0 dB for {max(over)} seconds at most")
raise SystemExit(1 if any(found[1] > FULL for found in sums[:len(SHIFTS)]) else 0)
