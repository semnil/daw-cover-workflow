"""Is the very first moment of a drum sharper than in the original? Needs Python 3 and ffmpeg. About 3 seconds.

usage: hit_start.py original.wav[@BAR1] mix.wav[@BAR1] --midi song.mid --track NAME --bpm 120 [--others NAME,NAME*]
                    [--bars 9-40 --bars 41-72] [--louder DB]
hit_balance.py takes the first 15 ms of a hit as one value. A peak of 1 or 2 ms is lost in it: a kick whose attack was clearly
too strong for the ear can be within 0.1 dB there. This script lays all hits of the drum on top of each other by their written times, so that the other
instruments, which differ from hit to hit, grow weak, and compares the 5 ms after the sound begins.
original.wav is the song without the voice, mix.wav all of our parts together. BAR1 is where bar 1 begins in that file, in seconds.
--others  the other drums. Hits that one of them joins (up to 20 ms earlier or 30 ms later) are left out: a hi-hat always played with the
          kick would stay in the mean. A hit on the very first beat of bar 1 is left out too
--bars    give it once for each section whose kick may sound different; each one is judged alone
--louder  raise mix.wav by this. Left out, both files are brought to the same loudness (LUFS), measured over what both of them hold
Printed for each section, mix minus original in dB: five bands, everything above 300 Hz, and the highest point above 300 Hz.
Finding: the highest point is more than 2.75 dB above the original. The line lies between a kick that was too strong
for the ear (3.7 or more) and the same kick after one band was lowered, which was accepted (1.8 or less), in one song. Less than in the
original is never a finding. Which band to lower is the one that stands out in the table. What is lowered here is lowered where other drums
join in, too. Neither this script nor hit_balance.py, which averages all hits, shows a hit that became too weak there: listen to it in the song.
Made for drums that sound the same at every hit and begin at their written times, to within 0.05 ms: --bpm has to be exact. A snare made of new
noise at each hit, a hi-hat or a track with several pitches cannot be judged, nor can a section with fewer than 5 hits alone.
"cannot tell": with 5 to 11 hits the value can be 2 dB off, so one that lies that near to the line decides nothing. Take the
longest section with the same kick.
Exit status: 0 not sharper, 1 sharper, 2 the input could not be used, or a section cannot be judged or told; the others are still printed.
"""
import argparse, array, bisect, fnmatch, math, re, subprocess
from midi_notes import read_midi, stop
from sound import bars_of, decibel, load, must_reach, one_channel, source

RATE, LOW = 48000, 300                                          # Hz
BANDS = (300, 600), (600, 1200), (1200, 2400), (2400, 4800), (4800, 9600), (LOW, 16000)
BEFORE, LENGTH, FIRST = .010, .030, .005                        # seconds: kept before the written time, kept in all, compared
EARLIER, LATER, LINE = .020, .030, 2.75                         # seconds, seconds, dB
FEW, SURE, DOUBT = 5, 12, 2                                     # hits, hits, dB: with fewer than SURE hits the value can be DOUBT off
CLEAR, LOST = 10, 1.7                                           # dB: above the moment before the hit, lost when the hits are laid on top of each other

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("mix"); parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--others", default=""); parser.add_argument("--bars", action="append")
parser.add_argument("--louder", type=float)
args = parser.parse_args(); beat, tracks = 60 / args.bpm, read_midi(args.midi)
if not tracks.get(args.track): stop(f"no notes in {args.track}; tracks: {', '.join(name for name in tracks if tracks[name])}")
wishes = [wish for wish in args.others.split(",") if wish]
unknown = [wish for wish in wishes if not any(fnmatch.fnmatchcase(name, wish) for name in tracks)]
if unknown: stop(f"--others: no track called {', '.join(unknown)}")
joined = sorted(note[0] * beat for name in tracks if name != args.track and any(fnmatch.fnmatchcase(name, wish) for wish in wishes) for note in tracks[name])
hits = sorted({note[0] for note in tracks[args.track]})         # not rounded: 1/3 of a beat would begin 0.17 ms off at 120 BPM

def alone(at):
    first = bisect.bisect_left(joined, at - EARLIER); return first == len(joined) or joined[first] > at + LATER

def loudness(path, start, seconds):
    """LUFS of this stretch"""
    done = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *(["-ss", f"{start:.6f}"] if start > 0 else []), "-t", f"{seconds + min(start, 0):.3f}", "-i", path, "-af", "ebur128=framelog=quiet:dualmono=true", "-f", "null", "-"], capture_output=True, text=True)
    found = re.findall(r"I:\s+(-?[\d.]+) LUFS", done.stderr)
    if not found or float(found[-1]) < -69: stop(f"{path}: its loudness cannot be measured")
    return float(found[-1])

