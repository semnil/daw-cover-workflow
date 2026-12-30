"""Compare the loudness of short sounds (beeps, thumps, plucks) with the unsplit original, one sound at a time. Needs Python 3 and ffmpeg.

usage: short_sounds.py song.wav[@BAR1] mix.wav[@BAR1] --midi effects.mid --track NAME --bpm 120 [--louder DB] [--limit DB]
song.wav is the ORIGINAL BEFORE IT IS SPLIT: a separation drops or weakens short sounds, so a stem would give a wrong target.
mix.wav is your whole mix, not the part alone, because everything else that sounds in the same band is in the song too.
--louder  how much quieter the trial was made on purpose; it is raised by this before comparing
--limit   largest gap that passes, default 2 dB
Notes of one pitch that follow each other at once (a fast stutter) are measured as one sound. The level is the average over
the length of the sound, in a band of about 3 semitones around its pitch. The loudest moment of each sound is not compared:
it depends on how the waves happen to meet, and it can agree while the sound as a whole is far too loud.
A sound without a pitch (noise) is compared by band_levels.py instead. A voice in the song counts too, so where someone sings
the gap tells little. Exit status: 0 every gap is within the limit, 1 at least one is not, 2 the input could not be used.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from midi_notes import WORKERS, pitch_name, read_midi, stop
from sound import SILENT, decibel, hertz, load, must_reach, power, source

WIDE, TAIL, JOIN = 2 ** (3.35 / 12), .03, .06     # half of the band as a ratio; seconds after the end; a gap this short joins notes
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("song"); parser.add_argument("mix"); parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--louder", type=float, default=0); parser.add_argument("--limit", type=float, default=2)
args = parser.parse_args(); beat = 60 / args.bpm; tracks = read_midi(args.midi); sounds = []
for start, length, pitch, _ in sorted(tracks.get(args.track) or stop(f"no notes in {args.track}; tracks: {', '.join(name for name in tracks if tracks[name])}")):
    before = next((sound for sound in reversed(sounds) if sound[2] == pitch), None)
    if before and start * beat - before[1] <= JOIN: before[1], before[3] = max(before[1], (start + length) * beat), before[3] + 1
    else: sounds.append([start * beat, (start + length) * beat, pitch, 1])

def listen(task):
    text, pitch = task; path, bar1 = source(text); low, high = hertz(pitch) / WIDE, hertz(pitch) * WIDE
    sides = load(path, bar1, f"highpass=f={low:.1f},highpass=f={low:.1f},lowpass=f={high:.1f},lowpass=f={high:.1f}")
    must_reach(sides, max(end for _, end, key, _ in sounds if key == pitch), path); return sides
tasks = [(text, pitch) for pitch in sorted({sound[2] for sound in sounds}) for text in (args.song, args.mix)]
with ThreadPoolExecutor(WORKERS) as pool: heard = dict(zip(tasks, pool.map(listen, tasks)))
far = 0; print("     time  bar            pitch  notes  length    song     mix     gap")
for start, end, pitch, count in sounds:
    one, two = (decibel(sum(power(side, start, end - start + TAIL) for side in heard[text, pitch]) / 2) for text in (args.song, args.mix)); two += args.louder
    if one < SILENT / 2 - 20: stop(f"{args.song} is silent at {start:.2f} s, check BAR1")
    gap = two - one; far += abs(gap) > args.limit; i = round(start / beat * 4)
    print(f"{start:8.2f} s  bar {i // 16 + 1:3d} {i % 16 // 4 + 1}-{i % 4 + 1}  {pitch_name(pitch):>5s}  {count:5d}  {end - start:5.2f} s {one:7.1f} {two:7.1f} {gap:+7.1f}{'*' if abs(gap) > args.limit else ''}")
print(f"{far} of {len(sounds)} sounds are more than {args.limit:g} dB apart" if far else f"all {len(sounds)} sounds within {args.limit:g} dB"); raise SystemExit(1 if far else 0)
