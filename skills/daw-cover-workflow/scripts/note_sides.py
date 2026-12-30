"""Where does every note lie, left or right, and is the quieter side the same wave upside down? Needs Python 3 and ffmpeg.

usage: note_sides.py song.mid original.wav[@BAR1] mine.wav[@BAR1] --track NAME[,NAME ...] --with NAME,...|none --bpm 120
                     [--bars 9-40] [--cycle 4] [--bend SEMITONES] [--limit DB] [--all]
original.wav is the separated original that holds the part, mine.wav all of your own parts that lie in it, added up (mix_parts.py).
--track  the part: tracks that play the same notes left and right are one part
--with   the other tracks of song.mid that sound in these files, or none
--cycle  bars after which the pattern comes again (default 4)
--bend   how many semitones a full pitch bend is, as the notes were written. Needed only where a named track slides
A width that is right on average can hide notes on the wrong side. Notes of the same pitch and place are one row, the middle of all repeats
counts. Measured on the overtones 1 to 6 that no overtone of another note touches, also while that one slides. For the original and for yours:
left +12   so many dB louder on the left ("right" and "middle", less than 3 dB, in the same way)
turned     the quieter side is the louder one upside down: left and right added up cancel each other. "alike": it is not. "both": some
           repeats are turned and some are alike. "alone": nothing is heard on the other side, or it is another sound
A row is off when the two lie more than --limit (default 5 dB) apart; when three repeats or more are turned in one and alike in the other; or
when a quarter of the repeats, three at least, lie on the other side (3 dB or more in both). The bars are named. The last lines count the
turned notes for every 8 bars; bars in which three notes or more, and at least a quarter of those heard on both sides, are the other way are
off too, since a part can change in the middle of the song. So do not turn a whole track because of a few bars, and do not guess: a sound
that is not all the way at one side is often alike. Where the original itself says "both" or "alone", and "middle" or 5 dB or less, it has no clear
side, or the note is too weak in it: compare the same pitch in the other places before you move yours.
"shared with": a --with track plays the same note at the same time, in half of the repeats or more. Then the sum of both is compared, and the
louder one decides; such rows are counted at the end. A --with track whose note on the same key ended just before, such as an echo, is not
named, though its tail still counts: look for one before you move a note.
Overtones more than 16 dB weaker than the strongest one do not count: they may leak in from another note.
Not judged: rows with fewer than three repeats, hidden ones (also when none of the overtones 1 to 3 is free, or when all of them are more than
16 dB weaker than a higher one, as in a sound without lows), and those whose repeats do not agree within 3 dB. A part that changes sides in the middle of the song is not judged, or judged by the majority: measure each scene with
--bars as well.
Exit status: 0 no row is off, 1 at least one is, 2 the input could not be used. Assumes 4/4 and one tempo.
"""
import argparse, array, bisect, collections, math, statistics
from midi_notes import pitch_name, read_midi, slides_of, stop
from sound import RATE, bars_of, covers, decibel, dot, hertz, load, must_reach, source, spread_out, wave

