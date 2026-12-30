"""Is the guide of the harmony as loud as the guide of the melody? A singer cannot learn from a part that is hard to hear. Needs Python 3 and ffmpeg.

usage: harmony_level.py song.mid HARMONY=harmony.wav[@BAR1] MELODY=melody.wav[@BAR1] [MELODY2=...] --bpm 112 [--limit 2]
The first part is the harmony, all others are melodies. The name before the = is the track in the MIDI file.
@BAR1    where bar 1 begins in the file, in seconds, default 0
--limit  dB that the harmony may be louder or softer, default 2
Both sounds must hold the fader and the pan of their track, as a track bounced alone often does. All of them or none must have gone
through the output of the DAW: a track bounced alone often has not, a file exported from the whole project has. The number on the fader does not tell the
loudness: the same sound turned to one side reaches one ear only, and plays softer although the fader has not moved.
Measured while a note of the harmony and a note of the melody sound together, the power of both ears added up, high tones counted a little
more, as the ear does (the filter of LUFS). Where two melodies sound at once, the louder one counts. The answer is the middle of all notes.
A single note that is more than 6 dB away is listed with its place, as bar beat-sixteenth.
Exit status: 0 within the limit, 1 not, or a single note is more than 6 dB away, 2 the input could not be used.
It does not tell whether the two can be told apart: that is for the ear. Only for guides: in a mix of real voices the harmony is softer.
4/4 and one tempo.
"""
import argparse, statistics
from midi_notes import read_midi, stop
from sound import decibel, load, must_reach, place, power, source

FAR, ENOUGH, QUIET = 6, 5, -90                      # dB; notes; dB: nothing sounds
SKIP, SHORT = (.03, .01), .05                       # seconds left out at the start and at the end of a note; the least that is measured
EAR = "highshelf=f=1500:g=4:t=q:w=0.7,highpass=f=38"

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("parts", nargs="+", metavar="TRACK=sound.wav")
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--limit", type=float, default=2)
args = parser.parse_args()
if not args.bpm > 0 or not args.limit > 0: stop("--bpm and --limit must be above 0")
if len(args.parts) < 2: stop("give the harmony first and then at least one melody")
tracks, beat, parts = read_midi(args.midi), 60 / args.bpm, []
for item in args.parts:
    name, equal, file = item.partition("=")
    if not (equal and file): stop(f"write it as TRACK=sound.wav: {item}")
    if not tracks.get(name): stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}")
    if name in [known for known, *_ in parts]: stop(f"{name} is given twice")
    path, start = source(file); parts.append((name, path, load(path, start, EAR)))

def level(sound, start, end): return decibel(sum(power(side, start, end - start) for side in sound))
(harmony, file, sound), *melodies = parts; found, silent = [], 0
for start, length, *_ in tracks[harmony]:
    against = []
    for name, path, other in melodies:
        for first, long, *_ in tracks[name]:
            a, b = max(start, first) * beat + SKIP[0], min(start + length, first + long) * beat - SKIP[1]
            if b - a < SHORT: continue
            must_reach(sound, b, file); must_reach(other, b, path); loud = level(other, a, b)
            if loud < QUIET: stop(f"{path} is silent at {place(first * 4 + .01)}, where {name} has a note")
            against.append((loud, level(sound, a, b)))
    if against:
        loud, mine = max(against); silent += mine < QUIET; found.append((start, mine - loud))
if len(found) < ENOUGH: stop(f"only {len(found)} notes of {harmony} sound together with a melody, {ENOUGH} are needed")
if silent * 2 > len(found): stop(f"{file} is silent at {silent} of the {len(found)} notes: is it the sound of {harmony}?")
apart = [value for _, value in found]; middle = statistics.median(apart); far = [(at, value) for at, value in found if abs(value) > FAR]
print(f"{harmony} against {' and '.join(name for name, *_ in melodies)}: {middle:+.1f} dB ({min(apart):+.1f} to {max(apart):+.1f}), {len(found)} of {len(tracks[harmony])} notes sound together")
if abs(middle) > args.limit: print(f"  too {'soft' if middle < 0 else 'loud'}: move the fader of {harmony} BY {-middle:+.1f} dB, then bounce and measure again")
elif far: print(f"  {len(far)} single notes are more than {FAR} dB away: {', '.join(f'{place(at * 4 + .01)} ({value:+.0f})' for at, value in far[:12])}{' ...' if len(far) > 12 else ''}")
raise SystemExit(1 if abs(middle) > args.limit or far else 0)
