"""Which places of the song moved away from the original after a correction? Needs Python 3 and ffmpeg.

usage: got_worse.py original.wav[@BAR1] before.wav[@BAR1] after.wav[@BAR1] --bpm 120 [--midi song.mid --track NAME[,NAME ...]]
                    [--bars 9-40] [--louder DB] [--limit DB]
before.wav and after.wav are all the parts added up (mix_parts.py), before and after the correction. A correction of one part can harm a note
of another part: an EQ also turns the waves beside the place that it changes, and the two cancel each other. The part alone does not show it.
Use the same export of every part that was not touched, or its chance differences are listed too.
BAR1      where bar 1 begins in that file, in seconds
--midi    measure the notes too, each half beat of every note of the named tracks. Leave out drums
--bars    only these bars. Needed when one of the three files goes on with sound after another has ended
--louder  how much quieter both mixes were made on purpose. Without it each is raised until it is as loud as the original
--limit   default 2 dB: so much farther from the original than before is listed as worse
Measured in every bar: 21 ranges of a third of an octave, from 56 to 7100 Hz, for the middle (left plus right) and for the sides (left minus right).
What is more than 30 dB below the loudest range of that bar in the original, or a note more than 20 dB below the middle of all notes, is left out.
"from -1.0 to +4.0" is the mix minus the original in dB, before and after. Bars count as 4/4 with one tempo.
Exit status: 0 no place got worse, 1 some did, 2 the input could not be used.
"""
import argparse, math, statistics
from equal_loud import loudness, numbers, rhythm, runs_with
from midi_notes import pitch_name, read_midi, stop
from sound import RATE, around, bars_of, decibel, dot, hertz, load, must_end_together, must_reach, source, spectrum, spread_out, window

RANGES, HALF = [63 * 2 ** (k / 3) for k in range(21)], 2 ** (1 / 6)       # middle and half width of a third of an octave
WAIT = .2                                                # seconds by which the filter delays the sound; the longer, the steeper
QUIET, FAINT, LIMIT, GRID, LEAST = 30, 20, 2, .5, .1      # dB; dB; dB; beats between two places in a long note; seconds of a bar that are enough to measure it: a rounded --bpm puts the end of the last bar a little after the end of the file

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for name in ("original", "before", "after"): parser.add_argument(name)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--midi"); parser.add_argument("--track", default=""); parser.add_argument("--bars", type=bars_of)
parser.add_argument("--louder", type=float); parser.add_argument("--limit", type=float, default=LIMIT); args = parser.parse_args()
if not args.bpm > 0: stop("--bpm must be above 0")
if bool(args.midi) != bool(args.track): stop("--midi needs --track, and --track needs --midi")
beat, notes = 60 / args.bpm, {}
if args.midi:
    tracks = read_midi(args.midi)
    for name in filter(None, args.track.split(",")):
        for start, length, pitch, _ in tracks.get(name) or stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}"):
            for k in range(max(1, round(length / GRID))): notes[round(start + k * GRID, 2), pitch] = name

files = [source(text) for text in (args.original, args.before, args.after)]; sounds = [numbers(load(*file), file[0]) for file in files]; original, before, after = sounds
length = min(len(sound[0]) for sound in sounds) / RATE; bars = [bar for bar in range(1, math.ceil((length - LEAST) / beat / 4) + 1) if not args.bars or bar in args.bars]
if length < 4 * beat - LEAST: stop("the files are shorter than one bar")
if args.bars: must_reach([original[0][:round(length * RATE)]], (max(args.bars) - 1) * 4 * beat + LEAST, "the shortest of the three files")
must_end_together(files, sounds, max(args.bars) * 4 * beat if args.bars else math.inf, ", or name the bars with --bars")
runs_with(rhythm(before), rhythm(original), files[1][0], files[0][0]); runs_with(rhythm(after), rhythm(before), files[2][0], files[1][0])
loud = [args.louder] * 2 if args.louder is not None else [loudness(*files[0], [(0, length)]) - loudness(*file, [(0, length)]) for file in files[1:]]

def levels(task):
    """The middle and the sides of one file in one range, in dB for every bar"""
    (path, start), hz = task; out = []
    left, right = load(path, start - WAIT, f"atrim=end={min(start, WAIT) + length:.6f},apad=pad_dur={WAIT},firequalizer=gain='if(between(f,{hz / HALF:.3f},{hz * HALF:.3f}),0,-90)':delay={WAIT}")
    for bar in bars:
        first, last = (round((2 * WAIT + min(length, number * 4 * beat)) * RATE) for number in (bar - 1, bar)); size = last - first; one, two = (side[first:last] for side in (left, right)); both, across = dot(one, one) + dot(two, two), 2 * dot(one, two)
        out.append([decibel(max(0, value) / 4 / size) for value in (both + across, both - across)])
    return out
def strength(task):
    """How strong one file is at the pitch of a note"""
    sound, (at, pitch) = task; hz = hertz(pitch); size = window(hz); return decibel(sum(value * value for value in spectrum(sounds[sound], round((at * beat + .005) * RATE), size, around(hz, size))))

def compare(what, rows, unit):
    """rows: [(name of the place, original, before, after), ...]"""
    gaps = [(name, two + loud[0] - one, three + loud[1] - one) for name, one, two, three in rows]; worse = sorted((row for row in gaps if abs(row[2]) - abs(row[1]) > args.limit), key=lambda row: abs(row[1]) - abs(row[2])); better = sum(abs(row[1]) - abs(row[2]) > args.limit for row in gaps)
    if not gaps: print(f"{what}: nothing to measure"); return 0
    print(f"{what}: {len(gaps)} {unit}, from the original {statistics.fmean(abs(row[1]) for row in gaps):.1f} -> {statistics.fmean(abs(row[2]) for row in gaps):.1f} dB on average; {len(worse)} worse by more than {args.limit:g} dB, {better} better")
    for name, was, now in worse: print(f"  {name:32s} from {was:+5.1f} to {now:+5.1f}")
    return len(worse)

print(f"the mixes were raised by {loud[0]:+.1f} dB (before) and {loud[1]:+.1f} dB (after)"); found = spread_out(levels, [(file, hz) for file in files for hz in RANGES]); each = len(RANGES); rows = []
for b, bar in enumerate(bars):
    for side, name in enumerate(("middle", "sides")):
        own = [found[k][b][side] for k in range(each)]; top = max(own)
        rows += [(f"bar {bar} {name} {hz:.0f} Hz", own[k], *(found[n * each + k][b][side] for n in (1, 2))) for k, hz in enumerate(RANGES) if own[k] > max(top - QUIET, -90)]
count = compare("ranges", rows, "places")
if notes:
    spots = [spot for spot in sorted(notes) if hertz(spot[1]) < RATE * .45 and (spot[0] * beat + .1) < length and (not args.bars or int(spot[0] // 4) + 1 in args.bars)]
    values = spread_out(strength, [(sound, spot) for sound in range(3) for spot in spots]); size = len(spots); middle = statistics.median(values[:size]) if size else 0
    count += compare("notes", [(f"bar {int(at // 4) + 1} beat {at % 4 + 1:g} {pitch_name(pitch)} {notes[at, pitch]}", values[k], values[size + k], values[2 * size + k]) for k, (at, pitch) in enumerate(spots) if values[k] > middle - FAINT], "places")
raise SystemExit(1 if count else 0)
