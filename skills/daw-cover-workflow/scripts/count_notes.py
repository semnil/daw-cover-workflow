"""Compare the number of melody notes with the number of sounds in the lyrics, line by line. Needs only Python 3.

usage: count_notes.py guide.mid lines.csv [--tracks NAME,NAME] [--lead BEATS] [--same BAR,BAR,...]
lines.csv has the header `bar,bars,sounds`: the first bar of a lyric line, its length in bars, and how many sounds
it has. Write numbers only, never the lyrics. Notes that start together count once, so a melody that two
singers share is not counted twice. A line starts --lead beats before its first bar, to include a pickup.
--same    first bars of lines that share one melody. Lists the places where a single line disagrees with all the
          others, also in lines whose count is right: an extra note there can hide a missing one. Repeatable.
Exit status: 0 every line matches, 1 at least one count differs or a line disagrees, 2 the input could not be used.
Assumes 4/4 and one tempo.
"""
import argparse, csv, sys
from midi_notes import pitch_name, read_midi, stop

def compare_lines(bars, melody):
    """Print the notes that only one line has and the notes that only one line lacks; return how many there are."""
    lines = {bar: {(round(start - (bar - 1) * 4, 2), pitch): (length, before) for start, length, pitch, before in melody
                   if (bar - 1) * 4 - args.lead <= start < (bar - 1) * 4 - args.lead + sizes[bar] * 4} for bar in bars}
    found = 0
    for beat, pitch in sorted({key for line in lines.values() for key in line}):
        have = [bar for bar in bars if (beat, pitch) in lines[bar]]
        odd = have if len(have) == 1 else [bar for bar in bars if bar not in have] if len(have) == len(bars) - 1 else []
        if len(odd) != 1: continue
        found += 1; where = (odd[0] - 1) * 4 + beat; text = f"bar {int(where // 4) + 1} beat {where % 4 + 1:g} {pitch_name(pitch)}"
        if odd == have:
            length, before = lines[odd[0]][beat, pitch]
            print(f"  only in line {odd[0]}: {text}, {length:.2f} beats{', same pitch as the note before' if before == pitch else ''}")
        else: print(f"  missing only in line {odd[0]}: {text}")
    return found

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("lines")
parser.add_argument("--tracks", help="track names to count, separated by commas; default: every track with notes")
parser.add_argument("--lead", type=float, default=.5)
parser.add_argument("--same", action="append", default=[], help="first bars of lines with the same melody")
args = parser.parse_args()
tracks = {name: notes for name, notes in read_midi(args.midi).items() if notes}
chosen = args.tracks.split(",") if args.tracks else list(tracks)
missing = [name for name in chosen if name not in tracks]
if missing: stop(f"no notes in {', '.join(missing)}; tracks with notes: {', '.join(tracks) or 'none'}")
starts = sorted({round(start, 2) for name in chosen for start, *_ in tracks[name]})
print("tracks counted:", ", ".join(chosen)); wrong = 0; sizes = {}
for row in csv.DictReader(open(args.lines, encoding="utf-8-sig")):
    bar, bars, sounds = int(row["bar"]), int(row["bars"]), int(row["sounds"]); sizes[bar] = bars
    first = (bar - 1) * 4 - args.lead
    notes = sum(first <= beat < first + bars * 4 for beat in starts); difference = notes - sounds; wrong += difference != 0
    print(f"bars {bar}-{bar + bars - 1}: sounds {sounds:3d}  notes {notes:3d}  {f'{difference:+d}' if difference else 'ok'}")
melody = [(start, length, pitch, line[i - 1][2] if i else None)
          for line in (tracks[name] for name in chosen) for i, (start, length, pitch, _) in enumerate(line)]
for group in args.same:
    bars = [int(bar) for bar in group.split(",")]
    if len(bars) < 2 or any(bar not in sizes for bar in bars): stop(f"--same {group}: name at least two first bars listed in {args.lines}")
    print(f"lines with the same melody: {group}"); found = compare_lines(bars, melody); wrong += found
    if not found: print("  no line stands alone")
sys.exit(1 if wrong else 0)
