"""Does a finished file hold sound of the original recording? Needs Python 3, ffmpeg and macOS, whose Accelerate framework does the Fourier transforms.

usage: check_original.py mix.wav ORIGINAL[@BAR1] [ORIGINAL[@BAR1] ...] [--start SECONDS]
ORIGINAL is the original recording and every stem that was split from it. Give all of them: a leak of one drum hides in the whole song.
BAR1 is where bar 1 begins in that file, in seconds, default 0; find_bar1.py tells it.
--start is the song position at which the mix begins: 0 for a full export, 90 for a piece from 1:30 on, -15 if 15 s come before bar 1.
Each original is laid on the mix at its known position and moved from there by up to 0.1 s both ways. The match is measured in 15 s
windows: 1 means the same sound, 0 means unrelated. Two bands are compared: 400-2000 Hz, and 6-8 kHz for hi-hats. Below 400 Hz any two
kicks of the same pitch played at the same places look alike, and a loud kick hides everything else.
A window in which both sound for less than a second in total is skipped: two short notes of the same pitch look alike.
A part exported alone can still look alike, when it plays the notes of the original with a similar sound. Then the pauses decide:
an original track runs through the whole song at one level, so a file that is silent while it plays does not hold it. Such a
line is "ok", with the seconds of silence. A match above .65 counts in spite of the pauses: only a piece of an original is so alike.
A part that was made on purpose to sound like the original can be FOUND although nothing of the original is in it: rebuild_blind.py
tells the two apart by the way the part is made.

"ok" is no proof. Not found are:
- quiet leaks. How quiet depends on the song: roughly, a whole song or a voice 20 dB below its usual level is still found in a full
  backing, a single cymbal or tom is not. Try it: mix a stem into your backing with mix_parts.py, more quietly each time.
- original audio more than 0.1 s from its place, in another key or at another speed (0.1 % is enough), with nothing above 400 Hz, or with
  opposite waves on the left and on the right.
So also look at the project: every track that holds original audio must be muted.
Exit status: 0 nothing was found, 1 original audio was found, 2 the file could not be compared.
"""
import argparse, array, ctypes, math, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from midi_notes import WORKERS, stop
from sound import source

WINDOW, REACH = 15, .1      # seconds
BANDS = {"low": ("highpass=f=400,highpass=f=400", 4000), "high": ("highpass=f=6000,highpass=f=6000,highpass=f=6000", 16000)}   # filter, samples a second
AUDIBLE, PLAYS, SILENT, PAUSE = .001, .01, .00001, .3   # peak in a block of 0.1 s: -60, -40, -100 dB; seconds of silence that are enough
LIMIT, SURE = .3, .65   # a backing without original audio stays far below the first, a single part below the second
SHORTEST = 5        # seconds: the match counts against a whole window, so the same sound reaches only .4 in 2 s

FLOATS, LONG = ctypes.POINTER(ctypes.c_float), ctypes.c_long
class Pair(ctypes.Structure): _fields_ = [("real", FLOATS), ("imaginary", FLOATS)]
try: vdsp = ctypes.CDLL("/System/Library/Frameworks/Accelerate.framework/Accelerate")
except OSError:     # not on macOS: the help opens all the same
    if {"-h", "--help"} & set(sys.argv): print(__doc__); sys.exit(0)
    stop("this script needs macOS")
def declare(name, *kinds, result=None):
    call = getattr(vdsp, "vDSP_" + name); call.argtypes, call.restype = kinds, result
    return call
new_setup = declare("DFT_zop_CreateSetup", ctypes.c_void_p, ctypes.c_ulong, ctypes.c_int, result=ctypes.c_void_p)
transform = declare("DFT_Execute", ctypes.c_void_p, *[FLOATS] * 4)
multiply = declare("zvcmul", *[ctypes.POINTER(Pair), LONG] * 3, LONG)     # conjugate of the first times the second
sizes = declare("zvabs", ctypes.POINTER(Pair), LONG, FLOATS, LONG, LONG)
square_sum = declare("svesq", FLOATS, LONG, FLOATS, LONG)
peak = declare("maxmgv", FLOATS, LONG, FLOATS, LONG)
SETUPS = {}
for _, rate in BANDS.values():      # the power of two above one window; the zeros behind it leave room for the moves
    size = 1 << (rate * WINDOW).bit_length(); SETUPS[rate] = size, new_setup(None, size, 1), new_setup(None, size, -1)

def load(path, band, start=0):
    """One band from `start` seconds on; silence stands before the file where start is negative."""
    sound_filter, rate = BANDS[band]
    done = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, start):.7f}", "-i", path, "-af", sound_filter, "-ac", "1",
                           "-ar", str(rate), "-f", "f32le", "-"], capture_output=True)
    if done.returncode: stop(f"cannot read {path}: {done.stderr.decode(errors='replace').strip()}")
    return array.array("f", bytes(4 * round(max(0, -start) * rate)) + done.stdout)

