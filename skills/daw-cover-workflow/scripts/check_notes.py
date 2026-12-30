"""Check the notes of a MIDI file against a sound, in both directions. Needs Python 3 and ffmpeg.

usage: check_notes.py song.mid sound.wav --bpm 120 --repeat 9-40/4 [--repeat 41-56,73-88/4 ...] | --repeat auto
                      [--bar1 SECONDS] [--late SECONDS] [--tracks NAME,NAME] [--all]
                      [--song SONG[@BAR1] --mix MIX[@BAR1] [--louder DB]]
sound.wav is the separated original (before typing notes into the DAW) or an exported part (after it).
--repeat  bars that repeat the same pattern, and the length of the pattern in bars. Give one --repeat for every part of
          the song with its own pattern, with at least three repeats. Bars outside are not checked.
          auto: for an exported part and the MIDI it was made from. The bars that have the same notes in this MIDI are found
          and used, and the bars left out are printed. Groups that fit another part of the song, or another track, give hundreds
          of notes "missing". Never auto for a sound that the notes are still being compared with: it would believe the MIDI
--bar1    where bar 1 begins in the sound
--late    how much later than the bar lines the notes lie: a MIDI converted from a sound that was not aligned is late too
--tracks  the tracks to be heard in the sound, default all
--song, --mix  the song before it was split, best without voice, and all of your parts together (mix_parts.py). Every "missing always"
          is then measured in both, at its pitch, where it starts. "NOT IN YOUR MIX, or too weak": the song is at least 6 dB louder.
          "your mix has it": another part of yours sounds there, and the split left it in this stem. The exit status stays the same
          BAR1 is where bar 1 begins in that file; left out, it is --bar1 for the song, because the stem was split from it, and 0 for the mix
--louder  how much quieter your mix was made on purpose; it is raised by this before comparing with the song
Each note is compared with the same place in the other repeats, on the left and on the right separately, so overtones
and other instruments that sound every time do not matter. Listed:
  missing once    the sound is like the repeats that have this note, or a sound stands out where no repeat has a note
  extra once      the sound is like the repeats without this note, or much quieter than in the other repeats; in a part
                  with one note at a time also a very short note on the way from a lower to a higher one, or back
  missing always  a pitch starts here in most repeats, and no note, overtone or decay in the MIDI explains it
  extra always    a note is in every repeat, but its pitch is never heard. Below A3, and next to a sounding semitone, the
                  pitches run together: there a note that is wrong in every repeat is found only if nothing sounds at all
  silent          nothing at all is heard at this note
  overtone?       only with --song and --mix: like "missing always", but at a pitch that could be an overtone of a note you have. Mostly
                  your sound is duller there; the furthest from the song can be a note. Not trouble, listed only with --all
  cannot tell     the repeats differ in the MIDI but not enough in the sound, or the same pitch still rings from just
                  before in this repeat only; not counted as trouble, and listed only with --all
Exit status: 0 no trouble, 1 trouble, 2 the input could not be used. A note listed as extra can also be a
hole in the separation: measure the same place in another separation and in the unsplit song before deleting it.
Assumes 4/4, one tempo, and notes on the sixteenth grid. A part that is late as a whole by less than a sixteenth, or
by a whole pattern, passes: note_times.py and check_export.py find those.
"""
import argparse, collections, statistics
from midi_notes import pitch_name, read_midi, stop
from sound import APART, FAINT, NEAR, RISE, SILENT, hertz, load, must_reach, odd_ones, patterns, report, source, spread_out, tone

OVERTONES = (0, 12, 19, 24, 28, 31, 34, 36)
SHORT = .9     # sixteenths: a shorter note between a lower and a higher one is a piece of a slide, if the sound does not decide
DEAD = 35      # dB below the middle of all notes: nothing sounds
LACKS = 6      # dB below the song: not in your mix, or too weak. A sound that is there can be this far below as well, above all in a guitar or an echo:
               # this names candidates, not proofs