def passed(sound, hz, low):
    """second-order Butterworth filter: lets through what lies below (low) or above hz"""
    turn = 2 * math.pi * hz / RATE; wide, c = math.sin(turn) / math.sqrt(2), math.cos(turn)
    edge = (1 - c) / 2 if low else (1 + c) / 2; middle = 2 * edge if low else -2 * edge; out, x1, x2, y1, y2 = [], 0, 0, 0, 0
    for x in sound:
        y = (edge * x + middle * x1 + edge * x2 + 2 * c * y1 - (1 - wide) * y2) / (1 + wide); x2, x1, y2, y1 = x1, x, y1, y; out.append(y)
    return out

def band(sound, low, high): return passed(passed(passed(passed(sound, low, False), low, False), high, True), high, True)
def above(hit): return passed(passed(hit, LOW, False), LOW, False)
def mean(part): return sum(value * value for value in part) / len(part)

def levels(sound, times):
    """For every band the level of the first 5 ms of the mean hit, and its highest point, from where it begins (a tenth of its highest point).
    Or, as text, why it cannot be judged"""
    size, zero, first = round(LENGTH * RATE), round(BEFORE * RATE), round(FIRST * RATE)
    hits = [sound[start:start + size] for start in (round((at - BEFORE) * RATE) for at in times)]; hit = [sum(values) / len(hits) for values in zip(*hits)]
    high = above(hit); near = range(zero - 60, zero + 300); top = max(abs(high[i]) for i in near); begin = next(i for i in near if abs(high[i]) >= top / 10)
    strong = lambda part: mean(part[begin:begin + first]); quiet = lambda part: mean(part[60:zero - 60])
    if decibel(strong(high)) - decibel(quiet(high)) < CLEAR: return "does not stand out from the other instruments. Check BAR1 and --bpm, or take more bars"
    single = sum(strong(one) - quiet(one) for one in map(above, hits)) / len(hits)
    if single <= 0 or decibel(single) - decibel(strong(high)) > LOST: return "does not sound the same at every hit, does not begin at its written times, or is too weak beside what plays with it. Check --bpm"
    return [decibel(mean(band(hit, low, upper)[begin:begin + first])) for low, upper in BANDS] + [20 * math.log10(max(map(abs, high[begin:begin + first])))]

files = [source(text) for text in (args.original, args.mix)]; sounds = [load(path, start, one_channel(path), RATE)[0] for path, start in files]
last = hits[-1] * beat + LENGTH
for (path, _), sound in zip(files, sounds): must_reach([sound], last, path, RATE)
if args.louder is None:
    shared = min(map(len, sounds)) / RATE; one, two = (loudness(path, start, shared) for (path, start) in files); args.louder = one - two
    print(f"{files[1][0]} is {'raised' if args.louder >= 0 else 'lowered'} by {abs(args.louder):.1f} dB to the loudness of the original")
names = [f"{low}-{high}" for low, high in BANDS[:-1]] + ["all", "highest"]
print(f"{args.track}, the first {FIRST * 1000:.0f} ms, mix minus original in dB (Hz)\n{'bars':>12s}{'hits':>6s}" + "".join(f"{name:>11s}" for name in names))
sharper, unjudged = [], []
for text in args.bars or [None]:
    bars = bars_of(text) if text is not None else None; label = text or "all"
    times = [hit * beat for hit in hits if (not bars or int(hit // 4) + 1 in bars) and hit * beat > BEFORE and alone(hit * beat)]
    late = [path for path, start in files if times and times[0] - BEFORE < -start]
    if len(times) < FEW: why = f"only {len(times)} hits of {args.track} alone, at least {FEW} are needed. Take more bars"
    elif late: why = f"{late[0]} begins after the first of these hits. Take only bars that it holds"
    else:
        found = [levels(sound, times) for sound in sounds]; why = next((f"in {path} the {args.track} {one}" for (path, _), one in zip(files, found) if isinstance(one, str)), None)
    if why: print(f"{label:>12s}{len(times):6d}  cannot be judged: {why}"); unjudged.append(label); continue
    gaps = [two + args.louder - one for one, two in zip(*found)]; print(f"{label:>12s}{len(times):6d}" + "".join(f"{gap:+11.1f}" for gap in gaps), end="")
    if len(times) < SURE and abs(gaps[-1] - LINE) < DOUBT: print("  cannot tell: few hits, near the line"); unjudged.append(label); continue
    print()
    if gaps[-1] > LINE: sharper.append(label)
if sharper: print(f"{args.track} begins sharper than in the original in bars {', '.join(sharper)}: lower only the band that stands out, by an equaliser on its track, and listen")
if unjudged: stop(f"not judged: bars {', '.join(unjudged)}")
if sharper: raise SystemExit(1)
print(f"{args.track}: not sharper than in the original")
