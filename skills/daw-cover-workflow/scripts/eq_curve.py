"""Does an EQ in the DAW do what was calculated? Needs Python 3 and ffmpeg.

usage: eq_curve.py before.wav[@START] after.wav[@START] planned.wav[@START] [--limit DB]
All three are one part alone with the same notes: exported before the EQ was changed, exported after it, and the one before with the same EQ put
on it by ffmpeg (equalizer=f=..:t=q:w=..:g=..). Two EQs with the same numbers can differ, above all in how wide a cut is.
START     the second of the file where its sound begins, when the files do not begin at the same moment
--limit   default 1 dB: so much between the two curves is listed
For each semitone from 30 to 7000 Hz: how much louder the sound became, "done" in the DAW and "planned" by the calculation. Ranges in which the
part holds almost nothing (60 dB below its loudest semitone) are left out.
Exit status: 0 the curves agree, 1 they differ somewhere, 2 the input could not be used, such as other notes, a note that is missing in one file, a synth that plays
each time anew, or a compressor. A missing note is not found where it is 15 dB softer than another pitch that sounds with it. An EQ far from the
planned one can look like a missing note: the curves are printed before the script stops for that reason.
"""
import argparse, statistics
from equal_loud import numbers
from midi_notes import pitch_name, stop
from sound import RATE, decibel, hertz, load, must_end_together, source, spectrum, spread_out

SIZE, PITCHES, NOTHING, LIMIT = 16384, range(23, 118), 60, 1       # samples in one piece; semitones; dB; dB
PLACES = (-.35, 0, .35)                                  # semitones around the middle of each that are measured
SHORT = ((5120, 23), (2560, 50))                         # samples in a shorter piece, in which one missing note shows, and the lowest pitch that it can tell
CLEAR, QUIET, GONE = 15, 40, 12                          # dB: below the loudest semitone of a piece, and that below the loudest of all, nothing is asked; by so much one semitone differs when a note is missing or added
STEADY, LOUD = 1, 1000                                   # dB by which the change of one semitone may differ from second to second; only semitones with at least this part of the power of the loudest one tell it

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for name in ("before", "after", "planned"): parser.add_argument(name)
parser.add_argument("--limit", type=float, default=LIMIT); args = parser.parse_args()
files = [source(text) for text in (args.before, args.after, args.planned)]; sounds = [numbers(load(*file), file[0]) for file in files]
must_end_together(files, sounds); size = min(len(sound[0]) for sound in sounds); starts = list(range(0, size - SIZE + 1, SIZE // 2)) or stop("the files are shorter than one second")
each = 2 * len(PLACES)

def piece(task):
    """The power of each semitone from `low` up in one piece of one file"""
    sound, first, size, low = task; values = spectrum(sounds[sound], first, size, [round(hertz(pitch + part) * size / RATE) for pitch in PITCHES if pitch >= low for part in PLACES]); half = len(values) // 2
    return [sum(value * value for side in (0, half) for value in values[side + k:side + k + each]) for k in range(0, half, each)]
def added(rows): return [sum(column) for column in zip(*rows)]
found = spread_out(piece, [(sound, first, SIZE, PITCHES[0]) for sound in range(3) for first in starts]); many = len(starts)
whole = [added(found[sound * many:(sound + 1) * many]) for sound in range(3)]; top = max(whole[0])
if top <= 0: stop(f"{files[0][0]} is silent")
heard = [k for k in range(len(PITCHES)) if whole[0][k] > top * 10 ** (-NOTHING / 10)]
rows = [(PITCHES[k], *(decibel(whole[sound][k] / whole[0][k]) for sound in (1, 2))) for k in heard]
least = max(map(max, found[:many])) * 10 ** (-QUIET / 10)
for sound in (1, 2):                                     # an EQ changes one semitone by the same amount all the time. The noise of a synth in a long rest does not
    off = [abs(decibel(after[k] / before[k]) - row[sound]) for before, after in zip(found[:many], found[sound * many:]) if max(before) > least for k, row in zip(heard, rows) if before[k] > max(before) / LOUD]
    if statistics.median(off) > STEADY: stop(f"{files[sound][0]} is not {files[0][0]} with another EQ: how much one semitone changes differs by {statistics.median(off):.1f} dB from second to second. Other notes, another START, or an effect that is no EQ?")
print("pitch    Hz    done planned")
far = [row for row in rows if abs(row[1] - row[2]) > args.limit]
for pitch, done, planned in rows:
    if max(abs(done), abs(planned)) >= .5 or abs(done - planned) > args.limit: print(f"{pitch_name(pitch):5s}{hertz(pitch):6.0f} {done:+7.1f} {planned:+7.1f}" + (" *" if abs(done - planned) > args.limit else ""))
most = max(rows, key=lambda row: abs(row[1] - row[2]))
print(f"{len(far)} of {len(rows)} semitones differ by more than {args.limit:g} dB (*); the most at {hertz(most[0]):.0f} Hz: {most[1]:+.1f} instead of {most[2]:+.1f} dB")

def odd(ones, others):
    """{(piece, semitone): True if it is louder} where one file differs from another far more than in its other pieces"""
    least, found = max(map(max, others)) * 10 ** (-QUIET / 10), {}; gains = []
    for k in range(len(ones[0])):                        # how the EQs of the two differ at this pitch: where it is clearly heard, or else everywhere
        ratios = [(two[k] > max(two) * 10 ** (-CLEAR / 10), one[k] / two[k]) for one, two in zip(ones, others) if max(two) > least and two[k]]; gains.append(statistics.median([ratio for clear, ratio in ratios if clear] or [ratio for _, ratio in ratios] or [1]))
    for number, (one, two) in enumerate(zip(ones, others)):
        two = [value * gain for value, gain in zip(two, gains)]; most = max(one + two)
        if most > least: found.update({(number, k): a > b for k, (a, b) in enumerate(zip(one, two)) if max(a, b) > max(most * 10 ** (-CLEAR / 10), min(a, b) * 10 ** (GONE / 10))})
    return found
for short, low in SHORT:                                 # one missing note hardly moves the median. An EQ that is not the planned one blurs single pieces, but then the file is still like the one before
    firsts = range(0, size - short + 1, short // 2); three = spread_out(piece, [(sound, first, short, low) for sound in range(3) for first in firsts]); before, after, planned = (three[sound * len(firsts):(sound + 1) * len(firsts)] for sound in range(3))
    louder = odd(after, planned); both = louder.keys() & odd(after, before).keys()
    if both: number = min(both)[0]; k = max((k for at, k in both if at == number), key=lambda k: before[number][k] + after[number][k]); stop(f"{files[1][0]} does not play what {files[0][0]} plays: {firsts[number] / RATE:.1f} s after its start, {pitch_name(low + k)} is much {'louder' if louder[number, k] else 'weaker'} than in the rest of the file. A note that is missing, added or changed? Or an EQ far from the planned one: see the curves")
raise SystemExit(1 if far else 0)
