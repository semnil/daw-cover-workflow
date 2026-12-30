"""Does a MIDI file from the DAW hold the same notes as the files it was made from? Needs only Python 3.

usage: same_midi.py exported.mid source.mid [source.mid ...] [--without NAME,NAME]
Tracks are matched by their names; when two sources hold the same track, the last one counts. Listed: a track of the sources that is not in
the exported file (a DAW can leave out muted tracks and say nothing), one that is in no source, and notes that only one of the two has:
another pitch, or a start more than 0.03 beats away. Also the notes whose length differs by more than 0.03 beats, those whose velocity
differs, and the pitch bends that the other file does not reach within 0.03 beats (to 1/50 of a full bend). A DAW that fills a
short way (up to 0.3 beats) from one bend to the next with steps makes no difference.
--without   tracks of the sources that are left out on purpose
Exit status: 0 the same, 1 something listed, 2 the input could not be used. Assumes 4/4 for the bar numbers.
"""
import argparse, bisect
from midi_notes import pitch_name, read_midi, slides_of, stop
from sound import place

NEAR = .03              # beats
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("exported"); parser.add_argument("sources", nargs="+"); parser.add_argument("--without", default="")
args = parser.parse_args(); wanted, leave, bent = {}, set(filter(None, args.without.split(","))), {}
exported = {name: notes for name, notes in read_midi(args.exported, bent).items() if notes} or stop(f"{args.exported}: no notes")
for path in args.sources:
    moves = {}
    for name, notes in read_midi(path, moves).items():
        if notes and name in wanted: print(f"{name}: {len(wanted[name][1])} notes in {wanted[name][0]}, {len(notes)} in {path}: the last one counts")
        if notes: wanted[name] = path, notes, moves.get(name, [])
if leave - set(wanted): stop(f"--without: not in the sources: {', '.join(sorted(leave - set(wanted)))}")
listed = 0
def tell(line):
    global listed
    listed += 1; print(line)
for name in sorted(leave & set(exported)): tell(f"{name}: in the exported file, although --without names it")
for name in sorted(set(wanted) - set(exported) - leave): tell(f"{name}: NOT IN THE EXPORTED FILE ({len(wanted[name][1])} notes). Was the track muted?")
for name in sorted(set(exported) - set(wanted)): tell(f"{name}: in no source ({len(exported[name])} notes)")
def lost(moves, others, filled):
    """The bends that the other file does not reach at that time. filled: this file was written by the DAW, which can fill a short way to the next bend with steps on a straight line"""
    reach = slides_of({"": others}, [""], 1); known = sorted(others, key=lambda move: move[0]); begins = [at for at, _ in known]
    def way(at):        # a short way can be filled with steps, a long one not
        k = bisect.bisect(begins, at)
        if not filled or not 0 < k < len(known) or begins[k] - begins[k - 1] > .3: return []
        return [known[k - 1][1] + (known[k][1] - known[k - 1][1]) * (at - begins[k - 1]) / (begins[k] - begins[k - 1])]
    return [(at, value) for at, value in moves for values in [[*reach("", at - NEAR, at + NEAR), *way(at)]] if not min(values) - .02 <= value <= max(values) + .02]
for name in sorted((set(wanted) & set(exported)) - leave):
    for one, other, where in ((wanted[name][2], bent.get(name, []), "source"), (bent.get(name, []), wanted[name][2], "exported file")):
        missing = lost(one, other, where != "source")
        if missing: tell(f"{name}: {len(missing)} pitch bends only in the {where}, the first at {place(round(missing[0][0] * 4))}")
    rest, only, longer, harder = sorted(exported[name]), [], [], []
    for note in sorted(wanted[name][1]):
        twin = min((other for other in rest if other[2] == note[2] and abs(other[0] - note[0]) <= NEAR), key=lambda other: abs(other[0] - note[0]), default=None)
        if twin is None: only.append(note); continue
        rest.remove(twin)
        if abs(twin[1] - note[1]) > NEAR: longer.append(note)
        if twin[3] != note[3]: harder.append(note)
    def few(notes): return ", ".join(f"{place(round(note[0] * 4))} {pitch_name(note[2])}" for note in notes[:4]) + (f" and {len(notes) - 4} more" if len(notes) > 4 else "")
    if only: tell(f"{name}: {len(only)} notes only in the source: {few(only)}")
    if rest: tell(f"{name}: {len(rest)} notes only in the exported file: {few(rest)}")
    if longer: tell(f"{name}: {len(longer)} notes with another length: {few(longer)}")
    if harder: tell(f"{name}: {len(harder)} notes with another velocity: {few(harder)}")
print(f"{len(exported)} tracks, {sum(map(len, exported.values()))} notes in the exported file; " + (f"{listed} lines above" if listed else "the same as the sources")); raise SystemExit(1 if listed else 0)