FAR = 6        # dB: a side this far below the louder one does not count
BLUR = 13      # Hz: tones closer than this run together in one window, so low pitches are judged with their neighbours

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("sound"); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--repeat", action="append", required=True); parser.add_argument("--bar1", type=float, default=0)
parser.add_argument("--late", type=float, default=0)
parser.add_argument("--tracks", type=lambda text: text.split(",")); parser.add_argument("--all", action="store_true")
parser.add_argument("--song"); parser.add_argument("--mix"); parser.add_argument("--louder", type=float, default=0)
args = parser.parse_args()
if bool(args.song) != bool(args.mix): stop("--song and --mix belong together")
if not abs(args.louder) < 100: stop("--louder must be less than 100 dB")
tracks = read_midi(args.midi)
for name in args.tracks or (): tracks.get(name) or stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}")
notes = [note for name in args.tracks or tracks for note in tracks[name]]
if not notes: stop(f"{args.midi}: no notes")
notes = [(start - args.late * args.bpm / 60, length, pitch) for start, length, pitch, _ in notes]
starts, sounding = {(round(start * 4), pitch) for start, _, pitch in notes}, collections.defaultdict(set)
for start, length, pitch in notes:
    for i in range(round(start * 4) - 1, round((start + length) * 4) + 2): sounding[i].add(pitch)
low, high = max(21, min(pitch for _, pitch in starts) - 2), min(109, max(pitch for _, pitch in starts) + 25)
cell, sound = 15 / args.bpm, load(args.sound, args.bar1)

