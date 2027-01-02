"""Does our mix hide the voice more than the original does? Needs Python 3 and ffmpeg. No sound is written.

usage: voice_overlap.py mix.wav[@BAR1] --pair voice-a.wav[@BAR1],no-voice-a.wav[@BAR1] [--pair voice-b.wav[@BAR1],no-voice-b.wav[@BAR1]]
                        --bpm 120 --bars 9-24[@LATER] --bars 25-40[@LATER] [--voice recorded.wav[@BAR1]]
Use it when the parts have their levels and part_levels.py was answered, and again with --voice when a voice was recorded.
mix.wav   our mix without the voice that is measured
--pair    the voice and all the rest of the original, as one separation made them: do not change the level of one of the two. A separation
          takes sound away from both, so give two pairs from different ones. Only what both show is listed. With one pair some bars
          are listed although nothing is wrong (up to 5 of 92 in one song): take them as places to listen to
--bars    a section in which someone sings, one option for each section. Whole sections: a voice is measured against its own mean there.
          All sections in one run: the loudness is matched once over all of them, so a run for each would hide that one section is too loud
LATER     for a song that changes its tempo: by how many seconds the section begins later than it would at --bpm from bar 1 on, below 0 earlier
--voice   the recorded voice as it sounds in the mix (its fader and effects in the file), exported like mix.wav. The difference in level
          between these two files is kept. Set it first: a voice 2 dB too soft was listed in 24 of 92 bars. Another voice also has another
          tone colour, so then a range that is listed says little: another take of the same singer gave up to 3 bars and 4 ranges.
          Without it, mix.wav is brought to the loudness of each no-voice file and gets the original voice
BAR1 is where bar 1 begins in the file, in seconds. A bar lasts 240 / --bpm seconds, whatever its metre, and the tempo is steady inside a section.
The bars are cut into steps of 1/64 note and 20 bands of a third octave, 100 Hz to 8 kHz. Two numbers that are found in different ways:
  hidden  share of the places where the voice has something to lose (no more than 15 dB below its own mean in the band) in which it is 5 dB or more
          below the mix, with what loud sound lower down covers. Places count by what the band is worth for words (ANSI S3.5)
  left    share of the loudness of the voice that is still heard over the mix (partial loudness, Moore, Glasberg and Baer 1997)
Listed: a bar with "hidden" 8 points or more higher than the original has it and "left" 5 or more lower; a range of pitch in a section with
"hidden" 8 points or more higher. The limits come from one song: the original with its repeated sections exchanged gave 3 and 0 bars of 92 and no
range; the mix that was accepted by ear gave 2 bars and no range.
A listed place is a candidate, for a comparison by ear. Turn down what part_levels.py calls louder there.
Not found: one part that is too loud often does not show here at all, even by 6 dB: run part_levels.py as well. A bar that is too loud as a whole was
listed in 36 of 92 cases with 3 dB, 62 with 4 dB, 88 with 6 dB. A range 3 dB too loud was listed below 1.4 kHz in 5 or 6 of 6 sections, above
in 0 or 1; 6 dB above 2.8 kHz in 1 to 4. A wrong BAR1 of a voice is found only with two pairs, and not for the recorded voice. A wrong --bpm is not noticed: other bars
are then compared, and the numbers of the bars are wrong. Another person or
another key needs --voice: the separated voice does not stand for it. It takes about half a minute for a song of 4.5 minutes and two pairs.
Exit status: 0 nothing listed, 1 something is, 2 the input could not be used, or not one bar of a section could be measured; the others are still printed.
"""
import sys; sys.dont_write_bytecode = True
import argparse, cmath, math, statistics
from equal_loud import loudness, numbers, only_a_voice, rhythm, runs_with
from midi_notes import stop
from sound import bars_of, decibel, dot, load, source, spread_out

