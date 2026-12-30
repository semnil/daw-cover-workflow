"""Compare when notes start and end in two sounds: the original against the trial, or two separations. Needs Python 3 and ffmpeg.

usage: note_times.py original.wav[@BAR1] trial.wav[@BAR1] --midi song.mid --track NAME --bpm 120
                     [--bars 9-40] [--limit MS] [--end-limit MS]
BAR1 is where bar 1 begins in that file, in seconds. The track must play one note at a time.
start   where the energy, over one cycle of the note, passes half of its rise; only notes after a gap are used. One
        cycle of a low note is about 25 ms: a shorter window would measure the wave and not the note
end     where the note has fallen 12 dB below its loudest moment, or where the next note begins. A trial that starts late
        by some ms also ends late by as much; its notes are too long only when the end is later than the start is
Run it on two separations of the original first: their difference is the finest goal that makes sense.
Prints the middle of all differences and the range of the middle half.
Exit status: 0 both middles are within --limit (default 5 ms) and --end-limit (default a tenth of a sixteenth),
1 one is not, 2 the input could not be used.
"""
import argparse, itertools, statistics
from midi_notes import read_midi, stop
from sound import bars_of, hertz, load, must_reach, source

RATE, EARLY, LATE = 8000, .05, .08       # seconds searched before and after the place in the MIDI
FALLEN = 10 ** -1.2                      # 12 dB below the loudest moment: the note is over

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("trial"); parser.add_argument("--midi", required=True)
parser.add_argument("--track", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--bars", type=bars_of); parser.add_argument("--limit", type=float, default=5)
parser.add_argument("--end-limit", type=float)
args = parser.parse_args(); limits = args.limit, args.end_limit or 1500 / args.bpm
notes = read_midi(args.midi).get(args.track) or stop(f"no notes in {args.track}")
chosen = [note[0] * 60 / args.bpm for note in notes if not args.bars or int(note[0] // 4) + 1 in args.bars] or stop(f"no notes of {args.track} in --bars")
nexts = [note[0] for note in notes[1:]] + [notes[-1][0] + 4]; sounds = []
for text in (args.original, args.trial):
    path, bar1 = source(text); sides = load(path, bar1, "highpass=f=120,lowpass=f=1500", RATE); must_reach(sides, max(chosen), path, RATE)
    sounds.append([x + y for x, y in zip(*sides)])

def energies(sound, at, until, cycle):
    """Energy over one cycle, for every sample from `at` to `until`"""
    first, width, count = round(at * RATE), max(1, round(cycle * RATE)), round((until - at) * RATE)
    if first < 0 or count < 2 or first + count + width >= len(sound): return None, width
    sums = [0, *itertools.accumulate(value * value for value in sound[first:first + count + width])]
    return [sums[k + width] - sums[k] for k in range(count)], width
def start_of(sound, at, until, cycle):
    """Seconds from the place in the MIDI to the start; None if something sounds before it or nothing starts"""
    energy, width = energies(sound, at - EARLY, at + LATE, cycle)
    if not energy or max(energy) < width * 1e-7: return None
    quiet, loud = min(energy[:len(energy) // 2]), max(energy)
    if quiet > loud * .1: return None
    return (next(k for k, value in enumerate(energy) if value > (quiet + loud) / 2) + width / 2) / RATE - EARLY
def end_of(sound, at, until, cycle):
    """Seconds from the place in the MIDI to the end"""
    energy, width = energies(sound, at, until - cycle, cycle)
    if not energy or max(energy) < width * 1e-7: return None
    top = max(range(len(energy)), key=energy.__getitem__)
    return (next((k for k in range(top, len(energy)) if energy[k] < energy[top] * FALLEN), len(energy)) + width / 2) / RATE

far = 0
for name, measure, limit in (("starts", start_of, limits[0]), ("ends", end_of, limits[1])):
    found = []
    for (start, _, pitch, _), following in zip(notes, nexts):
        if args.bars and int(start // 4) + 1 not in args.bars or following <= start: continue
        one, two = (measure(sound, start * 60 / args.bpm, min(following, start + 4) * 60 / args.bpm, max(1 / hertz(pitch), .005)) for sound in sounds)
        if one is not None and two is not None: found.append((two - one) * 1000)
    if len(found) < 10: stop(f"only {len(found)} {name} can be measured in both sounds, too few to judge")
    quarter = statistics.quantiles(found, n=4); far += abs(quarter[1]) > limit
    print(f"{len(found)} {name} of {len(chosen)} notes: the trial is {abs(quarter[1]):.1f} ms {'earlier' if quarter[1] < 0 else 'later'}, middle half {quarter[0]:+.1f} to {quarter[2]:+.1f} ms, limit {limit:.0f} ms{' *' if abs(quarter[1]) > limit else ''}")
raise SystemExit(1 if far else 0)
