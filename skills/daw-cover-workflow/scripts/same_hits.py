"""Does every hit of a drum track still sound as it did before, and as loud? Needs Python 3 and ffmpeg.

usage: same_hits.py old.wav[@BAR1] new.wav[@BAR1] --midi song.mid --track NAME --bpm 140 [--pitch 42] [--bars 9-40] [--within 0.6]
For a drum that has to stay the same while something else plays it: short sounds in a sampler and notes in place of a file as long as
the song, or the setting of that sampler written again. old.wav is the sound that was accepted, new.wav the same track alone. BAR1 is
where bar 1 begins in that file, in seconds. For a trial and a part that may differ a little, same_as_trial.py is the one to use.
Every hit is measured alone, because an average hides it: a sampler can play the soft hits far too loud and still be right
on the loud ones. For each hit:
  the first 10 ms: is it the same wave (moved by up to 2 samples, less than -40 dB left over), and how much louder is it?
  after that, up to the next hit of the track or 4 seconds: does each side fade in the same way, below and above 2 kHz, within 1.5 dB in
  every 40 ms?
Printed: the level for every velocity, a line for every pitch, up to 20 hits that are not the same, and last the count and the worst hit.
When the level changes with the velocity, the sampler answers to the velocity in another way. When every hit is off by the same amount,
it is the fader, the gain, or a MIDI volume value (controller 7) that the sampler was sent and still keeps. Give old.wav first: the other way round, louder is called softer, and a sound that is cut off "rings on".
Notes less than 10 ms apart are measured as one sound. Where another sound rings over a hit or starts with it, each of the two may be off
by --within, and each side is measured alone below and above 2 kHz too. A hit 15 dB softer than that other sound can still be some dB
off, and one 22 dB softer can be missing: export such a drum alone. "perhaps the hit before": it was as wrong before this hit began.
Both files need the same sample rate, because one turned into the other's is no longer the same wave.
Notes that are missing or too many: check_export.py.
--within  how many dB a hit may be louder or softer. A sampler that takes whole dB only cannot come closer than 0.5
Exit status: 0 every hit is the same, 1 one is not, 2 the input could not be used.
"""
import argparse, collections, math
from midi_notes import pitch_name, read_midi, stop
from sound import bars_of, dot, form, load, must_reach, source

