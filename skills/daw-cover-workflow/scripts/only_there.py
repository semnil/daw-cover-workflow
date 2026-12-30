"""Was a finished sound file changed in one place only? Needs Python 3 and ffmpeg.

usage: only_there.py old.wav new.wav --from SECOND --to SECOND [--trial trial.wav[@START]]
For a part that is added to a backing that was accepted by ear: when everything else is the same to the last bit, and the new
place is the trial that was accepted, nobody has to listen to the whole song again.
--trial   the accepted trial of that place, backing and new part together, before it was made louder for listening. START is
          the second in that file where --from begins, default 0
Told: whether every value outside is the same, where inside the change is heard first and last (above -80 dB), and the largest
step from the trial. A new part that is still heard at --to is reported as cut off.
A file that the DAW exported again does not pass when a synth plays in it: it starts its waves anew each time.
Exit status: 0 changed there and nowhere else (and it is the trial); 1 not so; 2 the input could not be used.
"""
import argparse, array, subprocess
from midi_notes import stop
from sound import form, source

ROUND = 2               # steps of 24 bits: what mixing and saving once more can change
HEARD = 839 * 256       # 32 bit value of -80 dB: quieter is the end of an echo
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("old"); parser.add_argument("new"); parser.add_argument("--from", dest="first", type=float, required=True)
parser.add_argument("--to", type=float, required=True); parser.add_argument("--trial"); args = parser.parse_args()
if not 0 <= args.first < args.to: stop("--from must be before --to, and not before the file begins")
(rate, channels, length, bits), other = form(args.old), form(args.new)
if (rate, channels, length) != other[:3]:
    print(f"not the same form: {rate} and {other[0]} Hz, {channels} and {other[1]} channels, {length / rate:.3f} and {other[2] / other[0]:.3f} s"); raise SystemExit(1)
begin, end = (round(second * rate) * channels for second in (args.first, args.to))
if end > length * channels: stop(f"{args.old} ends before {args.to:g} s")

def values(path):
    done = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s32le", "-"], capture_output=True)
    if done.returncode or not done.stdout: stop(f"cannot read {path}: {done.stderr.decode(errors='replace').strip()}")
    return array.array("i", done.stdout)
def steps(one, two): return max((abs(a - b) for a, b in zip(one, two)), default=0) / 256
def clock(value): return value / channels / rate

old, new = values(args.old), values(args.new); second, wrong, bad = rate * channels, [], False
if len(old) != len(new): stop("the two files do not hold the same number of values")
for i in range(0, len(old), second):
    for a, b in ((i, min(i + second, begin)), (max(i, end), min(i + second, len(old)))):
        if a < b and old[a:b] != new[a:b]: wrong.append((i // second, steps(old[a:b], new[a:b])))
if wrong:
    print(f"outside {args.first:g} - {args.to:g} s: NOT the same in {len(wrong)} seconds, first at {wrong[0][0]} s, last at {wrong[-1][0]} s, at most {max(size for _, size in wrong):.0f} steps of 24 bits"); bad = True
else: print(f"outside {args.first:g} - {args.to:g} s: every value is the same")
changed = [k for k, (a, b) in enumerate(zip(old[begin:end], new[begin:end])) if abs(a - b) > HEARD]
if changed:
    print(f"inside: changed from {args.first + clock(changed[0]):.2f} to {args.first + clock(changed[-1]):.2f} s")
    if clock(end - begin - changed[-1]) < .01: print(f"inside: the new part is still heard at {args.to:g} s and then CUT OFF"); bad = True
else: print("inside: NOTHING changed; the new part is not in the file"); bad = True
if args.trial:
    path, start = source(args.trial); its = form(path)
    if its[:2] != (rate, channels): stop(f"{path}: {its[0]} Hz and {its[1]} channels, the others have {rate} Hz and {channels}")
    if start < 0: stop("the trial cannot begin before its file does")
    skip = round(start * rate) * channels; trial = values(path)[skip:skip + end - begin]
    if len(trial) < end - begin: stop(f"{path} holds {clock(len(trial)):.2f} s from there on, but {args.to - args.first:g} s are compared")
    far = steps(new[begin:end], trial)
    print(f"inside: {'the trial' if far <= ROUND else 'NOT the trial'}, at most {far:.0f} steps of 24 bits apart"); bad = bad or far > ROUND
raise SystemExit(1 if bad else 0)
