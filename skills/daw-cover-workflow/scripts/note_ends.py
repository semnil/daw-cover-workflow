"""Does every note end when it ends in the original? Also for chords and other tracks that play several notes at once. Needs Python 3 and ffmpeg.

usage: note_ends.py song.mid ours.wav[@BAR1] --track NAME[,NAME ...] --bpm 120 --original stem.wav[@BAR1] OTHERS --original song.wav[@BAR1] OTHERS
                    [--bars 9-40] [--cycle 4] [--dull PITCH] [--bend 12] [--all]
ours.wav   an export of the tracks in --track and nothing else. BAR1 is where bar 1 begins in a file, in seconds
--original two or more: the song before it was split, and the part as one or more programs split it. OTHERS are the other tracks of song.mid
           heard in that file, with commas, or none; drums need not be named. A length counts only where at least two originals can be
           measured and all of these agree (within 20 ms, or a tenth of the length if that is more)
--cycle    bars after which the pattern comes again (default 4)
--dull     notes below this MIDI number (60 is C4) have no overtones above the tenth. Without it, a note at or below G2 hides everything that
           sounds with it, since its overtones lie so close together. With it, a bright low note can be taken for the end of a high one
--bend     semitones of a full pitch bend, if song.mid has one (default 12)
end        where the note has fallen 8 dB below its loudest moment and stays there for 25 ms. Measured on its overtones 1 to 6, without those
           that an overtone of another note touches, and only where it was as quiet before the note as after it
Notes of the same pitch, place and length are one row, and the middle of all repeats counts. Repeats that slide away are a row of their own.
"long" and "short" are off by more than 20 ms and by more than the originals differ from each other. A row is also off when that is so in a
quarter of its repeats, three at least: their bars are named. The last number is the length to write in the MIDI file, in sixteenths. "rings
on": it does not fall so far before the next note hides it, or within half a second after its written end.
A row is a candidate, not a fault. Look at these before the note is changed: a slow release or an echo (step_levels.py, echo_sides.py); a sound
that swells while it is held, such as two detuned voices, whose first drop is taken for the end; a high, quiet note called "short" while a
bright chord begins near its end; another note that slides onto this one (all are taken at their written pitch); a note that slides away in the
original while song.mid has no bend there, or a bend only in about the last 0.1 s, or one that comes back while the note is held
(a dip, a vibrato of a semitone up and down): the start of the slide is taken for the end. A sound that falls 8 dB by itself before the note ends
"fits" whatever its length is, and is "long" or "short" where only one of the two sounds falls so fast.
Not judged, and counted: notes that come fewer than three times; that other notes hide, also the next one of the same pitch if it begins within
0.1 s after the end; that are not heard in ours, or in fewer than two originals (check_notes.py finds missing notes); where the originals
disagree; or that the pitch bend of their track takes away from the written pitch, by half a semitone or by 10 Hz if that is less, for 0.1 s
or longer, up to 20 ms before the end: there the start of the slide can be taken for the end. A slide up to the written pitch is judged, and so
is a track bent by the same amount all the time, but at its written pitch: from about a semitone on, the answer can belong to another note of
the chord. --all lists them, and the rows that fit. Exit status: 0 no row is off, 1 at least one is, 2 no note could be judged, or the input could
not be used, also when a track in --track has a pitch bend, and its notes or bends are on more than one MIDI channel.
Assumes 4/4 and one tempo.
"""
import argparse, bisect, collections, math, statistics
from midi_notes import pitch_name, read_midi, slides_of, stop
from sound import bars_of, covers, decibel, hertz, load, must_reach, source, spread_out, tone

