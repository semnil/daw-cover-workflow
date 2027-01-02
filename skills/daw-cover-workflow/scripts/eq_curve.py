"""Does an EQ in the DAW do what was calculated? Needs Python 3 and ffmpeg.

usage: eq_curve.py before.wav[@START] after.wav[@START] planned.wav[@START] [--limit DB]
All three are one part alone with the same notes: exported before the EQ was changed, exported after it, and the one before with the same EQ put
on it by ffmpeg (equalizer=f=..:t=q:w=..:g=..). Two EQs with the same numbers can differ, above all in how wide a cut is.
START     the second of the file where its sound begins, when the files do not begin at the same moment
--limit   default 1 dB: so much between the two curves is listed
For each semitone from 30 to 7000 Hz: how much louder the sound became, "done" in the DAW and "planned" by the calculation. Ranges in which the
part holds almost nothing (60 dB below its loudest semitone) are left out.
Exit status: 0 the curves agree, 1 they differ somewhere, 2 the input could not be used, such as other notes, a synth that plays each time anew, or a compressor.
"""
import argparse, statistics
from equal_loud import numbers
from midi_notes import pitch_name, stop
from sound import RATE, decibel, hertz, load, source, spectrum, spread_out

SIZE, PITCHES, NOTHING, LIMIT = 16384, range(23, 118), 60, 1       # samples in one piece; semitones; dB; dB
PLACES = (-.35, 0, .35)                                  # semitones around the middle of each that are measured
STEADY, LOUD = 1, 1000                                   # dB by which the change of one semitone may differ from second to second; only semitones with at least this part of the power of the loudest one tell it

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for name in ("before", "after", "planned"): parser.add_argument(name)
parser.add_argument("--limit", type=float, default=LIMIT); args = parser.parse_args()
files = [source(text) for text in (args.before, args.after, args.planned)]; sounds = [numbers(load(*file), file[0]) for file in files]
size = min(len(sound[0]) for sound in sounds); starts = list(range(0, size - SIZE + 1, SIZE // 2)) or stop("the files are shorter than one second")
places = [round(hertz(pitch + part) * SIZE / RATE) for pitch in PITCHES for part in PLACES]; near = len(PLACES)

def piece(task):
    sound, first = task; values = spectrum(sounds[sound], first, SIZE, places); half = len(values) // 2; each = 2 * near
    return [sum(value * value for side in (0, half) for value in values[side + k * each:side + (k + 1) * each]) for k in range(len(PITCHES))]
found = spread_out(piece, [(sound, first) for sound in range(3) for first in starts]); many = len(starts)
whole = [[sum(row[k] for row in found[sound * many:(sound + 1) * many]) for k in range(len(PITCHES))] for sound in range(3)]; top = max(whole[0])
if top <= 0: stop(f"{files[0][0]} is silent")
heard = [k for k in range(len(PITCHES)) if whole[0][k] > top * 10 ** (-NOTHING / 10)]
rows = [(PITCHES[k], *(decibel(whole[sound][k] / whole[0][k]) for sound in (1, 2))) for k in heard]
for sound in (1, 2):                                     # an EQ changes one semitone by the same amount all the time
    off = [abs(decibel(after[k] / before[k]) - row[sound]) for before, after in zip(found[:many], found[sound * many:]) for k, row in zip(heard, rows) if before[k] > max(before) / LOUD]
    if statistics.median(off) > STEADY: stop(f"{files[sound][0]} is not {files[0][0]} with another EQ: how much one semitone changes differs by {statistics.median(off):.1f} dB from second to second. Other notes, another START, or an effect that is no EQ?")
print("pitch    Hz    done planned")
far = [row for row in rows if abs(row[1] - row[2]) > args.limit]
for pitch, done, planned in rows:
    if max(abs(done), abs(planned)) >= .5 or abs(done - planned) > args.limit: print(f"{pitch_name(pitch):5s}{hertz(pitch):6.0f} {done:+7.1f} {planned:+7.1f}" + (" *" if abs(done - planned) > args.limit else ""))
most = max(rows, key=lambda row: abs(row[1] - row[2]))
print(f"{len(far)} of {len(rows)} semitones differ by more than {args.limit:g} dB (*); the most at {hertz(most[0]):.0f} Hz: {most[1]:+.1f} instead of {most[2]:+.1f} dB"); raise SystemExit(1 if far else 0)
