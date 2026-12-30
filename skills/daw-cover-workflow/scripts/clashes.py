"""Before anybody listens: which notes do not fit the key, or rub against what sounds at the same time? Needs Python 3.

usage: clashes.py song.mid [more.mid ...] --check HARMONY,GUIDE-A --key Am [--skip 'kick,snare,hat,perc*,fx-*']
                  [--voices GUIDE-A,GUIDE-B] [--bars 9-40] [--all]
--check   the tracks whose notes are looked at, one or more; a * at the end stands for the rest of the name: put quotes around it
--key     the key: C, F#, Bb for major, Cm, F#m, Bbm for natural minor
--skip    tracks that have no pitch (drums, noises) and tracks that are not used now, such as the version before this one.
          Every other track of the files counts as what sounds at the same time
--voices  melodies that a checked track is sung together with. Against these a whole tone and a tritone inside one octave count too
--bars    look only at the notes that begin in these bars, for a song that changes its key: one run for each key
--all     also list the notes that only leave the key
A note rubs when a semitone away from it, in any octave, something sounds for a sixteenth or for half of the note, and nothing else plays the
note itself that long: a note that the chord holds as well, such as D in E flat major 7, belongs to the chord. All other tracks count as one:
a short chord, its tail and its echo hold a pitch together, although none of them does alone.
Every line: the note, whether it is in the key, what it rubs against, and the places as bar:sixteenth (from 0). Begin with NOT in the key:
those are listed first. A chord that is written on several tracks is listed as well where one track has the seventh and another the root.
The original can be sung or played that way, so measure it at each place that is listed. What to do with each kind of line is in SKILL.md.
Exit status: 0 nothing rubs, 1 at least one place rubs, 2 the input could not be used. Notes that only leave the key do not change it.
Limits: 4/4. The notes of one track are not compared with each other. Slides with the pitch bend are taken at the written
pitch. Written notes only: it does not hear wrong octaves, overtones of a sound, or how loud the two are. For those there are
new_sound.py and the ear.
"""
import argparse, fnmatch
from collections import defaultdict
from midi_notes import pitch_name, read_midi, stop
from sound import bars_of

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi", nargs="+"); parser.add_argument("--check", required=True); parser.add_argument("--key", required=True)
parser.add_argument("--skip", default=""); parser.add_argument("--voices", default=""); parser.add_argument("--bars", type=bars_of); parser.add_argument("--all", action="store_true")
args = parser.parse_args()
tracks = {}
for path in args.midi:
    for name, notes in read_midi(path).items():
        if not notes: continue
        if name in tracks and tracks[name] != notes: stop(f"{name}: in two of the files, with different notes. Rename one or leave one file out")
        tracks[name] = notes

def chosen(text, option):
    found = []
    for pattern in filter(None, (one.strip() for one in text.split(","))):
        names = [name for name in tracks if fnmatch.fnmatchcase(name, pattern)]
        if not names: stop(f"{option} {pattern}: no such track with notes. There are: {', '.join(tracks)}")
        found += [name for name in names if name not in found]
    return found
checked, skipped, voices = chosen(args.check, "--check"), chosen(args.skip, "--skip"), chosen(args.voices, "--voices")
if not checked: stop("--check names no track")
if set(checked) & set(skipped): stop(f"both checked and skipped: {', '.join(set(checked) & set(skipped))}")
minor = args.key.endswith("m"); root = args.key[:-1] if minor else args.key
if not root or root[0] not in "CDEFGAB" or root[1:] not in ("", "#", "b"): stop(f"--key {args.key}: write C, F#, Bb, Cm, F#m, Bbm")
tonic = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[root[0]] + {"": 0, "#": 1, "b": -1}[root[1:]]
scale = {(tonic + step) % 12 for step in ((0, 2, 3, 5, 7, 8, 10) if minor else (0, 2, 4, 5, 7, 9, 11))}
others = {name: notes for name, notes in tracks.items() if name not in skipped}
if len(others) < 2: stop("nothing sounds together with the checked track: is everything skipped?")

def together(note, name):
    """[(pitch, from, to)] of a track while this note sounds"""
    begin, end = note[0], note[0] + note[1]
    return [(pitch, max(begin, start), min(end, start + long)) for start, long, pitch, _ in others[name] if min(end, start + long) - max(begin, start) > 1e-6]

def covered(spans):
    """Beats that the spans cover, overlaps counted once"""
    total, reached = 0.0, float("-inf")
    for start, end in sorted(spans): total += max(0.0, end - max(start, reached)); reached = max(reached, end)
    return total

rubbing = 0
for track in checked:
    places, leaving, silent, looked = defaultdict(list), defaultdict(list), 0, 0
    for note in tracks[track]:
        length, pitch = note[1:3]; bar, sixteenth = divmod(round(note[0] * 4, 2), 16); at = f"{int(bar) + 1}:{round(sixteenth, 2):g}"
        if args.bars and bar + 1 not in args.bars: continue
        looked += 1
        enough = min(.2, length / 2)                                  # a sixteenth is .25 beats, a short chord is written a little shorter
        held, players, against, alone = defaultdict(list), defaultdict(list), set(), True
        for name in others:
            if name == track: continue
            for other, start, end in together(note, name):
                alone = False
                if name not in voices: held[other % 12].append((start, end)); players[other % 12] += [name] if name not in players[other % 12] else []
                elif end - start >= enough:
                    gap = abs(pitch - other)
                    if min(gap % 12, -gap % 12) == 1 or gap in (2, 6): against.add(f"{pitch_name(other)} of {name}, {'a whole tone' if gap == 2 else 'a tritone' if gap == 6 else 'a semitone'}")
        silent += alone
        if covered(held[pitch % 12]) < enough:
            for near in ((pitch + 1) % 12, (pitch - 1) % 12):
                who = players[near]
                if covered(held[near]) >= enough: against.add(f"{pitch_name(near)[:-2]} of {', '.join(who[:3])}{f' and {len(who) - 3} more' if len(who) > 3 else ''}")
        inside = pitch % 12 in scale
        if against: places[pitch_name(pitch), "in the key" if inside else "NOT in the key", "; ".join(sorted(against))].append(at)
        elif not inside: leaving[pitch_name(pitch)].append(at)
    if not looked: stop(f"{track}: no notes in --bars")
    count = sum(map(len, places.values())); rubbing += count
    print(f"{track}: {looked} notes, {count} rub, {sum(map(len, leaving.values()))} more leave the key {args.key}" + (f", {silent} with nothing else sounding" if silent else ""))
    for (name, inside, against), where in sorted(places.items(), key=lambda one: one[0][1] != "NOT in the key"): print(f"  {name:4s} {inside:14s} against {against}   at {' '.join(where)}")
    if args.all:
        for name, where in leaving.items(): print(f"  {name:4s} only leaves the key   at {' '.join(where)}")
raise SystemExit(1 if rubbing else 0)
