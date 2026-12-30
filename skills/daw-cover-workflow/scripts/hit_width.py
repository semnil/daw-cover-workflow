"""Is a drum as wide as in the original? Left against right, measured right after each of its hits. Needs Python 3 and ffmpeg.

usage: hit_width.py song.mid original-drums.wav[@BAR1] mine.wav[@BAR1] --track NAME [--pitch 42] --with kick,snare|none --bpm 120
                    [--bars 9-72] [--limit DB]
Averages over whole bars (band_levels.py --side) can hide this: a hi-hat can be right there, and far too wide in the moment of the hit.
original-drums.wav holds the drums of the original. The song itself can be given too, but everything else that sounds changes the width: wide
instruments make the drum look wider, a voice or bass in the middle makes it look narrower.
mine.wav is the drum alone. BAR1 is where bar 1 begins in that file, in seconds.
--pitch   which sound of the track; needed when the track holds more than one. The others are treated like the drums in --with
--with    the other drums that sound in original-drums.wav, all of them. A hit is left out when one of them begins less than 0.06 s before
          or less than 0.05 s after it
Width: the level of the difference of left and right minus that of their sum, in dB, from 0 to 50 ms after the hit; the middle of all
hits. 0 is very wide; -30, the lowest number given, is the middle. "cleaned": the original without what was sounding right before the hit,
such as the end of a crash; mine is compared with the nearer of the two.
In brackets, not counted: bands where the original gets less than 6 dB louder with the hit, where mine is 14 dB or more below its loudest band
(there a hi-hat is hidden under the ends of the other drums), or where mine lies between the two numbers of the original, far from both.
Finding: a band that counts differs by more than --limit (5 dB). Two bands or more are needed to say anything.
A drum that leans to one side counts as wide too: 6 dB quieter on one side gives about -10, only on one side gives 0. Left and right swapped
is not noticed. So look at "left minus right" of check_hits.py before the width is changed.
Exit status: 0 as wide, 1 wider or narrower, 2 the input could not be used or fewer than two bands can be judged."""
import argparse, statistics
from concurrent.futures import ThreadPoolExecutor
from midi_notes import WORKERS, read_midi, stop
from sound import bars_of, decibel, load, must_reach, power, source

BANDS = (250, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, 16000)      # Hz
HALVES = "aformat=channel_layouts=stereo,pan=stereo|c0=.5*c0+.5*c1|c1=.5*c0-.5*c1"     # the sum and the difference of left and right
RATE, SPAN, BEFORE, CLEAR = 48000, .05, .02, .06        # Hz, seconds measured after a hit, seconds just before it, seconds free of other drums
RISE, FAR_BELOW, FEW, NARROW = 6, 14, 8, -30             # dB, dB, hits, dB: narrower than this sounds like the middle

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("original"); parser.add_argument("mine"); parser.add_argument("--track", required=True)
parser.add_argument("--pitch", type=int); parser.add_argument("--with", dest="others", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--bars", type=bars_of); parser.add_argument("--limit", type=float, default=5)
args = parser.parse_args(); beat, tracks = 60 / args.bpm, read_midi(args.midi)
others = [] if args.others == "none" else args.others.split(",")
for name in [args.track, *others]:
    if not tracks.get(name): stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}")
kinds = [note[2] for note in tracks[args.track]]
if args.pitch is None and len(set(kinds)) > 1: stop(f"{args.track} holds several sounds, give --pitch: " + ", ".join(f"{pitch} ({kinds.count(pitch)} hits)" for pitch in sorted(set(kinds))))
noise = [note[0] * beat for name in others for note in tracks[name]] + [note[0] * beat for note in tracks[args.track] if args.pitch and note[2] != args.pitch]
mine = sorted({round(note[0] * beat, 4) for note in tracks[args.track] if (not args.pitch or note[2] == args.pitch) and (not args.bars or int(note[0] // 4) + 1 in args.bars)})
hits = [hit for hit in mine if not any(-CLEAR < other - hit < SPAN for other in noise)]
if len(hits) < FEW: stop(f"{args.track}: {len(hits)} of {len(mine)} hits sound without another drum, at least {FEW} are needed")

def measure(task):
    """(width, width without what sounded before the hit, level, rise) in dB in this band of this file, each the middle of all hits"""
    text, (low, high) = task; path, start = source(text)
    middle, side = load(path, start, f"{HALVES},highpass=f={low},highpass=f={low},lowpass=f={high},lowpass=f={high}", RATE); found = []
    must_reach((middle, side), hits[-1] + SPAN, text, RATE)
    for hit in hits:
        m, s = power(middle, hit, SPAN, RATE), power(side, hit, SPAN, RATE); early = max(0, hit - BEFORE - .004)
        m0, s0 = power(middle, early, BEFORE, RATE), power(side, early, BEFORE, RATE)
        found.append((max(NARROW, decibel(s) - decibel(m)), max(NARROW, decibel(s - s0) - decibel(m - m0)), decibel(m + s), decibel(m + s) - decibel(m0 + s0)))
    return [statistics.median(one) for one in zip(*found)]

tasks = [(text, band) for text in (args.original, args.mine) for band in BANDS]
with ThreadPoolExecutor(WORKERS) as pool: results = list(pool.map(measure, tasks))
theirs, ours = results[:len(BANDS)], results[len(BANDS):]; loudest = max(one[2] for one in ours); wrong = []; counted = 0
if loudest < -80: stop(f"{args.mine}: silent at the hits of {args.track}, check BAR1")
if max(one[3] for one in ours) < RISE: stop(f"{args.mine}: does not get louder at the hits of {args.track}, check BAR1")
print(f"{args.track}{f' {args.pitch}' if args.pitch else ''}: {len(hits)} of {len(mine)} hits sound alone. Width in dB\n{'Hz':>12s}{'original':>10s}{'cleaned':>9s}{'mine':>8s}{'mine is':>10s}")
for band, (width, clean, _, rise), (own, _, level, _) in zip(BANDS, theirs, ours):
    gap = min(own - width, own - clean, key=abs); between = min(width, clean) < own < max(width, clean) and abs(gap) > args.limit
    counts = rise >= RISE and level > loudest - FAR_BELOW and not between; counted += counts; off = counts and abs(gap) > args.limit
    if off: wrong.append(gap)
    print(f"{f'{band[0]}-{band[1]}':>12s}{width:10.1f}{clean:9.1f}{own:8.1f}" + (f"{gap:+10.1f}{' *' if off else ''}" if counts else f"{f'({gap:+.1f})':>11s}"))
if counted < 2: stop("cannot tell: fewer than two bands where the drum stands out in the original and is strong in mine")
if wrong: print(f"{args.track} is {'wider' if statistics.median(wrong) > 0 else 'narrower'} than in the original in {len(wrong)} of {counted} bands"); raise SystemExit(1)
print(f"{args.track} is as wide as in the original, within {args.limit:g} dB in {counted} bands")