WINDOW, STEP, FALL, HOLD = .04, .005, 8, 5      # seconds, seconds, dB, steps
NEAR, LIMIT, REPEATS = 2 / WINDOW, 20, 3         # Hz that the window cannot tell apart, ms, notes
AFTER, MOST, EARLIER = .1, .5, .15               # seconds: after the written end no other note may start, the end is searched, a note before still rings
RINGS = math.inf

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("ours"); parser.add_argument("--track", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--original", nargs=2, action="append", required=True, metavar=("SOUND", "OTHERS")); parser.add_argument("--bars", type=bars_of)
parser.add_argument("--cycle", type=int, default=4); parser.add_argument("--dull", type=int, default=0); parser.add_argument("--bend", type=float, default=12); parser.add_argument("--all", action="store_true"); args = parser.parse_args()
if len(args.original) < 2: stop("give --original twice or more: one sound alone cannot say how far its own measure can be trusted")
if args.cycle < 1: stop("--cycle: at least 1 bar")
bends = {}; beat, tracks, names = 60 / args.bpm, read_midi(args.midi, bends), args.track.split(","); slide = slides_of(bends, names, args.bend)
def seconds(wanted):
    for name in wanted: tracks.get(name) or stop(f"no notes in {name}; tracks: {', '.join(tracks)}")
    return sorted((start * beat, size * beat, pitch, name) for name in wanted for start, size, pitch, _ in tracks[name])
def bar_of(start): return int(start / beat / 4 + 1e-6) + 1
chosen = [note for note in seconds(names) if not args.bars or bar_of(note[0]) in args.bars] or stop("no notes in --bars")
def leaves(note):
    """Does the pitch bend of its track take the note away? For AFTER seconds, up to LIMIT ms before its end (the bend may be back by then), it is further from its written
    pitch than where it came nearest to it. A slide up to that pitch is not, nor a bend too small to change the measure: under half a semitone, and
    under 10 Hz at the lowest overtone that is measured"""
    first, last = note[0] / beat + 1e-6, (note[0] + note[1] - LIMIT / 1000) / beat; low, high = slide(note[3], first, last)
    near = max(low, -high, 0) + min(.5, 12 * math.log2(1 + 10 / hertz(note[2]) / max(min(free(note, *rest)[0], default=1) for _, *rest in theirs))); low, high = slide(note[3], max(first, last - AFTER / beat), last); return low > near or high < -near
def opened(text):
    path, bar1 = source(text); sides = load(path, bar1); must_reach(sides, chosen[-1][0], path); return sides
mine, theirs = opened(args.ours), []
for text, others in args.original:
    around = sorted({note[:3] for note in seconds(names + (others.split(",") if others != "none" else []))})
    theirs.append((opened(text), around, [note[0] for note in around], max(note[1] for note in around)))

def free(note, around, begins, longest):
    """The overtones that no other note touches from the start to a little after the end, and the moment until which that is so"""
    start, size, pitch, _ = note; last, found = start + size + MOST, {}
    near = [other for other in around[bisect.bisect_left(begins, start - longest - EARLIER):bisect.bisect_right(begins, last)] if other != note[:3] and other[0] + other[1] + EARLIER > start]
    for h in range(1, 7):
        hz = hertz(pitch) * h
        until = min([last] + [at for at, _, other in near if covers(other, other, hz, NEAR) and (other >= args.dull or hz < 10.5 * hertz(other))])
        if hz < 7000 and until > start + size + AFTER: found[h] = until
    return list(found), min(found.values(), default=0)

def end_of(sides, note, overtones, until):
    """ms from the written start to the end; RINGS if there is none, None if no note is heard to begin here"""
    start, _, pitch, _ = note
    def level_at(when): return decibel(sum(10 ** (tone(side, when, WINDOW, hertz(pitch) * h) / 10) for side in sides for h in overtones))
    level = [level_at(start + k * STEP) for k in range(int((until - start - WINDOW) / STEP))]
    top = max(range(len(level)), key=level.__getitem__); line = level[top] - FALL
    if level[top] < -75 or start > .1 and level_at(start - .1) > line: return None        # what sounds here was there before the note
    for k in range(top + 1, len(level) - HOLD + 1):
        if max(level[k:k + HOLD]) < line: return ((k - (line - level[k]) / (level[k - 1] - level[k])) * STEP + WINDOW / 2) * 1000 if level[k - 1] > line else (k * STEP + WINDOW / 2) * 1000
    return RINGS

def measure(note):
    """For each original: (its end, our end on the same overtones), or None where the note cannot be heard alone"""
    pairs = []
    for sides, *rest in theirs:
        overtones, until = free(note, *rest); pair = (end_of(sides, note, overtones, until), end_of(mine, note, overtones, until)) if overtones else (None, None)
        pairs.append(None if None in pair else pair)
    return pairs

def middle(values):
    """The middle value; a note that rings on counts as longer than any other"""
    values = sorted(values); half = len(values) // 2
    return values[half] if len(values) % 2 or RINGS in values[half - 1:half + 1] else (values[half - 1] + values[half]) / 2
def words(value): return "rings on" if value == RINGS else f"{value:.0f}"
def apart(a, b): return 0 if a == b else abs(a - b)
def differs(pairs, gap):
    """1 where ours is longer than every original in this repeat, -1 where it is shorter, else 0; at least two originals must be heard"""
    far = [mine - goal if mine != goal else 0 for goal, mine in filter(None, pairs)]
    if len(far) < 2 or min(map(abs, far)) <= max(LIMIT, gap) or min(far) < 0 < max(far): return 0
    return 1 if far[0] > 0 else -1

rows = collections.defaultdict(list)
for note, pairs in zip(chosen, spread_out(measure, chosen)):
    start, size, pitch, name = note; rows[name, round(round(start / beat * 4, 1) % (args.cycle * 16), 1), pitch, round(size / beat * 4, 1), leaves(note)].append((note, pairs))
count, lines, gaps = collections.Counter(), [], []
for (name, sixteenth, pitch, size, away), repeats in sorted(rows.items(), key=lambda row: row[1][0][0]):
    n, heard = len(repeats), [[pairs[k] for _, pairs in repeats if pairs[k]] for k in range(len(theirs))]
    label = f"bar {bar_of(repeats[0][0][0]):3d} {int(sixteenth % 16 // 4) + 1}-{int(sixteenth % 4) + 1}  {name:16s} {pitch_name(pitch):4s} x{n:<3d}"
    ends = [tuple(map(middle, zip(*pairs))) for pairs in heard if len(pairs) >= REPEATS]; kind = ""
    if away: kind = "slides away"
    elif len(ends) < 2: kind = "seldom" if n < REPEATS else "hidden"
    else:
        goals, ours = zip(*ends); gap = max(apart(a, b) for a in goals for b in goals); numbers = f"original {' / '.join(map(words, goals))} ms, ours {' / '.join(dict.fromkeys(map(words, ours)))}"
        if gap < RINGS: gaps.append(gap)
        if gap > max(LIMIT, .1 * min(goals)): kind = "disagree"
    if kind:
        count[kind] += n; lines += [f"{label} not judged: {'the originals ' if kind == 'disagree' else ''}{kind}" + (f", {numbers}" if kind == "disagree" else "")] * args.all; continue
    count["judged"] += n; far = [mean - goal if mean != goal else 0 for goal, mean in ends]
    if min(map(abs, far)) <= max(LIMIT, gap) or min(far) < 0 < max(far):
        some = {way: [bar_of(note[0]) for note, pairs in repeats if differs(pairs, gap) == way] for way in (1, -1)}; way = max(some, key=lambda one: len(some[one]))
        if len(some[way]) >= max(REPEATS, n / 4): count["off"] += len(some[way]); lines.append(f"{label} {'long ' if way > 0 else 'short'}  in bars {', '.join(map(str, some[way]))}; the middle of all: {numbers}"); continue
        lines += [f"{label} fits   {numbers}"] * args.all; continue
    wish = "" if RINGS in map(abs, far) else f"; length {size:g} -> {max(.1, size - statistics.mean(far) / beat / 250):.2f}"
    count["off"] += n; lines.append(f"{label} {'long ' if far[0] > 0 else 'short'}  {numbers}{wish}")
names = {"seldom": "come fewer than three times", "hidden": "hidden by other notes, or not heard in ours or in the originals", "disagree": "where the originals disagree", "slides away": "slide away from their written pitch"}
rest = "".join(f"; {count[kind]} {text}" for kind, text in names.items() if count[kind])
if not count["judged"]: stop("no note can be judged" + rest + (". Notes at or below G2 hide everything: try --dull 60" if count["hidden"] and not args.dull and any(note[2] <= 43 for _, around, *_ in theirs for note in around) else ""))
print(*lines, sep="\n", end="\n" if lines else "")
print(f"{count['judged']} of {len(chosen)} notes judged, {count['off']} off{rest}" + (f". The originals differ by {statistics.median(gaps):.0f} ms in the middle: do not correct finer than that" if gaps else ""))
raise SystemExit(1 if count["off"] else 0)
