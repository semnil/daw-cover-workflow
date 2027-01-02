"""Read sound files and measure tones. Used by the measuring scripts here; not a command of its own.
Every window length and threshold that they share is fixed here, so the same files always give the same answer."""
import array, ctypes, functools, json, math, multiprocessing, operator, statistics, subprocess
from midi_notes import WORKERS, stop

RATE, SILENT = 16000, -120.0
exact = getattr(math, "sumprod", None) or (lambda a, b: sum(map(operator.mul, a, b)))   # sumprod: Python 3.12 or later
try: fast = ctypes.CDLL("/System/Library/Frameworks/Accelerate.framework/Accelerate").cblas_dsdot       # 32-bit sound, 64-bit sum
except (OSError, AttributeError): fast = None
else: fast.restype, fast.argtypes = ctypes.c_double, [ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_int]
def dot(a, b):
    """Sum of the products. Two arrays of 32-bit numbers of the same length are added up by the Mac's own library, 6 to 80 times faster, the longer the more;
    lists and all the rest as before"""
    if fast and type(a) is type(b) is array.array and a.typecode == b.typecode == "f" and len(a) == len(b): return fast(len(a), a.buffer_info()[0], 1, b.buffer_info()[0], 1)
    return exact(a, b)

def load(path, start=0.0, sound_filter="anull", rate=None):
    """[left, right] from `start` seconds on; a mono file gives the same sound twice. A negative start adds silence.
    `rate` samples a second, RATE if it is left out: nothing above 8000 Hz can be measured then.
    Without -ss at the very start: ffmpeg would leave out the first 8 ms of an AAC file, even with -ss 0."""
    rate = rate or RATE
    done = subprocess.run(["ffmpeg", "-v", "error", *(["-ss", f"{start:.6f}"] if start > 0 else []), "-i", path, "-af", sound_filter, "-ar", str(rate),
                           "-c:a", "pcm_f32le", "-f", "wav", "-"], capture_output=True)
    first = done.stdout.find(b"data", 0, 4096) + 8          # a WAV header tells the channels; ffmpeg's -ac 2 would lower a mono file by 3 dB
    if done.returncode or first < 8 or first == len(done.stdout): stop(f"cannot read {path}, or it ends before {start:g} s: {done.stderr.decode().strip()}")
    channels, data = int.from_bytes(done.stdout[22:24], "little"), array.array("f", done.stdout[first:len(done.stdout) - (len(done.stdout) - first) % 4])
    silence = array.array("f", bytes(4 * round(max(0, -start) * rate)))
    return [silence + data[side::channels] for side in (0, min(1, channels - 1))]

def form(path):
    """(sample rate, channels, length in samples, bits) of a sound file; a float file counts as 24 bits"""
    done = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate,channels,duration_ts,bits_per_raw_sample,bits_per_sample,sample_fmt", "-of", "json", path], capture_output=True, text=True)
    streams = json.loads(done.stdout or "{}").get("streams") or stop(f"cannot read {path}: {done.stderr.strip()}"); one = streams[0]
    bits = int(one.get("bits_per_raw_sample") or 0) or int(one.get("bits_per_sample") or 0) or 24
    return int(one["sample_rate"]), one["channels"], int(one.get("duration_ts") or 0), min(bits, 24)       # a float file is as good as 24 bits

def one_channel(path):
    """The ffmpeg filter that adds up left and right, each at half its strength; a mono file stays as it is. "aformat=channel_layouts=mono" does not
    do it: where ffmpeg works with decimal numbers, because of the file or of the next filter, a stereo file comes out 3 dB louder."""
    return "pan=mono|c0=0.5*c0+0.5*c1" if form(path)[1] > 1 else "anull"

def source(text, start=0.0):
    """'part.wav@-15' -> ('part.wav', -15.0); without a number after the @, (text, start)"""
    path, at, number = text.rpartition("@")
    try: return (path, float(number)) if at else (text, start)
    except ValueError: return text, start

def must_reach(sound, seconds, path, rate=None):
    """Stop if the sound ends before a moment that is going to be measured: silence after the end would look like an answer."""
    rate = rate or RATE
    if len(sound[0]) <= seconds * rate: stop(f"{path}: ends {len(sound[0]) / rate:.1f} s after bar 1, but {seconds:.1f} s is needed")