def same_bars():
    """The repeats that the MIDI itself has: [[sixteenths of each repeat], ...], blocks of 4 bars first, then of 2 and of 1"""
    bars, found = collections.defaultdict(set), []
    for i, pitch in starts: bars[i // 16].add((i % 16, pitch))
    left = set(bars)
    for size in (4, 2, 1):
        alike = collections.defaultdict(list)
        for first in range(0, max(bars) + 1, size):
            block = range(first, first + size)
            if any(bar in left for bar in block) and all(bar in left or bar not in bars for bar in block): alike[tuple(frozenset(bars.get(bar, ())) for bar in block)].append(block)
        for blocks in alike.values():
            if len(blocks) < 3: continue
            found.append([[bar * 16 + i for bar in block for i in range(16)] for block in blocks]); left -= {bar for block in blocks for bar in block}
            print(f"same notes in {len(blocks)} times {size} bars: from bar {', '.join(str(block[0] + 1) for block in blocks)}")
    if left: print(f"not checked, their notes do not come back 3 times: bars {', '.join(str(bar + 1) for bar in sorted(left))}")
    return found or stop("no bars with the same notes at least three times in this MIDI")

if "auto" in args.repeat and len(args.repeat) > 1: stop("--repeat auto stands alone")
groups = same_bars() if args.repeat == ["auto"] else [patterns(text) for text in args.repeat]
for text, repeats in zip(args.repeat, groups if args.repeat != ["auto"] else ()):
    places = [sum((i, pitch) in starts for i in cells) for cells in zip(*repeats) for pitch in range(low, high + 1)]; used = [count for count in places if count]
    if used and sum(count < len(repeats) for count in used) * 2 > len(used):
        print(f"--repeat {text}: more than half of the notes are not in every repeat of the MIDI. If the sound was exported from this MIDI, use --repeat auto")

def measure(i):
    """For every pitch: level left and right, then rise left and right."""
    row = []
    for pitch in range(low, high + 1):
        length = cell * (1 if pitch >= 64 else 1.28)
        after, before = ([tone(side, i * cell + offset, length, hertz(pitch)) for side in sound] for offset in (.004, -length - .002))
        row.append((*after, after[0] - before[0], after[1] - before[1]))
    return row

wanted = sorted({i for repeats in groups for repeat in repeats for i in repeat}); inside = [(i, pitch) for i, pitch in starts if i in set(wanted)]
if not inside: stop("no notes in the bars of --repeat")
must_reach(sound, max(inside)[0] * cell, args.sound)
for name in args.tracks or [name for name in tracks if tracks[name]]:
    if not {round((note[0] - args.late * args.bpm / 60) * 4) for note in tracks[name]} & set(wanted):
        stop(f"{name}: no notes in the bars of --repeat") if args.tracks else print(f"not checked, no notes in these bars: {name}")
table = dict(zip(wanted, spread_out(measure, wanted)))
level = lambda i, pitch: max(table[i][pitch - low][:2])
usual = statistics.median(level(i, pitch) for i, pitch in inside)
if usual <= SILENT / 2: stop(f"{args.sound}: silent at the notes: check --bar1, --tracks, and whether all pitches are shifted")

def blur(pitch): return int(BLUR / (hertz(pitch + 1) - hertz(pitch)))
def peak(i, pitch): return level(i, pitch) >= max(level(i, near) for near in (pitch - 1, pitch + 1))
def heard(i, pitch): return peak(i, pitch) and level(i, pitch) > usual - FAINT
def explained(i, pitch):
    wide = blur(pitch); return any(abs(pitch - overtone - own) <= wide for own in sounding[i] for overtone in OVERTONES)
line = sorted(notes); melody = all(one[0] < two[0] for one, two in zip(line, line[1:]))      # one note at a time
slides = {(round(own[0] * 4), own[2]): (before[2], after[2]) for before, own, after in zip(line, line[1:], line[2:])
          if own[1] * 4 < SHORT and min(before[2], after[2]) < own[2] < max(before[2], after[2])} if melody else {}
def ringing(i, pitch): return any((i - step, pitch) in starts for step in (1, 2, 3))
def begins(i, pitch):
    here = table[i][pitch - low]
    return level(i, pitch) > usual - NEAR and any(here[side] > level(i, pitch) - 6 and here[side + 2] > RISE for side in (0, 1)) and peak(i, pitch)

both = [load(*source(args.song, args.bar1)), load(*source(args.mix))] if args.song else []
for path, whole in zip((args.song, args.mix), both): must_reach(whole, max(inside)[0] * cell, path)
def leaked(places, pitch):
    """Is this pitch in my mix as loud as in the song? The middle of all places where it starts; a side where the song is weak does not count."""
    if not both: return ""
    length = cell * (1 if pitch >= 64 else 1.28); sides = []
    for side in (0, 1):
        song, mix = ([tone(whole[side], i * cell + .004, length, hertz(pitch)) for i in places] for whole in both)
        sides.append((statistics.median(song), statistics.median(a - b - args.louder for a, b in zip(song, mix))))
    gap, side = max((gap, side) for side, (loud, gap) in enumerate(sides) if loud > max(sides)[0] - FAR)
    return f"; the song is {gap:.0f} dB louder than your mix on the {('left', 'right')[side]}: NOT IN YOUR MIX, or too weak" if gap >= LACKS else f"; your mix has it ({round(-gap):+d} dB)"

trouble = []; dead = {(i, pitch) for i, pitch in inside if level(i, pitch) < usual - DEAD}
def add(kind, i, pitch, why):
    if (i, pitch) not in dead: trouble.append((i, pitch_name(pitch), kind, why))
for repeats in groups:
    for cells in zip(*repeats):
        for pitch in range(low + 1, high):
            has = [(i, pitch) in starts for i in cells]; count = sum(has)
            if 0 < count < len(cells):
                rings = [ringing(i, pitch) for i in cells]; mostly = 2 * sum(rings) > len(cells)
                for k, kind in odd_ones(has, zip(*(table[i][pitch - low] for i in cells))):
                    if rings[k] != mostly: kind = "cannot tell"
                    slide = kind == "cannot tell" and slides.get((cells[k], pitch))
                    if slide: add("extra once", cells[k], pitch, f"a short piece of the slide from {pitch_name(slide[0])} to {pitch_name(slide[1])}")
                    else: add(kind, cells[k], pitch, f"in {count} of {len(cells)} repeats of the MIDI")
            elif count:
                levels = [level(i, pitch) for i in cells]; middle = statistics.median(levels)
                for i, value in zip(cells, levels):
                    if value < middle - APART and not heard(i, pitch): add("extra once", i, pitch, f"{middle - value:.0f} dB quieter than in the other repeats")
                if not blur(pitch) and not {pitch - 1, pitch + 1} & sounding[cells[0]] and sum(heard(i, pitch) for i in cells) * 4 < len(cells):
                    add("extra always", cells[0], pitch, f"heard in fewer than a quarter of {len(cells)} repeats")
            else:
                new = [i for i in cells if begins(i, pitch) and not explained(i, pitch)]
                if len(new) * 2 > len(cells): add("missing always", cells[0], pitch, f"starts in {len(new)} of {len(cells)} repeats" + leaked(new, pitch)); continue
                covered = [i for i in cells if begins(i, pitch)]
                if len(covered) * 2 > len(cells) and "NOT IN" in leaked(covered, pitch): add("overtone?", cells[0], pitch, f"starts in {len(covered)} of {len(cells)} repeats" + leaked(covered, pitch))
                middle = statistics.median(level(i, pitch) for i in cells)
                for i in new:
                    if level(i, pitch) > middle + APART: add("missing once", i, pitch, f"{level(i, pitch) - middle:.0f} dB louder than in the other repeats")

trouble += [(i, pitch_name(pitch), "silent", f"{usual - level(i, pitch):.0f} dB below the usual note") for i, pitch in dead]
raise SystemExit(report(trouble, len(inside), len(starts), args.all))
