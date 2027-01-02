"""After another sound was put on a track: does it still play the notes as the old one did? Needs Python 3 and ffmpeg.

usage: new_sound.py song.mid TRACK=old.wav[@BAR1],new.wav[@BAR1] [TRACK=... ...] --bpm 120 [--all]
RUN THIS FIRST, before setting any fader: a comparison of loudness, whole or by bands of pitch, does not notice a bass that plays
two octaves too low or one that is gone after half a second. All parts fit in one run. TRACK is the name in the MIDI file. Only for
parts with a pitch, not for drums. old.wav is the sound that was accepted, or the separated original if there is none yet.
@BAR1     where bar 1 begins in the file, default 0; negative when the export starts later
Four questions for every part, each answered by comparing the new sound with the old one:
  octave  the lowest octave of the written pitch that is at most 6 dB below the strongest multiple: the ear takes the pitch from
          there. Patches often answer one or two octaves away from the key. A low note can lack its own tone, so that the strongest
          one is an overtone. Then the octave is the one whose overtones are there: 3 and 5 times its pitch, each 10 dB above what
          lies beside it. Only notes that sound alone for 0.2 s or more are asked for that, so a fast line can still be misread.
          When neither way finds an octave, it says so: listen to that sound
  held    notes of 0.4 s and more: does the end of the note fall 10 dB deeper, compared with its beginning? One such note in a
          whole song is listed too. A note under other notes of the same part can hide
  soft    is the loudness of soft notes against loud ones off by more than 10 dB? Some patches play every note equally loud
  slide   only for tracks with pitch bend: how many semitones the sound slides at the end of the bend (0, 2, 4, 7, 12 or 24, what
          fits best), and whether it has died before it slides. Most patches are set to 2, notes from elsewhere are often written for 12
Printed: one line for each part, then what was found. "?" is a question that the notes of this part cannot answer. Exit status: 0 the
new sounds agree, 1 something is different, 2 the input could not be used. It does not find equal notes that differ in loudness
(note_levels.py), wrong notes (check_notes.py) or a missing width (band_levels.py --side). Assumes 4/4 and one tempo.
"""
import argparse, collections, math, statistics
from midi_notes import pitch_name, read_midi, stop
from sound import SILENT, decibel, hertz, load, must_reach, place, power, source, spread_out, tone

MULTIPLES, OCTAVES, NEAR = (.25, .5, .75, 1, 1.5, 2, 3, 4), (.25, .5, 1, 2, 4), 6           # dB below the strongest multiple
UNDER, FAINT, STANDS, STEADY = (.25, .5, 1), 20, 10, .8   # octaves that can lie under the strongest multiple; dB below it; dB above the surroundings; seconds
MANY, LEAST = 24, -60                       # notes to look at for the octave; dB: quieter tones say nothing
LONG, DEEPER = .4, 10                       # seconds, dB
LEAST_LONG = .2                             # seconds: a shorter note is too blurred to tell overtones apart
SOFT, TWICE, SOME = 10, 2, 3                # dB; how much stronger the loud notes must be; how many of each are needed
RANGES, BENT, WINDOW, PLACES = (0, 2, 4, 7, 12, 24), .07, .05, 120         # semitones; part of the full bend; seconds; places to look at
CLEAR, GONE = 1.15, 30                      # how much better the best range must fit than the middle of all; dB below the start of the note

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("parts", nargs="+", metavar="TRACK=old.wav,new.wav")
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--all", action="store_true", help="list every note that dies away, not only the first four")
args = parser.parse_args(); bends = {}; tracks = read_midi(args.midi, bends); beat = 60 / args.bpm; jobs = []
for item in args.parts:
    name, equal, files = item.partition("="); old, comma, new = files.partition(",")
    if not (equal and comma and new): stop(f"write it as TRACK=old.wav,new.wav: {item}")
    if not tracks.get(name): stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}")
    jobs.append((name, source(old), source(new)))

def both(sound, at, length): return decibel(sum(power(side, at, length) for side in sound) / 2)
def tones(sound, at, length, hz): return max(tone(side, at, length, hz) for side in sound)