BELOW = 30              # dB below the average of the whole sound: what is weaker than that does not count as sound after the end
def must_end_together(files, sounds, until=math.inf, other=""):
    """Stop if one sound goes on after another has ended, up to a moment: what only one of them holds cannot be compared. Silence after the end is no difference."""
    ends = [len(sound[0]) for sound in sounds]; end, block = min(ends), RATE // 10                 # a rest shorter than a tenth of a block is the rounding of an export
    for (path, _), sound in zip(files, sounds):
        last = round(min(len(sound[0]), until * RATE)); whole = [side[:last] for side in sound]; least = sum(dot(side, side) for side in whole) / last * 10 ** (-BELOW / 10)
        for first in range(end, last - block // 10, block):
            rest = [side[first:min(first + block, last)] for side in sound]
            if sum(dot(side, side) for side in rest) > least * block: stop(f"{files[ends.index(end)][0]} ends {end / RATE:.1f} s after bar 1, but {path} goes on with sound: what only one of them holds cannot be compared. Export both to the same end{other}")

def decibel(power): return 10 * math.log10(power) if power > 1e-12 else SILENT
def covers(low, high, hz, near):
    """Does an overtone of a note come within `near` Hz of hz? The note lies between the pitches low and high (it may slide). Overtones count as far up
    as hz: a bright, low note still sounds at its 10th or 12th, which looks like a high, quiet note"""
    return math.floor((hz + near) / hertz(low)) >= max(1, math.ceil((hz - near) / hertz(high)))

def hertz(pitch): return 440 * 2 ** ((pitch - 69) / 12)
def ear(hz):
    """How much weaker the ear hears a height than 1000 Hz, in dB (A-weighting)"""
    f = hz * hz; return 2 + 20 * math.log10(12194 ** 2 * f * f / ((f + 20.6 ** 2) * math.sqrt((f + 107.7 ** 2) * (f + 737.9 ** 2)) * (f + 12194 ** 2)))

@functools.lru_cache(4096)
def wave(size, hz):
    turn, hann = 2 * math.pi * hz / RATE, [1 - math.cos(2 * math.pi * (i + .5) / size) for i in range(size)]
    return (array.array("f", (h * math.cos(turn * i) for i, h in enumerate(hann))),
            array.array("f", (h * math.sin(turn * i) for i, h in enumerate(hann))))

def tone(channel, at, length, hz):
    """Level in dB of one frequency in the `length` seconds after `at`; a full-scale sine is about 0."""
    first, size = round(at * RATE), round(length * RATE)
    if first < 0 or first >= len(channel) or hz > RATE * .48: return SILENT
    part, (even, odd) = channel[first:first + size], wave(size, hz)
    if len(part) < size: part = part + array.array("f", bytes(4 * (size - len(part))))   # the file ends here: silence follows
    return decibel((dot(part, even) ** 2 + dot(part, odd) ** 2) * 4 / size ** 2)

@functools.lru_cache(None)
def table(size): turn = 2 * math.pi / size; return [1 - math.cos(turn * (i + .5)) for i in range(size)], [math.cos(turn * i) for i in range(size)], [math.sin(turn * i) for i in range(size)]
@functools.lru_cache(None)
def waves(size, k):
    hann, even, odd = table(size); at = [k * i % size for i in range(size)]; return array.array("f", map(float.__mul__, hann, map(even.__getitem__, at))), array.array("f", map(float.__mul__, hann, map(odd.__getitem__, at)))
def spectrum(sound, first, size, places):
    """Both sides at these frequencies, as plain numbers, so that sounds can be added and taken away"""
    cuts = [side[first:first + size] for side in sound]; cuts = [cut if len(cut) == size else cut + array.array("f", bytes(4 * (size - len(cut)))) for cut in cuts]
    return [dot(cut, wave) * 2 / size for cut in cuts for k in places for wave in waves(size, k)]

SIZES, CYCLES, TONE = (1280, 2560, 5120, 10240, 20480), 34, .03     # samples measured at once; so many cycles of a note tell it from the next semitone; half of the width of a tone as a ratio
def window(hz, most=math.inf):
    """How many samples to measure at once for a note: enough to tell it from the next semitone, but no more than `most`, where that is possible"""
    return max((size for size in SIZES if size <= min(next((size for size in SIZES if size >= CYCLES / hz * RATE), SIZES[-1]), most)), default=SIZES[0])
def around(hz, size):
    """The places of a tone in spectrum(), a little more than it is wide"""
    return sorted({*range(math.ceil(hz * (1 - TONE) * size / RATE), math.floor(hz * (1 + TONE) * size / RATE) + 1), round(hz * size / RATE)})

def power(channel, at, length, rate=None):
    rate = rate or RATE
    first, size = max(0, round(at * rate)), max(1, round(length * rate))
    part = channel[first:first + size]; return dot(part, part) / size

def spread_out(work, items):
    """[work(item) for item in items] on several processor cores, in the same order. The sound is shared, not copied."""
    items = list(items)
    if WORKERS == 1 or len(items) < 2: return list(map(work, items))
    global job; job = work
    with multiprocessing.get_context("fork").Pool(WORKERS) as pool: found = pool.map(run, items, max(1, len(items) // (WORKERS * 4)))
    for one in found:
        if isinstance(one, SystemExit): raise one
    return found

def run(item):
    try: return job(item)
    except SystemExit as error: return error        # stop() in a helper process: the main one would wait for the answer forever

def bars_of(text):
    """'9-88,105' -> [9, ..., 88, 105]"""
    try: spans = [[int(end) for end in span.split("-")] for span in text.split(",")]
    except ValueError: stop(f"not a list of bars: {text}")
    if any(len(span) > 2 or span[0] > span[-1] for span in spans): stop(f"not a list of bars: {text}")
    return [bar for span in spans for bar in range(span[0], span[-1] + 1)]

def place(sixteenth):
    """Name of a sixteenth counted from bar 1: 'bar 9 2-4' is the 4th sixteenth of beat 2."""
    return f"bar {int(sixteenth) // 16 + 1} {int(sixteenth) % 16 // 4 + 1}-{int(sixteenth) % 4 + 1}"

SAME = 6       # dB: closer than this, the repeats with and without the note sound the same
APART = 12     # dB: one repeat this far from the middle of the others stands out
RISE = 8       # dB above the moment before: something started
NEAR = 10      # dB below the middle of all notes: quieter sounds are not listed as missing
FAINT = 20     # dB below the middle of all notes: still heard, if nothing else covers it

def odd_ones(has, measures):
    """One place of a pattern in all its repeats. has: is there a note, for each repeat. measures: lists of dB, one value
    for each repeat; the list that tells the repeats with the note from those without it best decides.
    Returns [(number of the repeat, "extra once" / "missing once" / "cannot tell"), ...] for the repeats that do not fit."""
    count = sum(has); best = (-999,)
    for values in measures:
        loud, quiet = (statistics.median(value for value, own in zip(values, has) if own == wish) for wish in (True, False))
        best = max(best, (loud - quiet, (loud + quiet) / 2, values))
    gap, middle, values = best; few = 2 * count <= len(has); rare = min(count, len(has) - count) <= max(1, len(has) // 8)
    return [(k, ("extra once" if own else "missing once") if (rare if gap < SAME else abs(value - middle) > 2) else "cannot tell")
            for k, (value, own) in enumerate(zip(values, has)) if (own == few if gap < SAME else own != (value > middle))]

def patterns(text):
    """'9-40/4' -> the sixteenths of each repeat of the four-bar pattern"""
    bars, _, size = text.partition("/"); bars, size = bars_of(bars), int(size) if size.isdigit() else 0
    if not size or len(bars) % size or len(bars) < 3 * size: stop(f"--repeat {text}: give at least three whole patterns, for example 9-40/4; with two nobody can say which one is wrong")
    return [[(bar - 1) * 16 + i for bar in bars[k:k + size] for i in range(16)] for k in range(0, len(bars), size)]

HARMLESS = "cannot tell", "lost by split", "overtone?"
def report(trouble, checked, total, everything=False):
    """Print [(sixteenth, name, kind, reason), ...] and give the exit status. The kinds in HARMLESS are only counted."""
    for i, name, kind, why in sorted(trouble):
        if everything or kind not in HARMLESS: print(f"{place(i):14s} {name:5s} {kind:14s} {why}")
    kinds = [kind for _, _, kind, _ in trouble]; real = sum(kind not in HARMLESS for kind in kinds)
    print(f"{checked} of {total} notes checked, {real} in trouble" + "".join(f"; {kinds.count(kind)} {kind}" for kind in sorted(set(kinds))))
    return 1 if real else 0
