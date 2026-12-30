"""Is one drum louder or quieter than in the original? Measured right after each of its hits. Needs Python 3 and ffmpeg.

usage: hit_balance.py original.wav[@BAR1] mix.wav[@BAR1] --part part.wav[@BAR1][=DB] --midi song.mid --track NAME --bpm 120
                      [--bars 9-72] [--louder DB]
Averages over several seconds (band_levels.py) hide this: a kick that is clearly too strong for the ear can be within 1 dB there.
original.wav is the song without the voice, mix.wav all of our parts together. BAR1 is where bar 1 begins in that file, in seconds.
--part    the same part alone, with the gain it has in mix.wav (=-2). It only tells which sounds after a hit belong to the
          part, so for a panned part a rough value is enough
--louder  how much quieter mix.wav was made on purpose; it is raised by this before comparing
For every band and the times 0-15 ms (the attack) and 15-80 ms (the body) after a hit: mix minus original in dB, the middle of all
hits. Numbers in brackets are not counted, because the part makes less than half of the sound there. "*" marks more than 3 dB:
the sound itself differs there, which a fader cannot mend. This alone is no finding.
Findings: a counted number is more than 9 dB away from 0 (the drum is missing, or it is another sound), or else the middle of
all counted numbers is more than 2.5 dB away from 0. The second line lies between
a mix that was turned down for its kick and the mix that was accepted, in one song.
It is no aim: do not move faders to get closer to 0. Decays, notes that begin softly, and parts with fewer than 8 hits
cannot be judged with this.
Exit status: 0 within the line, 1 louder or quieter, 2 the input could not be used or the part cannot be told from the rest.
"""
import argparse, statistics
from concurrent.futures import ThreadPoolExecutor
from midi_notes import WORKERS, read_midi, stop
from sound import bars_of, decibel, load, must_reach, power, source

BANDS = (30, 60), (60, 120), (120, 250), (250, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, 16000)   # Hz
TIMES = (0, .015), (.015, .080)                                    # seconds after the hit
RATE, HALF, LINE, FAR, GONE, FEW, SILENCE = 48000, -3, 2.5, 3, 9, 8, -80    # RATE in Hz, FEW in hits, the others in dB

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("mix"); parser.add_argument("--part", required=True)
parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--bars", type=bars_of); parser.add_argument("--louder", type=float, default=0)
args = parser.parse_args(); beat, tracks = 60 / args.bpm, read_midi(args.midi)
if not tracks.get(args.track): stop(f"no notes in {args.track}; tracks: {', '.join(name for name in tracks if tracks[name])}")
hits = sorted({round(note[0], 3) for note in tracks[args.track] if not args.bars or int(note[0] // 4) + 1 in args.bars})
if len(hits) < FEW: stop(f"{args.track}: {len(hits)} hits here, at least {FEW} are needed")
part, _, gain = args.part.partition("="); gain = float(gain or 0); files = args.original, args.mix, part

def measure(task):
    """For both TIMES: the level in this band after every hit"""
    text, (low, high) = task; path, start = source(text)
    sound = load(path, start, f"highpass=f={low},highpass=f={low},lowpass=f={high},lowpass=f={high}", RATE); must_reach(sound, hits[-1] * beat + TIMES[-1][1], text, RATE)
    return [[decibel(sum(power(side, hit * beat + first, last - first, RATE) for side in sound) / 2) for hit in hits] for first, last in TIMES]

with ThreadPoolExecutor(WORKERS) as pool: levels = list(pool.map(measure, [(text, band) for band in BANDS for text in files]))
for number, text in enumerate(files):
    if max(statistics.median(level) for one in levels[number::3] for level in one) < SILENCE: stop(f"{text}: silent at the hits of {args.track}, check BAR1")
counted = []; print(f"{args.track}, {len(hits)} hits, mix minus original in dB\n{'Hz':>12s}" + "".join(f"{f'{first * 1000:.0f}-{last * 1000:.0f} ms':>12s}" for first, last in TIMES))
for number, (low, high) in enumerate(BANDS):
    cells = []
    for song, mix, own in zip(*levels[3 * number:3 * number + 3]):
        gap = statistics.median(two + args.louder - one for one, two in zip(song, mix))
        if statistics.median(alone + gain - two for two, alone in zip(mix, own)) < HALF: cells.append(f"({gap:+.1f}) ")
        else: counted.append(gap); cells.append(f"{gap:+.1f}{'*' if abs(gap) > FAR else ' '} ")
    print(f"{f'{low}-{high}':>12s}" + "".join(f"{cell:>12s}" for cell in cells))
if not counted: stop(f"cannot tell: other parts are louder than {args.track} everywhere. Is its gain or BAR1 right?")
worst = max(counted, key=abs)
if abs(worst) > GONE:
    print(f"{args.track}: one part of its sound is {worst:+.1f} dB off. Is it there, and is it the right sound? The fader cannot mend this"); raise SystemExit(1)
middle = statistics.median(counted); wrong = abs(middle) > LINE
print(f"{args.track} is {abs(middle):.1f} dB {'louder' if middle > 0 else 'quieter'} than in the original" + (f": try its fader {abs(middle):.0f} dB {'lower' if middle > 0 else 'higher'}, once, and listen" if wrong else ", within the line"))
raise SystemExit(1 if wrong else 0)
