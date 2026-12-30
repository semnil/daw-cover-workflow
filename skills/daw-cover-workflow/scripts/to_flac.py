"""Keep sounds as FLAC, which is smaller and loses nothing, and prove that it lost nothing. Needs Python 3 and ffmpeg.

usage: to_flac.py sound.wav [sound.wav ...]
Writes sound.flac beside each sound, reads both back and compares every sample. The scripts here read FLAC like WAV.
DELETES NO SOUND: when the answer is 0, the WAV may go. SKILL.md says when to ask the user first.
16-bit sounds stay 16 bits; all others become 24 bits, and what is smaller than the last of 24 bits is dropped (-138 dB).
Exit status: 0 every FLAC holds the same sound, 1 one does not and was not kept: the sound is louder than a file with whole
numbers can hold (only a float file can be), so its peaks would be cut off; 2 the input could not be used, or the .flac is there already.
"""
import argparse, pathlib, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from midi_notes import WORKERS, stop

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("sounds", nargs="+", type=pathlib.Path); args = parser.parse_args()
def tool(*words): return subprocess.run(words, capture_output=True, text=True, stdin=subprocess.DEVNULL)
def digest(path): return tool("ffmpeg", "-v", "error", "-xerror", "-i", str(path), "-map", "0:a", "-c:a", "pcm_s24le", "-f", "md5", "-").stdout.strip()

goals = [sound.with_suffix(".flac") for sound in args.sounds]
for sound, goal in zip(args.sounds, goals):
    if not sound.is_file(): stop(f"{sound}: no such file")
    if goal.exists(): stop(f"{goal} is there already; nothing was written")
if len(set(goals)) < len(goals): stop("two sounds would get the same name; nothing was written")

def convert(sound, goal):
    """(exit status, line to print)"""
    depth = tool("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_fmt", "-of", "csv=p=0", str(sound)).stdout.strip()
    peak = re.search(r"Peak level dB: (\S+)", tool("ffmpeg", "-v", "info", "-i", str(sound), "-af", "astats=measure_perchannel=none:measure_overall=Peak_level", "-f", "null", "-").stderr)
    if not depth or not peak: return 2, f"{sound}: not a sound that ffmpeg can read"
    if depth.startswith(("flt", "dbl")) and float(peak[1]) > 0: return 1, f"{sound}: {float(peak[1]):+.1f} dB at its peak, above what FLAC can hold; not converted. Lower it first, or keep the WAV"
    form = ["-sample_fmt", "s16"] if depth.startswith(("s16", "u8")) else ["-sample_fmt", "s32", "-bits_per_raw_sample", "24"]
    half = goal.with_name(goal.name + ".part")          # gets its real name only after it was compared
    done = tool("ffmpeg", "-v", "error", "-y", "-i", str(sound), "-map", "0:a", "-c:a", "flac", *form, "-f", "flac", str(half)); before = digest(sound)
    if done.returncode or not before: half.unlink(missing_ok=True); return 2, f"{sound}: {done.stderr.strip() or 'cannot be read to its end'}"
    if before != digest(half): half.unlink(); return 1, f"{sound}: the FLAC does not hold the same sound; not kept"
    half.rename(goal)
    return 0, f"{goal}: the same sound, {sound.stat().st_size / 2 ** 20:.0f} MB -> {goal.stat().st_size / 2 ** 20:.0f} MB"

with ThreadPoolExecutor(WORKERS) as pool: answers = list(pool.map(convert, args.sounds, goals))
for _, line in answers: print(line)
worst = max(status for status, _ in answers); print(f"{len(answers)} sounds, {sum(not status for status, _ in answers)} kept as FLAC")
raise SystemExit(worst)
