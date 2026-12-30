"""Is the first moment of a drum the same kind of sound as in the original: one pitch that falls, a steady pitch, or noise? Needs Python 3 and ffmpeg.

usage: attack_shape.py ORIGINAL.wav@SECONDS MINE.wav@SECONDS [--low HZ] [--all]
Both files hold ONE hit; @SECONDS is its first moment (0 if left out). ORIGINAL is the mean of all hits of that drum, laid on top of each other by
their waves, so that the other instruments are gone. It is made of the original: for measuring only, delete it afterwards.
--low    what lies below this pitch is filtered out (default 100). Bass notes and chords that always come with the drum stay in the mean: for hats
         and shakers 1500. For kicks 40
--all    also print the other pitches that are nearly as strong

Printed for 14 moments from 1 to 30 ms after the hit: the strongest pitch and its level, "noise" where another pitch far from it is less than
3 dB weaker, or "silent" (50 dB below the loudest moment). "<1017 Hz": the pitch is lower than what can be measured in so short a time. The later
the moment, the longer the stretch that is measured (1.5 to 20 ms). MINE is moved by up to 1 ms to where it fits best; a sample with more silence
before the hit needs @SECONDS (a note says so).
* marks a moment that differs: one pitch in one of them and noise in the other, pitches more than 5 semitones apart, or silent in one of them.

Finding: more than a third of the moments differ. Moments at which both pitches are too low to be measured are not counted; with fewer than 4 left
nothing is judged.
A sound is called noise when it has one pitch at fewer than half of the moments, or when its pitch jumps up again by more than 2 semitones. When
both are noise nothing is found, since the marks are then chance. That does not say that they sound alike: compare the levels by hit_decay.py.
Claps and dark noises can still be taken for one pitch: do not trust a finding between two of them.
Below that, and never a finding, because it has no limit that was tested by ear: when the hit is 6 and 20 dB below its loudest moment and stays there for 9 ms
(does it die away slowly or stop at once?), and how much weaker the difference of left and right is than their sum (-20 dB and less: in the middle).
Exit status: 0 the same kind of sound, 1 another kind, 2 the input could not be used or not be judged."""
import argparse, functools, math, operator, statistics
from midi_notes import stop
from sound import decibel, load

RATE, MOMENTS = 48000, (.001, .0015, .002, .003, .004, .005, .006, .008, .01, .0125, .015, .018, .0225, .03)
PITCHES = [60 * 2 ** (k / 12) for k in range(97)]              # semitones, 60 Hz to 15.4 kHz
CLEAR, APART, SILENT, SHIFT, STEP = 3, 5, 50, .001, .00025     # dB, semitones, dB, seconds
BEFORE, AFTER = .02, .25                                       # seconds that are read before and after the hit

@functools.lru_cache(None)
def table(size, hz):
    fade = [.5 - .5 * math.cos(2 * math.pi * (i + .5) / size) for i in range(size)]
    return [w * math.cos(2 * math.pi * hz * i / RATE) for i, w in enumerate(fade)], [w * math.sin(2 * math.pi * hz * i / RATE) for i, w in enumerate(fade)]

def read(text):
    path, _, at = text.rpartition("@") if "@" in text else (text, "", "0")
    try: at = float(at)
    except ValueError: stop(f"not a number of seconds after @: {text}")
    sides = load(path, at - BEFORE, rate=RATE); size = round((BEFORE + AFTER) * RATE); sides = [list(side[:size]) + [0.] * (size - len(side)) for side in sides]
    if max(map(abs, sides[0] + sides[1])) < 1e-5: stop(f"{path} is silent there")
    return sides

def moment(sound, after, low):
    """[(level in dB, pitch, is it the lowest that can be measured), ...] at one moment, the strongest pitch first, then those that are nearly as
    strong and far enough from it"""
    length = min(.02, max(.0015, .7 * after)); size = round(length * RATE); first = round((BEFORE + after) * RATE - size / 2); part = sound[first:first + size]
    pitches = [hz for hz in PITCHES if hz >= max(low, 1.5 / length)]
    levels = [sum(sum(map(operator.mul, part, one)) ** 2 for one in table(size, hz)) * 16 / size ** 2 for hz in pitches]
    peaks = sorted(((level, hz) for k, (level, hz) in enumerate(zip(levels, pitches)) if level >= max(levels[max(0, k - 1):k + 2])), reverse=True)
    return [(decibel(level), hz, hz == pitches[0]) for level, hz in peaks if hz == peaks[0][1] or abs(hz - peaks[0][1]) > 1 / length and decibel(peaks[0][0]) - decibel(level) < CLEAR]

def path_of(sound, shift, low):
    path = [moment(sound, after + shift, low) for after in MOMENTS]; top = max(heard[0][0] for heard in path)
    return [heard if heard[0][0] > top - SILENT else [] for heard in path]

def differs(one, other):
    if not one or not other: return bool(one) != bool(other)
    if len(one) > 1 or len(other) > 1: return (len(one) > 1) != (len(other) > 1)
    return abs(12 * math.log2(one[0][1] / other[0][1])) > APART

def told(heard): return "silent" if not heard else "noise" if len(heard) > 1 else f"{'<' if heard[0][2] else ''}{heard[0][1]:.0f} Hz"