OTHER, FADE, FAINT, SILENCE, NOISE = -40, 1.5, 1e-4, 1e-10, 1e-9           # dB, dB, part of the power of the hit, power of one sample (NOISE: what 16 bits can add)
BANDS = {"below 2 kHz": "lowpass=f=2000", "above 2 kHz": "highpass=f=2000"}     # a soft hat that a kick covers is alone above 2 kHz
def dB(ratio): return 10 * math.log10(max(ratio, 1e-12))

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("old"); parser.add_argument("new"); parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--pitch", type=int); parser.add_argument("--bars", type=bars_of)
parser.add_argument("--within", type=float, default=.6); args = parser.parse_args(); tracks = read_midi(args.midi)
if args.bpm <= 0 or args.within <= 0: stop("--bpm and --within must be more than 0")
if not tracks.get(args.track): stop(f"no notes in {args.track}; tracks: {', '.join(name for name in tracks if tracks[name])}")
rates = sorted({form(source(text)[0])[0] for text in (args.old, args.new)}); RATE = rates[0]      # not turned into another rate: one sample would no longer be a whole one
if len(rates) > 1: stop(f"one file has {rates[0]} samples a second, the other {rates[1]}: export both with the same sample rate")
BEFORE, AFTER, MOVE, TAIL, PIECE = RATE // 1600, RATE // 100, 2, RATE * 4, RATE // 25      # samples around the start of a hit
notes = sorted((round(start * 60 / args.bpm * RATE), pitch, velocity, int(start // 4) + 1) for start, _, pitch, velocity in tracks[args.track])
chosen = [note for note in notes if (args.pitch is None or note[1] == args.pitch) and (not args.bars or note[3] in args.bars)]
if not chosen: stop(f"{args.track} has no such notes; pitches: {', '.join(map(str, sorted({note[1] for note in notes})))}, bars {notes[0][3]} to {notes[-1][3]}")
old, new = ([side for band in BANDS.values() for side in load(*source(text), f"aresample=osf=fltp,{band}", RATE)] for text in (args.old, args.new))
SIDES = [f"{side} {band}" for band in BANDS for side in ("left", "right")]
for text, sound in ((args.old, old), (args.new, new)): must_reach(sound, (chosen[-1][0] + AFTER) / RATE, text, RATE)

def square(side, first, last): return dot(side[first:last], side[first:last])
def power(sound, first, last): return sum(square(side, first, last) for side in sound)
def compare(at, last_one, following):
    """(louder in dB, left over in dB, is that too much, fades louder in dB, moved by, was it as wrong before this hit?, one side and band in dB, its name)
    louder is None when new.wav has no such sound there: nothing, or a wave that has less in common with the old one than not"""
    first, last = max(at - BEFORE, MOVE), at + AFTER; size = last - first; was = power(old, first, last)
    if was < SILENCE * size: stop(f"{args.old}: silent at {at / RATE:.3f} s, where {args.track} has a note. Are BAR1, --bpm and the track right?")
    tried = [(sum(dot(one[first:last], two[first + k:last + k]) for one, two in zip(old, new) if len(two) >= last + k), power(new, first + k, last + k), k) for k in range(-MOVE, MOVE + 1)]
    both, now, move = max(tried, key=lambda one: one[0] / math.sqrt(one[1]) if one[1] else 0)      # the likest wave, not the loudest place
    same = both * both / was; rest = max(0, now - same); gain = (both / was) ** 2; start = max(first - AFTER, MOVE); before = power(old, start, first)
    change = before + power(new, start + move, first + move) - 2 * sum(dot(one[start:first], two[start + move:first + move]) for one, two in zip(old, new))
    led = change > max(was * 1e-4, (was + now - 2 * both) / 2); beside = together[at] > 1 or following < last or at - last_one < AFTER      # beside: another hit in these 10 ms
    spare = NOISE * size + (10 ** (args.within / 10) - 1) ** 2 * min(same / 4, same if beside else before * gain)      # of two sounds, one may be off by --within one way, one the other way
    if both <= was * 1e-4 or rest - spare > same: return None, 0, True, 0, 0, led, 0, ""
    floor = was * 1e-5 + NOISE * size; parts = [dB((square(b, first + move, last + move) + floor) / (square(a, first, last) + floor)) for a, b in zip(old, new)]; part = max(parts, key=abs)
    end, faint, fades = min(following - BEFORE, at + TAIL, len(old[0])), was / size * FAINT + NOISE, [0]     # where new.wav is over, it is silent
    for one in range(last, end - AFTER + 1, PIECE):
        two = min(one + PIECE, end); fades += [dB((square(b, one, two) / gain + faint * (two - one)) / (square(a, one, two) + faint * (two - one))) for a, b in zip(old, new)]
    return dB(gain), dB(rest / same), rest > same * 10 ** (OTHER / 10) + spare, max(fades, key=abs), move, led, part if beside or before > was * 1e-4 else 0, SIDES[parts.index(part)]

together = collections.Counter(note[0] for note in notes); starts = sorted(together); found, wanted = {}, {note[0] for note in chosen}
def faults(at):
    louder, rest, other, fade, _, _, part, side = found[at]
    if louder is None: return ["there is no such sound"]
    return [text for wrong, text in ((other, f"another sound, {rest:.0f} dB left over"), (abs(louder) > args.within, f"{louder:+.2f} dB"), (abs(part) > args.within + .4, f"{part:+.1f} dB on the {side}"),
                                     (abs(fade) > max(FADE, 2 * args.within + .3), "rings on too long" if fade > 0 else "ends too soon")) if wrong]
for number, at in enumerate(starts):
    if at in wanted: found[at] = compare(at, starts[number - 1] if number else -AFTER, starts[number + 1] if number + 1 < len(starts) else at + 2 * TAIL)
wrong = [at for at in starts if at in found and faults(at)]; led = {at for one, at in zip(starts, starts[1:]) if at in found and found[at][5] and one in wrong}      # after a wrong hit that still rings
def off(dBs): return min(1, (10 ** (dBs / 20) - 1) ** 2)      # how much of the hit is wrong: 1 is all of it, or as much again
def badness(note):
    louder, rest, _, fade, _, _, part, _ = found[note[0]]; return note[0] not in led, louder is None, max(10 ** (rest / 10), off(louder or 0), off(part), off(fade) / 4)
def told(note): return f"bar {note[3]}, {note[0] / RATE:.3f} s, {pitch_name(note[1])} ({note[1]}), velocity {note[2]}: {', '.join(faults(note[0]))}" + (" (perhaps the hit before)" if note[0] in led else "") + (" (or the other note at this moment)" if together[note[0]] > 1 else "")

levels = collections.defaultdict(list)
for at, pitch, velocity, _ in chosen:
    if found[at][0] is not None: levels[velocity].append(found[at][0])
print("velocity: new minus old in dB (hits)\n" + "  ".join(f"{velocity}: {sum(level) / len(level):+.2f} ({len(level)})" for velocity, level in sorted(levels.items())))
def span(numbers, form): return f"{min(numbers):{form}} to {max(numbers):{form}} dB"
for pitch in sorted({note[1] for note in chosen}):
    results = [found[note[0]] for note in chosen if note[1] == pitch]; heard = list(zip(*(result for result in results if result[0] is not None)))
    print(f"{pitch_name(pitch)} ({pitch}): {len(results)} hits" + (f", {span(heard[0], '+.2f')}, at most {max(heard[1]):.0f} dB left over, fades {span(heard[3], '+.1f')}, moved by {', '.join(map(str, sorted(set(heard[4]))))} samples" if heard else ", none found"))
bad = [note for note in chosen if note[0] in wrong]
for note in bad[:20]: print("  NOT THE SAME " + told(note))
if len(bad) > 20: print(f"  and {len(bad) - 20} more")
print(f"{len(chosen) - len(bad)} of {len(chosen)} hits of {args.track} are the same" + (f"; worst: {told(max(bad, key=badness))}" if bad else ""))
raise SystemExit(1 if bad else 0)