def lower(sound, notes):
    """The lowest octave whose 3rd and 5th overtone are there in most of the notes that sound alone, or None"""
    alone, until = [], -math.inf
    for note, after in zip(notes, notes[1:] + [(math.inf,)]):
        if note[0] >= until - .01 and after[0] >= note[0] + note[1] - .01 and note[1] * beat >= LEAST_LONG: alone.append(note)
        until = max(until, note[0] + note[1])
    votes = {one: [] for one in UNDER}
    for start, length, pitch, _ in alone[::max(1, len(alone) // MANY)][:MANY]:
        hear = lambda multiple: tones(sound, start * beat + .05, min(STEADY, length * beat - .05), hertz(pitch) * multiple)
        top = max(map(hear, (.5, 1, 1.5, 2, 3)))
        if top <= LEAST: continue
        for one in UNDER:
            stands = all(hear(one * odd) >= STANDS + max(hear(one * (odd - .5)), hear(one * (odd + .5))) for odd in (3, 5))
            votes[one].append(stands and hear(one * 3) >= top - FAINT)
    return next((one for one in UNDER if votes[one] and statistics.mean(votes[one]) > .5), None)

def octave(sound, notes):
    """The octave that is heard, 0 if the tones do not tell, None if nothing sounds"""
    longest = sorted(sorted(notes, key=lambda note: -note[1])[:max(MANY, len(notes) // 3)]); seen = collections.defaultdict(list)
    for start, length, pitch, _ in longest[::max(1, len(longest) // MANY)][:MANY]:
        levels = {multiple: tones(sound, start * beat + .02, min(.35, max(.12, length * beat)), hertz(pitch) * multiple) for multiple in MULTIPLES}
        if max(levels.values()) > LEAST:
            for multiple, value in levels.items(): seen[multiple].append(value - max(levels.values()))
    strong = next((one for one in OCTAVES if seen and statistics.median(seen[one]) >= -NEAR), None); below = lower(sound, sorted(notes))
    return min(strong, below) if strong and below else strong or below or (0 if seen else None)

def falls(sound, spans):
    return [both(sound, start + .01, length / 4 - .01) - both(sound, start + length * .75, length / 4 - .01) for start, length in spans]

def slides(sound, notes, moves):
    """(best range or None, part of the places where the sound has died)"""
    pieces, dead, fit = [], 0, {wide: 0 for wide in RANGES}
    for (begin, value), (end, _) in zip(moves, moves[1:] + [(math.inf, 0)]):
        for start, length, pitch, _ in notes:
            left, right = max(begin, start), min(end, start + length)
            if abs(value) > BENT and right > left: pieces.append(((left + right) / 2 * beat, value, pitch, start * beat))
    pieces.sort(); apart = []
    for piece in pieces:
        if not apart or piece[0] - apart[-1][0] > .02: apart.append(piece)
    apart = apart[::max(1, len(apart) // PLACES)]
    for at, value, pitch, start in apart:
        if both(sound, at - WINDOW / 2, WINDOW) < both(sound, start + .005, WINDOW) - GONE: dead += 1; continue
        found = {wide: sum(10 ** (tones(sound, at - WINDOW / 2, WINDOW, hertz(pitch + value * wide) * overtone) / 20) for overtone in (1, 2, 3, 4)) for wide in RANGES}
        middle = sum(found.values()) / len(found) or 1
        for wide in RANGES: fit[wide] += found[wide] / middle
    heard = len(apart) - dead; best = max(fit, key=fit.get)
    return (best if heard and fit[best] / heard > CLEAR else None), dead / len(apart) if apart else 0, len(apart)

def look(job):
    name, *files = job; notes, found = tracks[name], []; sounds = [load(path, bar1) for path, bar1 in files]
    for sound, (path, _) in zip(sounds, files): must_reach(sound, max(notes)[0] * beat, path)
    was, now = (octave(sound, notes) for sound in sounds)
    if was is None or now is None: found.append(f"silent: {', '.join(path for (path, _), one in zip(files, (was, now)) if one is None)}")
    elif not (was and now): found.append(f"octave: cannot be told, listen to it: {', '.join(path for (path, _), one in zip(files, (was, now)) if not one)}")
    elif was != now: found.append(f"octave: the old sound is heard at x{was:g} of the written pitch, the new one at x{now:g}. Move it by {12 * math.log2(was / now):+.0f} semitones")

    spans = sorted({(round(start * beat, 3), round(length * beat, 3)) for start, length, _, _ in notes if length * beat >= LONG})
    died = [(start, length, a, b) for (start, length), a, b in zip(spans, *(falls(sound, spans) for sound in sounds)) if b - a > DEEPER]
    for start, length, a, b in died[:None if args.all else 4]: found.append(f"held: {place(round(start / beat * 4))}, {length:.2f} s long, falls by {b:.0f} dB, before {a:.0f} dB")
    if len(died) > 4 and not args.all: found.append(f"held: and {len(died) - 4} more notes")

    starts = collections.defaultdict(list)
    for start, length, _, velocity in notes: starts[round(start, 2)].append((velocity, length * beat))
    strengths, louder = {start: max(velocity for velocity, _ in own) for start, own in starts.items()}, {}
    for start, own in starts.items():
        a, b = (both(sound, start * beat + .003, min(.15, min(length for _, length in own))) for sound in sounds)
        if a > LEAST: louder[start] = max(b, SILENT) - a
    order = sorted(louder, key=strengths.get); third = max(SOME, len(order) // 3); soft, loud = order[:third], order[-third:]
    even = None
    if len(order) >= 2 * SOME and statistics.median(map(strengths.get, loud)) >= TWICE * statistics.median(map(strengths.get, soft)):
        even = statistics.median(map(louder.get, soft)) - statistics.median(map(louder.get, loud))
        if abs(even) > SOFT: found.append(f"soft: against the loud notes the soft ones are {abs(even):.0f} dB {'louder' if even > 0 else 'quieter'} than in the old sound")

    slide = ""
    if name in bends:
        (a, lost, places), (b, gone, _) = (slides(sound, notes, bends[name]) for sound in sounds)
        if not places: slide = "-"
        elif gone > .5 and lost < .25: slide = "died"; found.append(f"slide: at {gone:.0%} of the {places} places where the pitch slides the new sound has already died, before at {lost:.0%}")
        elif not a or b is None: slide = "?"
        else:
            slide = f"{a}, {b}"
            if a != b: found.append(f"slide: the old sound slides by {a} semitones at the end of the bend, the new one by {b}")
    show = lambda one: f"x{one:g}" if one else "?"
    return name, f"{show(was)}, {show(now)}", f"{len(died)} of {len(spans)}" if spans else "-", "?" if even is None else f"{even:+.0f} dB", slide or "-", found

print(f"{'part':22s}{'octave':14s}{'held':12s}{'soft':9s}slide          (old, new)"); bad = 0
for name, *answers, found in spread_out(look, jobs):
    print(f"{name:22s}{answers[0]:14s}{answers[1]:12s}{answers[2]:9s}{answers[3]}"); bad += bool(found)
    for text in found: print(f"    {text}")
print(f"{len(jobs)} parts, {bad} do not play the notes as before"); raise SystemExit(1 if bad else 0)
