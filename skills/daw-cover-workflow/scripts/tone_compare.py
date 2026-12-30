"""Compare overtones and decay of the same notes in the original and in the trial. Needs Python 3 and ffmpeg.

usage: tone_compare.py original.wav[@BAR1] trial.wav[@BAR1] --midi song.mid --track NAME --bpm 120
                       [--bars 9-40] [--louder DB] [--limit DB]
BAR1 is where bar 1 begins in that file, in seconds. Choose --bars where little else sounds in the original.
--louder  how much quieter the trial was made on purpose; it is raised by this before comparing
--limit   largest difference that passes, default 8 dB
For every pitch: the middle of all its notes, trial minus original, left and right together. h1 is the level of the note
itself, h2-h8 are its overtones against h1, and +60 ... +240 how far it has decayed that many ms after the start.
"." means too quiet in both, or the note is over by then. Pitches with fewer than 5 notes are left out. Exit status: 0 all within --limit, 1 not, 2 the input could not be used.
"""
import argparse, collections, statistics
from midi_notes import pitch_name, read_midi, stop
from sound import SILENT, bars_of, decibel, hertz, load, must_reach, source, spread_out, tone

OVERTONES, LATER = range(1, 9), (.06, .12, .24)
FEWEST = 5     # notes of one pitch: fewer are too easily covered by other instruments
QUIET = -36    # dB against h1: an overtone below this in both is not compared

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("trial"); parser.add_argument("--midi", required=True)
parser.add_argument("--track", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--bars", type=bars_of); parser.add_argument("--louder", type=float, default=0)
parser.add_argument("--limit", type=float, default=8)
args = parser.parse_args()
places, lengths = collections.defaultdict(list), collections.defaultdict(list)
for start, length, pitch, _ in read_midi(args.midi).get(args.track) or stop(f"no notes in {args.track}"):
    if not args.bars or int(start // 4) + 1 in args.bars: places[pitch].append(start * 60 / args.bpm); lengths[pitch].append(length * 60 / args.bpm)
places = {pitch: found for pitch, found in places.items() if len(found) >= FEWEST}
if not places: stop(f"no pitch of {args.track} comes {FEWEST} times or more")
sounds = []
for text in (args.original, args.trial): path, bar1 = source(text); sounds.append(load(path, bar1)); must_reach(sounds[-1], max(map(max, places.values())), path)

def both(sound, at, length, hz): return decibel(sum(10 ** (tone(side, at, length, hz) / 10) for side in sound) / 2)
def measure(task):
    pitch, sound = task; hz, length = hertz(pitch), .12 if pitch < 60 else .08
    rows = [[both(sound, at + .006, length, hz * k) for k in OVERTONES] + [both(sound, at + .006 + later, .06, hz) for later in (0, *LATER)] for at in places[pitch]]
    middle = [statistics.median(column) for column in zip(*rows)]; first, start = middle[0], middle[len(OVERTONES)]
    return [first] + [value - first for value in middle[1:len(OVERTONES)]] + [value - start for value in middle[len(OVERTONES) + 1:]]

pitches = sorted(places); found = spread_out(measure, [(pitch, sound) for pitch in pitches for sound in sounds]); far = 0
for name, rows in ((args.original, found[::2]), (args.trial, found[1::2])):
    if max(row[0] for row in rows) < SILENT / 2: stop(f"{name}: silent at the notes")
print("note  times" + "".join(f"{f'h{k}':>6s}" for k in OVERTONES) + "".join(f"{f'+{later * 1000:.0f}':>6s}" for later in LATER))
for k, pitch in enumerate(pitches):
    original, trial = found[2 * k], found[2 * k + 1]; cells = []
    for number, (one, two) in enumerate(zip(original, trial)):
        gap = two - one + (args.louder if number == 0 else 0)
        over = number >= len(OVERTONES) and LATER[number - len(OVERTONES)] + .06 > statistics.median(lengths[pitch])
        if number and max(one, two) < QUIET or over: cells.append("     ."); continue
        far += abs(gap) > args.limit; cells.append(f"{gap:+5.0f}" + ("*" if abs(gap) > args.limit else " "))
    print(f"{pitch_name(pitch):5s} {len(places[pitch]):5d}" + "".join(cells))
print(f"{far} values are more than {args.limit:g} dB apart (*)" if far else f"all within {args.limit:g} dB")
raise SystemExit(1 if far else 0)