LENGTH, LATE, TAIL, REPEATS = .1, .008, .15, 3     # seconds: measured, after the start; how long a note before still sounds; notes
QUIET, WEAK, STEADY, ALONE = -62, 16, 3, 30        # dB: weakest overtone, how much weaker than the note's strongest one, spread of the repeats, a side so much quieter is empty
LIKE = .5                                          # so sure must the likeness of the two sides be

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for name in ("midi", "original", "mine"): parser.add_argument(name)
parser.add_argument("--track", required=True); parser.add_argument("--with", dest="others", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--bars", type=bars_of); parser.add_argument("--cycle", type=int, default=4); parser.add_argument("--limit", type=float, default=5)
parser.add_argument("--bend", type=float); parser.add_argument("--all", action="store_true"); args = parser.parse_args()
if args.cycle < 1 or args.bpm <= 0: stop("--cycle and --bpm must be more than 0")
bends = {}; beat, tracks, names = 60 / args.bpm, read_midi(args.midi, bends), args.track.split(",")
def notes_of(wanted):
    for name in wanted: tracks.get(name) or stop(f"no notes in {name}; tracks: {', '.join(tracks)}")
    return sorted({(start * beat, size * beat, pitch, name) for name in wanted for start, size, pitch, _ in tracks[name]})
def bar_of(start): return int(start / beat / 4 + 1e-6) + 1
chosen = list({(round(note[0], 3), note[2]): note for note in notes_of(names) if not args.bars or bar_of(note[0]) in args.bars}.values()) or stop("no notes in --bars")
strangers = args.others.split(",") if args.others != "none" else []; around = notes_of(names + strangers); slide = slides_of(bends, names + strangers, args.bend); begins = [note[0] for note in around]; longest = max(note[1] for note in around)
same = collections.defaultdict(list)
for name in strangers:
    for start, size, pitch, _ in notes_of([name]): same[pitch].append((start, start + size, name))
def times(start, size):
    """Of the measured time, in beats: its start, the moment until which the note is held in it, its end"""
    first, last = (start + LATE) / beat, (start + LATE + LENGTH) / beat; return first, max(first, min(last, (start + size) / beat)), last
def alike(name, other, first, last): return all(abs(a - b) < .1 for a, b in zip(slide(name, first, last), slide(other, first, last)))
def sharing(note):
    start, size, pitch, own = note; first, held, _ = times(start, size)
    return {name for begin, end, name in same[pitch] if begin < start + LATE + LENGTH and end > start + LATE and alike(name, own, first, held)}
sounds = []
for text in (args.original, args.mine): path, bar1 = source(text); sounds.append(load(path, bar1)); must_reach(sounds[-1], chosen[-1][0], path)

def vector(channel, at, hz):
    """One frequency as a pair of numbers: its size and where its wave stands"""
    first, size = round(at * RATE), round(LENGTH * RATE); part = channel[first:first + size]; part += array.array("f", bytes(4 * (size - len(part))))
    return [dot(part, one) * 2 / size for one in wave(size, hz)]

def measure(note):
    """For the original and for mine: {overtone: (left minus right in dB, louder side in dB, left times right, left power, right power)}"""
    start, size, pitch, own = note; first, held, last = times(start, size)
    here = hertz(pitch + statistics.median(slide(own, at, at)[0] for at in (first + (held - first) * k / 10 for k in range(11))))      # where it stays while it is held
    near = [other for other in around[bisect.bisect_left(begins, start - longest - TAIL):bisect.bisect_right(begins, start + LENGTH)]
            if other[0] + other[1] + TAIL > start and (other[2] != pitch or not alike(other[3], own, first, held))]
    touching = [[other + semitones for semitones in slide(name, min(first, (begin + long) / beat - .02), last)] for begin, long, other, name in near]    # its tail stays where it ended
    free = [h for h in range(1, 7) if here * h < 7000 and not any(covers(*other, here * h, 1.2 / LENGTH) for other in touching)]
    found = []
    for sides in sounds:
        one = {}
        for h in free:
            (a, b), (c, d) = (vector(side, start + LATE, here * h) for side in sides); left, right = a * a + b * b, c * c + d * d
            one[h] = max(-ALONE, min(ALONE, decibel(left) - decibel(right))), decibel(max(left, right)), a * c + b * d, left, right
        found.append(one)
    return found

def judged(repeats, which):
    """(left minus right, likeness of the sides in each repeat, left minus right in each repeat) of one row, or None where too little is heard.
    A dull note has no high overtones: what is found there leaks in from a neighbour. So weak ones do not count, and one of the first three must.
    One overtone alone decides only when it is the strongest"""
    kept, middles = [], []; loud = {h: statistics.median(one) for h in range(1, 7) if len(one := [found[which][h][1] for found in repeats if h in found[0]]) >= REPEATS}
    strongest = max(loud, key=loud.get, default=0); weakest = max(QUIET, loud.get(strongest, QUIET) - WEAK)
    for h in range(1, 7):
        one = [found[which][h] for found in repeats if h in found[0]]
        if len(one) < REPEATS or statistics.median(x[1] for x in one) <= weakest: continue
        middle = statistics.median(x[0] for x in one)
        if statistics.median(abs(x[0] - middle) for x in one) <= STEADY: kept.append(h); middles.append(middle)
    heard = [[found[which][h] for h in kept if h in found[0]] for found in repeats]
    return (statistics.median(middles), list(map(likeness, heard)), [statistics.median(x[0] for x in one) if one else 0 for one in heard]) if kept and kept[0] <= 3 and (strongest in kept or len(kept) > 1) else None

def likeness(heard):
    """-1 where the two sides are each other upside down, 1 where they are the same, 0 where they have nothing in common or one is empty"""
    left, right = sum(x[3] for x in heard), sum(x[4] for x in heard)
    return sum(x[2] for x in heard) / math.sqrt(left * right) if min(left, right) > max(left, right) * 10 ** (-ALONE / 10) else 0

def words(side, ways):
    turned, alike = sum(way < -LIKE for way in ways), sum(way > LIKE for way in ways)
    way = "both" if min(turned, alike) >= REPEATS else "alone" if max(turned, alike) * 2 < len(ways) else "turned" if turned > alike else "alike"
    return f"{'middle' if abs(side) < 3 else ('left' if side > 0 else 'right') + f' {min(abs(side), 60):+.0f}':9s} {way:6s}"

rows, eights = collections.defaultdict(list), collections.defaultdict(lambda: [0] * 5)
for note, found in zip(chosen, spread_out(measure, chosen)): rows[round(round(note[0] / beat * 4, 1) % (args.cycle * 16), 1), note[2]].append((bar_of(note[0]), found, sharing(note)))
seen = off = blind = doubled = 0
for (step, pitch), repeats in sorted(rows.items(), key=lambda row: (row[1][0][0], row[0])):
    bars, both = [bar for bar, _, _ in repeats], [judged([found for _, found, _ in repeats], which) for which in (0, 1)]
    shared = sorted(name for name in strangers if sum(name in x for _, _, x in repeats) * 2 >= len(repeats))
    if None in both: blind += 1; continue
    (a, first, here), (b, second, there) = both; seen += 1; doubled += bool(shared)
    for bar, x, y in zip(bars, first, second):
        eight = eights[(bar - 1) // 8]
        for k, way in enumerate((x, y)): eight[k * 2] += way < -LIKE; eight[k * 2 + 1] += abs(way) > LIKE
        eight[4] += x * y < 0 and min(abs(x), abs(y)) > LIKE
    other = [bar for bar, x, y in zip(bars, first, second) if x * y < 0 and min(abs(x), abs(y)) > LIKE]
    moved = [bar for bar, x, y in zip(bars, here, there) if x * y < 0 and min(abs(x), abs(y)) >= 3]
    astray = len(moved) >= max(REPEATS, len(bars) / 4); wrong = abs(a - b) > args.limit or len(other) >= REPEATS or astray; off += wrong
    if wrong or args.all: print(f"{'OFF ' if wrong else 'fits'} bar {bars[0]:3d} {int(step % 16 // 4) + 1}-{int(step % 4) + 1}  {pitch_name(pitch):4s} x{len(bars):<3d} original {words(a, first)}  mine {words(b, second)}"
                                + (f"  not the same way up in bars {', '.join(map(str, other))}" if len(other) >= REPEATS else "")
                                + (f"  on the other side in bars {', '.join(map(str, moved))}" if astray else "")
                                + (f"  shared with {', '.join(shared)}" if shared else ""))
if not seen: stop(f"no row can be judged ({blind} hidden, without lows, too few or not steady)")
for label, k in (("original", 0), ("mine", 2)): print(f"turned notes in {label:8s} of those heard on both sides, by bars:  " + "  ".join(f"{e * 8 + 1}-{e * 8 + 8} {x[k]}/{x[k + 1]}" for e, x in sorted(eights.items())))
part = [f"{e * 8 + 1}-{e * 8 + 8}" for e, x in sorted(eights.items()) if x[4] >= max(REPEATS, min(x[1], x[3]) / 4)]
if part: print(f"OFF  many notes are turned in one and alike in the other in bars {', '.join(part)}")
print(f"{seen} rows judged, {off} off, {blind} not judged" + (f"; {doubled} of the judged rows are shared with another track" if doubled else ""))
raise SystemExit(1 if off or part else 0)