def levels(sound, rate):
    """The peak of every block of 0.1 s."""
    block, value, out = rate // 10, ctypes.c_float(), []
    if len(sound) < block: return out
    memory = (ctypes.c_float * len(sound)).from_buffer(sound)
    for i in range(0, len(sound) - block + 1, block):
        peak(ctypes.cast(ctypes.byref(memory, 4 * i), FLOATS), 1, value, block); out.append(value.value)
    return out

def spectrum(sound, first, rate):
    """The spectrum of one window, positive frequencies only, and the root of its energy."""
    size, forward, _ = SETUPS[rate]; kind = ctypes.c_float * size; real, nothing, a, b = kind(), kind(), kind(), kind()
    piece = sound[first:first + rate * WINDOW]; ctypes.memmove(real, piece.tobytes(), 4 * len(piece)); transform(forward, real, nothing, a, b)
    energy, half = 0, size // 2
    for part in (a, b):
        value = ctypes.c_float(); square_sum(part, 1, value, half); energy += value.value
        ctypes.memset(ctypes.byref(part, 4 * half), 0, 4 * half)
    if not math.isfinite(energy): stop(f"the sound holds values that are not numbers between {first / rate:.0f} and {first / rate + WINDOW:.0f} s")
    return a, b, energy ** .5

def best_shift(mix, original, rate):
    """The best match of two spectra over all moves, and that move in seconds; later than its place is positive.
    With the negative frequencies left out the size of the result does not swing with the wave, so no move falls between two samples."""
    size, _, backward = SETUPS[rate]; kind = ctypes.c_float * size; real, imaginary, out = kind(), kind(), kind()
    if mix[2] * original[2] == 0: return 0, 0
    product = Pair(ctypes.cast(real, FLOATS), ctypes.cast(imaginary, FLOATS))
    first, second = (Pair(ctypes.cast(s[0], FLOATS), ctypes.cast(s[1], FLOATS)) for s in (original, mix))
    multiply(first, 1, second, 1, product, 1, size // 2); transform(backward, real, imaginary, real, imaginary); sizes(product, 1, out, 1, size)
    reach = round(REACH * rate) + 1
    value, move = max((out[k % size], k) for k in range(-reach, reach + 1))
    return value / (mix[2] * original[2]), move / rate

def silent_while(ours, theirs):
    """Seconds in which the original plays and the mix is silent, also in the blocks before and after."""
    return sum(level > PLAYS and max(ours[max(0, k - 1):k + 2]) < SILENT for k, level in enumerate(theirs[:len(ours)])) / 10

def windows(sound, band):
    rate = BANDS[band][1]; firsts = range(0, max(1, len(sound) - rate), rate * WINDOW)
    return levels(sound, rate), [spectrum(sound, first, rate) for first in firsts]

def best_match(original, mix):
    """original and mix: {band: (levels, spectra)}. Returns score, second, band, move, seconds of silence."""
    best = [(0, 0, "low", 0)]
    for band, (ours, spectra) in mix.items():
        theirs, others = original[band]; blocks = WINDOW * 10
        for k, (a, b) in enumerate(zip(spectra, others)):
            both = sum(x > AUDIBLE < y for x, y in zip(ours[k * blocks:(k + 1) * blocks], theirs[k * blocks:(k + 1) * blocks]))
            if both >= 10: score, move = best_shift(a, b, BANDS[band][1]); best.append((score, k * WINDOW, band, move))
    found = max(best)
    alike = max(score for score, _, band, _ in best if band == "low") > LIMIT      # pauses explain only a match of the low band
    return *found, silent_while(mix["low"][0], original["low"][0]) if alike else 0

def read(path, start=0):
    return {band: windows(load(path, band, start), band) for band in BANDS}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("mix"); parser.add_argument("originals", nargs="+", metavar="ORIGINAL[@BAR1]")
    parser.add_argument("--start", type=float, default=0)
    args = parser.parse_args(); originals = [source(text) for text in args.originals]
    for path, _ in originals: os.path.isfile(path) or stop(f"no such file: {path}")
    mix, found = read(args.mix), False
    if len(mix["low"][0]) < SHORTEST * 10: stop(f"{args.mix}: shorter than {SHORTEST} s")
    def compare(one):
        path, bar1 = one; original = read(path, args.start + bar1)
        if len(original["low"][0]) < 10: stop(f"{path} --start {args.start:g}: the song has ended there")
        return best_match(original, mix)
    with ThreadPoolExecutor(min(4, WORKERS)) as pool: results = list(pool.map(compare, originals))
    for (path, _), (score, second, band, move, silent) in zip(originals, results):
        inside = score > LIMIT and silent < PAUSE or score > SURE; found |= inside
        print(f"{'FOUND' if inside else 'ok':5s} {score:.2f} at {second + args.start:5.0f} s  {band:4s}  {os.path.basename(path)}"
              + (f"  {abs(move):.4f} s {'later' if move > 0 else 'earlier'} than its place" if inside and abs(move) > .0004 else "")
              + (f"  only alike: silent for {silent:.1f} s while this plays" if silent >= PAUSE and not inside else ""))
    sys.exit(1 if found else 0)
