"""How loud is each part inside a finished mix? Needs Python 3 and ffmpeg.

usage: find_gains.py mix.wav[@BAR1] first.wav[@BAR1] second.wav[@BAR1] ... [--seconds 60]
Use it for a mix that was accepted by ear when nobody wrote down the levels it was made with: the numbers can then be set
on the faders. mix.wav must have been made from these very files; BAR1 is where bar 1 begins in each file, in seconds.
Two pieces of --seconds are measured, near the start and the end of what all files share. For each part: gain on the left
and on the right in dB, both together, and the distance to the first part, which is the number to compare with the faders.
A shift of a few milliseconds makes such numbers worthless, so every file is first aligned with the mix (up to 0.1 s).
"left over" measures the portion of the mix the inputs do not explain. If it exceeds -10 dB, discard the printed
gain estimates. Check the files, their timing and any processing such as limiting applied to the mix.
Exit status: 0 measured, 2 the input could not be used, or too much is left over.
"""
import argparse, math
from midi_notes import stop
from sound import RATE, decibel, dot, load, source, spread_out

REACH, PIECE = .1, 4        # seconds: farthest shift, length of the piece that is used to align
LEFT = -10                  # dB: more left over than this, and the numbers mean nothing
ABSENT = -40                # dB against the first part: not in this mix
LOW = "lowpass=2000"        # Hz: high tones are the first to suffer from what is left of a shift

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("mix"); parser.add_argument("parts", nargs="+"); parser.add_argument("--seconds", type=float, default=60)
args = parser.parse_args(); names = [args.mix, *args.parts]
files = [source(text) for text in names]; begin = max(0, *(-bar1 for _, bar1 in files)) + REACH      # song time where all files have begun
sounds = [load(path, bar1 + begin - REACH, LOW) for path, bar1 in files]
share = min(len(sound[0]) for sound in sounds) - round(2 * REACH * RATE); size = min(round(args.seconds * RATE), share)
if size < PIECE * RATE: stop("these files share less than 4 seconds")
reach = round(REACH * RATE)

def shift(k):
    """Samples by which part k lies later than in the mix, and how alike the two are there (1: the same)."""
    best = 0, 0
    for side in (0, 1):
        mix, part = sounds[0][side], sounds[k][side]; long = PIECE * RATE
        at = max(range(0, share - long + 1, long // 2), key=lambda i: dot(part[i:i + long], part[i:i + long]) / (dot(mix[i:i + long], mix[i:i + long]) + 1e-9)) + reach
        piece = mix[at:at + long]
        def alike(lag, step):
            one, other = piece[::step], part[at + lag:at + lag + long:step]; return dot(one, other) / math.sqrt(dot(one, one) * dot(other, other) + 1e-12)
        rough = max(range(-reach, reach + 1, 2), key=lambda lag: alike(lag, 4))         # every 4th sample is enough below 2 kHz
        lag = max(range(max(-reach, rough - 2), min(reach, rough + 2) + 1), key=lambda lag: alike(lag, 1))
        if alike(lag, 1) > best[1]: best = lag, alike(lag, 1)
    return best

def solve(rows, wanted):
    """Gains that explain the mix best (Gauss)."""
    rows = [row[:] + [value] for row, value in zip(rows, wanted)]; count = len(rows)
    for i in range(count):
        top = max(range(i, count), key=lambda k: abs(rows[k][i])); rows[i], rows[top] = rows[top], rows[i]
        for k in range(count):
            if k != i: factor = rows[k][i] / rows[i][i]; rows[k] = [a - factor * b for a, b in zip(rows[k], rows[i])]
    return [row[-1] / row[i] for i, row in enumerate(rows)]

shifts = spread_out(shift, range(1, len(files))); sure = max(shifts, key=lambda one: one[1])
shifts = [one if one[1] > .3 else (sure[0], one[1]) for one in shifts]      # too quiet to align by itself: take the shift of the clearest part
worst = -999
for first in sorted({0, share - size}):
    lines, seconds = [[] for _ in args.parts], begin + first / RATE
    for side in (0, 1):
        cut = [sound[side][reach + first + lag:reach + first + lag + size] for sound, lag in zip(sounds, [0] + [lag for lag, _ in shifts])]
        mix, parts = cut[0], cut[1:]; use = [i for i, part in enumerate(parts) if decibel(dot(part, part) / size) > -80]
        wanted = [dot(parts[i], mix) for i in use]; gains = solve([[dot(parts[i], parts[k]) for k in use] for i in use], wanted)
        whole = dot(mix, mix); rest = decibel(max(1e-12, 1 - dot(gains, wanted) / whole)) if use and whole > 1e-9 else 0; worst = max(worst, rest)
        for i in range(len(parts)): lines[i].append(gains[use.index(i)] if i in use else None)
        print(f"{seconds:6.1f} to {seconds + size / RATE:.1f} s, {('left', 'right')[side]}: left over {rest:.1f} dB")
    both = [None if None in line else decibel(sum(gain * gain for gain in line) / 2) for line in lines]
    for text, line, (lag, alike), level in zip(args.parts, lines, shifts, both):
        shown = [f"{decibel(gain * gain):+7.1f}" if gain is not None else "   silent" for gain in line]
        print(f"  {text.rpartition('/')[2]:28s} left {shown[0]}  right {shown[1]}" + (f"  both {level:+6.1f}  against the first {level - both[0]:+6.1f} dB" if level is not None and both[0] is not None else "") + f"   moved {lag / RATE * 1000:+.1f} ms, alike {alike:.2f}"
              + ("   not in this mix" if None not in (level, both[0]) and level - both[0] < ABSENT else ""))
if worst > LEFT: stop(f"left over {worst:.1f} dB: these numbers cannot be used")