def kind(path):
    single = [heard[0] for heard in path if len(heard) == 1]; clear = [hz for _, hz, lowest in single if not lowest]
    if len(single) * 2 < len(path): return f"noise, one pitch at only {len(single)} of {len(path)} moments"
    if any(b > a * 2 ** (2 / 12) for a, b in zip(clear, clear[1:])): return f"noise, the pitch jumps up and down between {min(clear):.0f} and {max(clear):.0f} Hz"
    if len(clear) < 3: return f"one pitch at {len(single)} of {len(path)} moments, too low to be measured so soon after the hit"
    falls = clear[-1] * 2 <= clear[0]; steady = max(clear) <= min(clear) * 2 ** (3 / 12)
    return f"one pitch at {len(single)} of {len(path)} moments, " + (f"it falls from {clear[0]:.0f} to {clear[-1]:.0f} Hz" if falls else f"steady at {statistics.median(clear):.0f} Hz" if steady else f"it moves between {min(clear):.0f} and {max(clear):.0f} Hz")

def above(sound, low):
    """the sound without what lies below low Hz (two filters of second order)"""
    for quality in (.5412, 1.3066):
        w = 2 * math.pi * low / RATE; a = math.sin(w) / 2 / quality; c = math.cos(w); b0, a0, a1, a2 = (1 + c) / 2, 1 + a, -2 * c, 1 - a; x1 = x2 = y1 = y2 = 0.; out = []
        for x in sound:
            y = (b0 * (x - 2 * x1 + x2) - a1 * y1 - a2 * y2) / a0; x2, x1, y2, y1 = x1, x, y1, y; out.append(y)
        sound = out
    return sound

def ending(sides, low):
    middle, side = (above([(a + s * b) / 2 for a, b in zip(*sides)], low) for s in (1, -1)); block = RATE // 1000; first = round(BEFORE * RATE)
    power = [sum(x * x for x in middle[i:i + block]) + sum(x * x for x in side[i:i + block]) for i in range(first, len(middle) - block + 1, block)]; top = max(power[:30]); peak = power.index(top)
    gone = [next((k for k in range(peak, len(power) - 8) if max(power[k:k + 9]) < top * 10 ** (-down / 10)), None) for down in (6, 20)]
    stretch = slice(first, first + round(.03 * RATE)); m, s = (sum(x * x for x in one[stretch]) for one in (middle, side))
    return [f"after {k} ms" if k is not None else "not within 0.25 s" for k in gone] + [f"{max(-60, decibel(s) - decibel(m)):+.0f} dB"]

def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("original"); parser.add_argument("mine"); parser.add_argument("--low", type=float, default=100); parser.add_argument("--all", action="store_true"); args = parser.parse_args()
    if not 20 <= args.low <= 5000: stop("--low must lie between 20 and 5000 Hz")
    sounds = [read(text) for text in (args.original, args.mine)]; middle = []
    for name, (left, right) in zip(("original", "mine"), sounds):
        both, apart = ([(a + s * b) / 2 for a, b in zip(left, right)] for s in (1, -1)); opposed = sum(x * x for x in apart) > sum(x * x for x in both)
        if opposed: print(f"note: left and right of {name} mostly cancel each other, so only the left side is measured")
        middle.append(above(left if opposed else both, args.low))
    theirs = path_of(middle[0], 0, args.low)
    tries = [(k * STEP, path_of(middle[1], k * STEP, args.low)) for k in range(-round(SHIFT / STEP), round(SHIFT / STEP) + 1)]
    count = lambda path: sum(map(differs, theirs, path)); far = lambda path: sum(abs(math.log2(a[0][1] / b[0][1])) for a, b in zip(theirs, path) if a and b); shift, ours = min(tries, key=lambda x: (count(x[1]), far(x[1]), abs(x[0])))
    print(f"{'ms':>5s}  {'original':>18s}  {'mine':>18s}")
    for t, a, b in zip(MOMENTS, theirs, ours):
        more = "".join(f"   {name}: " + ", ".join(f"{hz:.0f}" for _, hz, _ in heard) + " Hz" for name, heard in (("original", a), ("mine", b)) if len(heard) > 1) if args.all else ""
        print(f"{t * 1000:5.1f}  " + "  ".join(f"{told(heard):>9s} " + (f"{heard[0][0]:+5.0f} dB" if heard else " " * 8) for heard in (a, b)) + (" *" if differs(a, b) else "") + more)
    start = round((BEFORE - SHIFT) * RATE); early = middle[1][start:start + round(.031 * RATE)]; top = max(map(abs, early)); late = next((k for k, x in enumerate(early) if abs(x) >= top / 20), 0) / RATE * 1000 - 1
    if late > 1.25: print(f"note: mine is almost silent until {late:.1f} ms after @. If the hit begins there, add this to @SECONDS and measure again")
    elif shift: print(f"mine was moved by {abs(shift) * 1000:.2f} ms: it begins {'later' if shift > 0 else 'earlier'} than @ says, or than the original")
    for name, path in (("original", theirs), ("mine", ours)): print(f"{name + ':':9s} {kind(path)}")
    for name, sides in zip(("original", "mine"), sounds):
        six, twenty, wide = ending(sides, args.low); print(f"{name + ':':9s} 6 dB weaker {six}, 20 dB weaker {twenty}; left minus right against the sum {wide}")
    noise = all(kind(path).startswith("noise") for path in (theirs, ours)); low = lambda heard: len(heard) == 1 and heard[0][2]
    counted = sum(not (low(a) and low(b)) for a, b in zip(theirs, ours)); wrong = not noise and count(ours) * 3 > counted
    if not noise and counted < 4: stop(f"not judged: at {len(MOMENTS) - counted} of {len(MOMENTS)} moments both pitches are too low to be measured" + (". For a kick, --low 40 can help" if args.low > 40 else ""))
    print("both are noise: the same kind of sound, whatever the marks say. Compare the levels too" if noise else f"{count(ours)} of {counted} moments differ: " + ("another kind of sound" if wrong else "the same kind of sound"))
    return 1 if wrong else 0

if __name__ == "__main__": raise SystemExit(main())
