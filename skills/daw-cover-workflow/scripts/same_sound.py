"""Are these files still the sounds that were proven or accepted earlier? Needs Python 3 and ffmpeg.

usage: same_sound.py --print FILE [FILE ...]      prints FILE=SUM for each, to be written into the list of checks
       same_sound.py FILE=SUM [FILE=SUM ...]      compares each file with its sum
For a part that sounds so much like the original that the search for original audio always answers FOUND: prove once that it holds
nothing of the original, write its sum down, and compare at every check. A new sound has to be proven again.
SUM is the MD5 of the sample rate, the number of channels and the samples as 24-bit numbers, so a FLAC and the WAV it was made from
have the same one, whatever their names. What a file with decimal numbers holds above 0 dB is cut off before the sum is made: such a
file and its copy with the peaks cut off count as the same. to_flac.py and mix_parts.py tell when a sound is that loud.
Exit status: 0 all the same (or printed), 1 a file holds another sound, 2 a file could not be read or has no sum.
"""
import argparse, re, shlex, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
from midi_notes import WORKERS, stop

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--print", action="store_true", dest="show"); parser.add_argument("sounds", nargs="+", metavar="FILE[=SUM]"); args = parser.parse_args()
if not shutil.which("ffmpeg"): stop("ffmpeg was not found: install it, or add its folder to PATH")
pairs = [(word, "") if args.show else (m[1], m[2].lower()) if (m := re.fullmatch(r"(.+)=([0-9a-fA-F]{32})", word)) else (word, None) for word in args.sounds]
bare = [path for path, wanted in pairs if wanted is None]
if bare: stop(f"no sum of 32 letters and digits behind: {', '.join(bare)} (--print makes the sums)")

def look(pair):
    """(exit status, line to print)"""
    path, wanted = pair
    done = subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-abort_on", "empty_output", "-i", f"file:{path}", "-map", "0:a", "-map_metadata", "-1", "-bitexact",
                           "-c:a", "pcm_s24be", "-f", "au", "md5:"], capture_output=True, text=True, stdin=subprocess.DEVNULL)          # the head of an AU file has the rate and the channels
    found = done.stdout.strip()
    if done.returncode or done.stderr.strip() or not found: return 2, f"{path}: cannot be read to its end: {' '.join(done.stderr.split())}"
    return (0, shlex.quote(f"{path}={found}")) if not wanted else (0, f"{path}: the same sound") if found == wanted else (1, f"{path}: ANOTHER SOUND, its sum is {found}")

with ThreadPoolExecutor(WORKERS) as pool: answers = list(pool.map(look, pairs))
for _, line in sorted(answers, key=lambda answer: answer[0]): print(line)          # the worst last: run_checks.py shows the last line
raise SystemExit(max(status for status, _ in answers))