NAMES = [100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000]
CENTRES = [10 ** (n / 10) for n in range(20, 40)]; WIDTHS = [centre * (10 ** .05 - 10 ** -.05) for centre in CENTRES]                              # Hz
WORTH = [0, 0, .0083, .0095, .0150, .0289, .0440, .0578, .0653, .0711, .0818, .0844, .0882, .0898, .0868, .0844, .0771, .0527, .0364, .0185]      # of a band for words, ANSI S3.5-1997
RANGES = {"160-315 Hz": (2, 6), "400-630 Hz": (6, 9), "800-1250 Hz": (9, 12), "1.6-2.5 kHz": (12, 15), "3.15-5 kHz": (15, 18), "6.3-8 kHz": (18, 20)}
STEPS, EAR = 64, 75                                     # in a bar; dB: sound pressure of the mix at the ear, a guess; 60 and 90 gave the same answer
HIDDEN, SOUNDS, REACH, FIRST = -5, 25, 15, 2             # dB: voice against mix; a step counts that far below the loud steps of the voice, a band that far below its mean; lowest band counted
MORE, LESS, ENOUGH, FAINT, ALIKE, SOFT = 8, -5, 8, -20, 3, 1       # points of "hidden" and of "left"; weight that a bar needs; LU: no voice, two pairs agree, the level comes first

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("mix"); parser.add_argument("--pair", action="append", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--bars", action="append", required=True); parser.add_argument("--voice")
args = parser.parse_args()
if not args.bpm > 0: stop("--bpm must be above 0")
if len(args.pair) > 2 or any(pair.count(",") != 1 for pair in args.pair): stop("give one or two --pair voice.wav@BAR1,no-voice.wav@BAR1")
args.bars, shifts = zip(*((bars_of(bars), later) for bars, later in (source(text) for text in args.bars)))
if any(bars != list(range(bars[0], bars[-1] + 1)) or bars[0] < 1 for bars in args.bars): stop("--bars: one option for each section, such as --bars 9-24 --bars 25-40")
LATER = {}
for bars, later in zip(args.bars, shifts):
    if not math.isfinite(later) or any(LATER.setdefault(number, later) != later for number in bars): stop("--bars: a section needs one number of seconds after the @, and a bar cannot begin at two places")
bar, mix, pairs = 240 / args.bpm, source(args.mix), [[source(text) for text in pair.split(",")] for pair in args.pair]; recorded = source(args.voice) if args.voice else None
spans = [((bars[0] - 1) * bar + later, bars[-1] * bar + later) for bars, later in zip(args.bars, shifts)]; first, count = min(bars[0] for bars in args.bars) - 1, max(bars[-1] for bars in args.bars)
if min(start for start, _ in spans) < 0: stop("--bars: a section begins before bar 1")

def band_filter(centre, rate):
    """Three ffmpeg filters that together are a Butterworth filter of order 3 for this third octave, and by how many seconds they delay the sound"""
    low, high = (2 * rate * math.tan(math.pi * centre * 10 ** side / rate) for side in (-.05, .05)); wide, middle, sections = high - low, math.sqrt(low * high), []
    for turn in (2 / 3, 1, 4 / 3):
        half = cmath.exp(1j * math.pi * turn) * wide / 2
        for sign in (1, -1):
            pole = half + sign * cmath.sqrt(half * half - middle * middle); pole = (1 + pole / (2 * rate)) / (1 - pole / (2 * rate))
            if pole.imag > 0: sections.append((-2 * pole.real, abs(pole) ** 2))
    def answer(hz): back = cmath.exp(-2j * math.pi * hz / rate); return [(1 - back * back) / (1 + one * back + two * back * back) for one, two in sections]
    gains = [1 / abs(value) for value in answer(math.atan(middle / (2 * rate)) * rate / math.pi)]; before, after = (math.prod(answer(centre * side)) for side in (.999, 1.001))
    text = ",".join(f"biquad=a0=1:a1={one:.15g}:a2={two:.15g}:b0={gain:.15g}:b1=0:b2={-gain:.15g}" for (one, two), gain in zip(sections, gains))
    return f"aresample={rate},aformat=sample_fmts=dblp,{text}", -cmath.phase(after / before) / (2 * math.pi * centre * .002)

def powers(task):
    """Mean power of one band of one sound in every step from the first bar to the last, both sides added"""
    (path, bar1), band = task; rate = 16000 if NAMES[band] < 4000 else 48000; text, late = band_filter(CENTRES[band], rate); sound = load(path, bar1, text, rate)
    def edge(number, step): return round(((number - 1) * bar + step * bar / STEPS + LATER[number] + late) * rate)
    edges = [(edge(number, step), edge(number, step + 1)) if number in LATER else (0, 1) for number in range(first + 1, count + 1) for step in range(STEPS)]
    return [sum(dot(side[a:b], side[a:b]) for side in sound) / (b - a) for a, b in edges]

def covered(mix, raised):
    """Power in each band and step that the mix covers, spread upwards as in ANSI S3.5. raised: dB from the power of the file to the pressure at the ear"""
    total = [[value * 10 ** (raised / 10) / width for value in row] for row, width in zip(mix, WIDTHS)]; result = [row[:] for row in total]
    for low in range(19):
        ways = [3.32 * math.log10(.89 * CENTRES[high] / CENTRES[low]) for high in range(low + 1, 20)]; wide = 10 * math.log10(CENTRES[low]) - 6.353
        for step, value in enumerate(total[low]):
            level = decibel(value); slope = -80 + .6 * (level + wide)
            for high, way in enumerate(ways, low + 1): result[high][step] += 10 ** ((level + slope * way) / 10)
    return [[value * width / 10 ** (raised / 10) for value in row] for row, width in zip(result, WIDTHS)]

def places(voice, steps):
    """{(band, step)} where the voice has something to lose in this section"""
    whole = {step: sum(voice[band][step] for band in range(FIRST, 20)) for step in steps}; order = sorted(whole.values()); loud = order[round(.9 * (len(order) - 1))]
    on = [step for step in steps if whole[step] > loud * 10 ** (-SOUNDS / 10)] if loud > 1e-12 else []; means = [statistics.fmean(row[step] for step in on) if on else 0 for row in voice]
    return {(band, step) for band in range(FIRST, 20) for step in on if voice[band][step] >= means[band] * 10 ** (-REACH / 10) > 1e-14}

def hidden(voice, cover, cells):
    """Weight of these places, and the share of it in % in which the voice is hidden"""
    total = sum(WORTH[band] for band, _ in cells); line = 10 ** (HIDDEN / 10)
    return total, 100 * sum(WORTH[band] for band, step in cells if voice[band][step] <= cover[band][step] * line) / total if total else math.nan

def left(voice, mix, raised, steps):
    """% of the loudness of the voice that is heard over the mix, all bands and steps"""
    K, A, QUIET, up = .5, 4.6, 2.3, 10 ** (raised / 10); base, floor = A ** .2, (QUIET + A) ** .2; heard = alone = 0
    def part(sound, noise):
        edge = K * noise + QUIET; top = (noise * (1 + K) + QUIET + A) ** .2; both = (sound + noise + A) ** .2
        if sound >= edge: return max(0, both - base - (top - floor) * (edge / max(sound, 1e-9)) ** .3)
        under = (noise + A) ** .2; return max(0, (2 * sound / (sound + edge)) ** 1.5 * (floor - base) / max(top - under, 1e-12) * (both - under))
    for band in range(FIRST, 20):
        for step in steps: value = voice[band][step] * up; heard += part(value, mix[band][step] * up); alone += part(value, 0)
    return 100 * heard / alone if alone > 0 else math.nan

def bare(path): return path.rpartition("/")[2]
ours = loudness(*mix, spans); loud = [[loudness(*one, spans) for one in pair] for pair in pairs]; sung = loudness(*recorded, spans) if recorded else None
for (voice, rest), (own, back) in zip(pairs, loud):
    if own - back < FAINT: stop(f"{voice[0]} is {back - own:.0f} dB softer than {rest[0]} in these bars: nobody sings there")
if len(pairs) == 2 and abs(loud[0][0] - loud[0][1] - loud[1][0] + loud[1][1]) > ALIKE: stop(f"the voice is {loud[0][0] - loud[0][1]:+.1f} dB against the rest in the first pair and {loud[1][0] - loud[1][1]:+.1f} in the second: the level of one file was changed")
if recorded and sung - ours < FAINT: stop(f"{recorded[0]} is {ours - sung:.0f} dB softer than {mix[0]} in these bars")
for voice, rest in [*pairs, *([(recorded, mix)] if recorded else [])]: only_a_voice(voice, rest)
if recorded: numbers(load(*recorded), recorded[0])
beats = [[rhythm(numbers(load(*one), one[0])) for one in pair] for pair in pairs]; runs_with(rhythm(numbers(load(*mix), mix[0])), beats[0][1], mix[0], pairs[0][1][0])
if len(pairs) == 2: [runs_with(beats[1][side], beats[0][side], pairs[1][side][0], pairs[0][side][0]) for side in (1, 0)]

sounds = list(dict.fromkeys([mix, *(one for pair in pairs for one in pair), *([recorded] if recorded else [])])); found = iter(spread_out(powers, [(sound, band) for sound in sounds for band in range(20)]))
bands = {sound: [next(found) for _ in range(20)] for sound in sounds}; sections = [[step - first * STEPS for step in range((bars[0] - 1) * STEPS, bars[-1] * STEPS)] for bars in args.bars]
def look(voice, rest, raised):
    """For every bar and for every range of every section: what is hidden and what is left"""
    cover = covered(rest, raised); cells = set().union(*(places(voice, steps) for steps in sections)); by_bar, by_range, whole = {}, {}, []
    at_step = {}
    for band, step in cells: at_step.setdefault(step, []).append((band, step))
    def inside(steps): return [cell for step in steps for cell in at_step.get(step, ())]
    for bars, steps in zip(args.bars, sections):
        here = inside(steps); whole.append((*hidden(voice, cover, here), left(voice, rest, raised, steps)))
        for name, (low, high) in RANGES.items(): by_range[bars[0], name] = hidden(voice, cover, [cell for cell in here if low <= cell[0] < high])
        for at, number in enumerate(bars): part = steps[at * STEPS:(at + 1) * STEPS]; by_bar[number] = (*hidden(voice, cover, inside(part)), left(voice, rest, raised, part))
    return by_bar, by_range, whole
def scaled(rows, gain): return [[value * 10 ** (gain / 10) for value in row] for row in rows]

print(f"the mix has {ours:.1f} LUFS in these bars" + (f", the recorded voice {sung:.1f}: {sung - ours:+.1f} dB" if recorded else "")); results = []
mine = look(bands[recorded], bands[mix], EAR - ours) if recorded else None
soft = min(own - back for own, back in loud) - sung + ours if recorded else 0
if soft > SOFT: print(f"the recorded voice is {soft:.1f} dB softer against the mix than the voice in the original: set its level first, and measure again")
for (voice, rest), (own, back) in zip(pairs, loud):
    print(f"{bare(voice[0])}: the voice is {own - back:+.1f} dB against the rest" + ("" if recorded else f"; the mix was brought to the loudness of {bare(rest[0])}: {back - ours:+.1f} dB"))
    results.append((mine or look(bands[voice], scaled(bands[mix], back - ours), EAR - back), look(bands[voice], bands[rest], EAR - back)))
print("\nsection     " + "   ".join("hidden %: original -> ours   left %: original -> ours" for _ in pairs))
for at, bars in enumerate(args.bars): print(f"{f'{bars[0]}-{bars[-1]}':12s}" + "   ".join(f"{old[2][at][1]:18.0f} -> {new[2][at][1]:<4.0f}{old[2][at][2]:20.0f} -> {new[2][at][2]:<4.0f}" for new, old in results))
print("\nhidden, ours minus the original, in points" + (", the smaller of the two" if len(pairs) == 2 else "") + "\nsection     " + "".join(f"{name:>13s}" for name in RANGES)); wide = []
for bars in args.bars:
    line = [min(new[1][bars[0], name][1] - old[1][bars[0], name][1] for new, old in results) for name in RANGES]; wide += [(bars, name, value) for name, value in zip(RANGES, line) if value >= MORE]
    print(f"{f'{bars[0]}-{bars[-1]}':12s}" + "".join(f"{value:+12.1f}{'*' if value >= MORE else ' '}" for value in line))
bad, measured = [], set()
for number in sorted({number for bars in args.bars for number in bars}):
    both = [(new[0][number], old[0][number]) for new, old in results]
    if any(one[0] < ENOUGH for pair in both for one in pair): continue
    measured.add(number)
    more, less = min(new[1] - old[1] for new, old in both), max(new[2] - old[2] for new, old in both)
    if more >= MORE and less <= LESS: bad.append(number); print(f"bar {number}: hidden {' and '.join(f'{old[1]:.0f} -> {new[1]:.0f}' for new, old in both)}, left {' and '.join(f'{old[2]:.0f} -> {new[2]:.0f}' for new, old in both)}")
total = len({number for bars in args.bars for number in bars}); print(f"{len(measured)} of {total} bars measured, in the others hardly anyone sings; {len(bad)} bars and {len(wide)} ranges hide the voice more than the original")
unjudged = [f"{bars[0]}-{bars[-1]}" for bars in args.bars if measured.isdisjoint(bars)]
if unjudged: stop(f"not judged: bars {', '.join(unjudged)}: the voice sounds too briefly to measure a single bar there. Listen to it, or take a section in which someone sings longer")
raise SystemExit(1 if bad or wide else 0)
