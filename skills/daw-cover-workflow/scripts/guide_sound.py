"""Is this sound good for a guide, the melody that a singer learns from? And how loud must it be over the song? Needs Python 3 and ffmpeg.

usage: guide_sound.py song.mid TRACK=new.wav[@BAR1] [TRACK=... ...] --bpm 120
       guide_sound.py song.mid TRACK=old.wav[@BAR1][=GAIN],new.wav[@BAR1][=GAIN] [...] --bpm 120 [--over song.wav[@BAR1][,newsong.wav[@BAR1]]]
Give several candidates for one track as TRACK=one.wav TRACK=two.wav. A guide has to give one clear pitch, equally loud on every note.
@BAR1   where bar 1 begins in the file, in seconds, default 0
=GAIN   dB that this file still lacks, default 0. The song, the old and the new guide must have gone through the same faders: a file exported
        from the whole project holds the fader of the track and of the output, a track bounced alone often only its own. With
        the output at -4, write new.wav=-4 for the bounced one. Left out, a guide that is 4 dB too soft is called right
--over  the song without the voice, as loud as it was heard with the old guide: tells how far to move the fader of the new one.
        When the backing has changed: the one before and the new one, and the same guide twice if it stays (TRACK=guide.wav,guide.wav)
Measured on left and right added up, as a phone or one speaker plays them. Only notes about as strong as most of the track count:
  keys    dB between the loudest and the quietest key                same    dB between equal notes, the worst key
  start   ms until a note is within 6 dB of its loudness             long    dB that notes of 0.4 s and more fall from the first to the second half
  dips    dB that the lowest tone goes away and comes back in a long note: two waves a little apart in pitch do that
  pitch   cents that long notes are off, the worst key               slide   cents between the first 0.1 s and the middle
  wide    dB that is lost when left and right are added up           again   dB of the gap before the same note comes again:
                                                                             no limit, compare it with the old guide
A number behind a * is worse than the limit; the limits stand in the script. new_sound.py comes first: it tells whether the octave is right.
The last lines with --over: move the fader BY that much from where it stood when new.wav was made. A file bounced from one track
often holds its fader, so the number is not the place to put it. It is the gain at which the new guide adds as much loudness to
the song as the old one, in 20 bands of pitch, wherever the track plays. Equal average loudness is not enough: a sound with few high tones
disappears in the song. "over the song" is the band that stands out most: far more than before means that the sound is hidden everywhere else.
Exit status: 0 every new sound is within the limits, 1 one is not, 2 the input could not be used. It does not tell whether the sound is
pleasant or fits the singer: that is for the ear. For one note at a time, 4/4 and one tempo.
"""
import argparse, array, collections, math, pathlib, re, statistics
from midi_notes import pitch_name, read_midi, stop
from sound import RATE, SILENT, decibel, dot, hertz, load, must_reach, one_channel, power, source, spread_out, tone, wave

LIMITS = dict(keys=4, same=3, start=20, long=3, dips=6, pitch=5, slide=25, wide=1.5)      # dB, dB, ms, dB, dB, cents, cents, dB
LONG, ALIKE, REPEAT, WEAK = .4, 10, .08, 20         # seconds; velocity; seconds between two notes; dB below the strongest tone
HOP, FINE, HIGH = .02, .04, 24000                   # seconds; seconds; samples per second for the bands
BANDS = [100 * 2 ** (k / 3) for k in range(20)]     # Hz, a third of an octave each
FRAME, PART, ENOUGH = .1, 16, 30                    # seconds; bars; frames with notes in such a part

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("parts", nargs="+", metavar="TRACK=[old.wav,]new.wav")
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--over")
args = parser.parse_args(); args.over and (all(args.over.split(",")) and args.over.count(",") < 2 or stop(f"write it as --over song.wav or --over before.wav,now.wav: {args.over}")); bends = {}; tracks = read_midi(args.midi, bends); beat = 60 / args.bpm; jobs, parts = [], []
for item in args.parts:
    name, equal, files = item.partition("="); *old, new = files.split(",")
    if not (equal and new and all(old)) or len(old) > 1: stop(f"write it as TRACK=new.wav or TRACK=old.wav,new.wav: {item}")
    if not tracks.get(name): stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}")
    files = [re.fullmatch(r"(.*?)(?:=([-+]?\d+(?:\.\d+)?))?", file) for file in (*old, new)]; lacks = [float(file[2] or 0) for file in files]; *old, new = (file[1] for file in files)
    if args.over and not old: stop(f"{item}: --over needs the old guide too, to compare with")
    parts.append((name, *(source(path) for path in (*old, new)), lacks[0], lacks[-1]))
    jobs += [(name, source(path), "old" if old and k == 0 else "new") for k, path in enumerate((*old, new))]

def middle(values, part=.5): values = sorted(values); return values[min(len(values) - 1, int(len(values) * part))]
def pitch(sound, start, end, hz):
    """Cents above hz in steps of HOP, from how fast the phase of that tone turns; and its level in each step"""
    size = round(max(FINE, 5.2 / hz) * RATE); even, odd = wave(size, hz); turns, levels = [], []
    for first in range(round(start * RATE), round(end * RATE) - size, round(HOP * RATE)):
        piece = sound[first:first + size]; a, b = dot(piece, even), -dot(piece, odd)
        turns.append(math.atan2(b, a) - 2 * math.pi * hz * first / RATE); levels.append(decibel((a * a + b * b) * 4 / size ** 2))
    apart = [(b - a + math.pi) % (2 * math.pi) - math.pi for a, b in zip(turns, turns[1:])]
    return [1200 * math.log2(max(.5, 1 + turn / (2 * math.pi * HOP * hz))) for turn in apart], levels
def dip(levels):
    """How deep the level goes down between two higher moments"""
    left, best = -math.inf, 0; right = [*levels]
    for k in range(len(right) - 2, -1, -1): right[k] = max(right[k], right[k + 1])
    for value, after in zip(levels, right): left = max(left, value); best = max(best, min(left, after) - value)
    return best

def look(job):
    name, (path, bar1), which = job; left, right = load(path, bar1); notes = sorted(tracks[name]); must_reach([left], notes[-1][0] * beat, path)
    sound = array.array("f", [(a + b) / 2 for a, b in zip(left, right)]); usual = statistics.median(velocity for *_, velocity in notes); moved = sorted(bends.get(name, []))
    def bent(start, end): return any(abs(value) > .005 and at < end and after > start for (at, value), (after, _) in zip(moved, moved[1:] + [(math.inf, 0)]))
    found = collections.defaultdict(lambda: collections.defaultdict(list)); again = []; cents = []; loss = []; weak = []
    for number, (start, length, key, velocity) in enumerate(notes):
        at, long = start * beat, length * beat
        if number and notes[number - 1][2] == key and -.001 <= at - (notes[number - 1][0] + notes[number - 1][1]) * beat < REPEAT:
            around = [decibel(power(sound, at + shift, .01)) for shift in [k * .005 for k in range(-18, 7)]]
            again.append(min(60, decibel(power(sound, max(0, at - .15), .06)) - min(around)))
        if abs(velocity - usual) > ALIKE or long < .06: continue
        level = decibel(power(sound, at + .03, min(long - .03, .17)))
        if level < SILENT / 2: stop(f"{path}: silent where {name} plays {pitch_name(key)} at {at:.1f} s after bar 1")
        found["level"][key].append(level)
        found["start"][key].append(next((k * 4 for k in range(60) if decibel(power(sound, at + k * .004, .01)) > level - 6), 240))
        loss.append(decibel((power(left, at + .03, min(long - .03, .17)) + power(right, at + .03, min(long - .03, .17))) / 2) - level)
        if long < LONG: continue
        found["long"][key].append(decibel(power(sound, at + .03, long / 2 - .03)) - decibel(power(sound, at + long / 2, long / 2 - .03)))
        weak.append(max(tone(sound, at + .05, .2, hertz(key) * k) for k in (.5, 1, 2, 3)) - tone(sound, at + .05, .2, hertz(key)))
        if bent(start, start + length): continue
        steps, levels = pitch(sound, at + .01, at + min(long, 2) - .02, hertz(key)); found["dips"][key].append(dip(levels[1:]))
        if len(steps) > 8: rest = statistics.median(steps[len(steps) // 3:]); found["pitch"][key].append(rest); cents.append(max((abs(one - rest) for one in steps[:4])))
    if not found["level"]: stop(f"{name}: no notes long enough to measure")
    usual = {key: statistics.median(values) for key, values in found["level"].items()}; worst = {}; value = {}
    def of(what, number): value[what] = number
    of("keys", max(usual.values()) - min(usual.values())); worst["keys"] = min(usual, key=usual.get)
    of("same", max(max(values) - min(values) for values in found["level"].values())); worst["same"] = max(found["level"], key=lambda key: max(found["level"][key]) - min(found["level"][key]))
    for what in ("start", "long", "dips"):
        if found[what]: worst[what] = max(found[what], key=lambda key: statistics.median(found[what][key])); of(what, statistics.median(found[what][worst[what]]))
    if weak and statistics.median(weak) > WEAK: found["pitch"].clear(); cents.clear(); value.pop("dips", None)
    if found["pitch"]: worst["pitch"] = max(found["pitch"], key=lambda key: abs(statistics.median(found["pitch"][key]))); of("pitch", statistics.median(found["pitch"][worst["pitch"]]))
    if cents: of("slide", middle(cents, .75))
    of("wide", statistics.median(loss))
    if again: of("again", statistics.median(again))
    return name, path, which, value, worst, bool(weak) and statistics.median(weak) > WEAK

rows = spread_out(look, jobs); bad = 0
print(f"{'':28s}" + "".join(f"{what:>8s}" for what in (*LIMITS, 'again')))
for name, path, which, value, worst, lost in rows:
    over = [what for what, limit in LIMITS.items() if what in value and abs(value[what]) > limit]; bad += which == "new" and bool(over or lost)
    print(f"{name[:10] + ' ' + pathlib.Path(path).stem[:16]:28s}" + "".join(f"{('*' if what in over else '') + format(value[what], '.0f' if what in ('start', 'slide') else '.1f') if what in value else '-':>8s}" for what in (*LIMITS, 'again'))
          + ("   " + ", ".join(f"{what}: {pitch_name(worst[what])}" for what in over if what in worst) if any(what in worst for what in over) else ""))
    if lost: print("    the tone of the written pitch is far weaker than another one, so the pitch was not measured: run new_sound.py first")

def band(task):
    (path, bar1), hz = task; both = f"bandpass=f={hz:.1f}:width_type=o:w=0.333"
    sound = load(path, bar1, f"{single[path]},{both},{both}", HIGH)[0]; size = round(FRAME * HIGH)
    return [dot(piece, piece) / size for piece in (sound[k:k + size] for k in range(0, len(sound) - size + 1, size))]
if args.over:
    songs = [source(path) for path in args.over.split(",")]; then, now = songs[0], songs[-1]; files = [*dict.fromkeys(songs), *dict.fromkeys(file for _, old, new, *_ in parts for file in (old, new))]
    single = {path: one_channel(path) for path, _ in files}; tasks = [(file, hz) for file in files for hz in BANDS]; found = dict(zip(tasks, spread_out(band, tasks)))
    ear = [10 ** ((20 * math.log10(12194 ** 2 * f ** 4 / ((f * f + 20.6 ** 2) * (f * f + 12194 ** 2) * math.sqrt((f * f + 107.7 ** 2) * (f * f + 737.9 ** 2)))) + 2) / 10) * 1e9 for f in BANDS]     # A-weighting
    for name, old, new, gain, lack in parts:
        ends = [len(found[file, BANDS[0]]) for file in (then, now, old, new)]; frames = sorted({k for start, length, *_ in tracks[name] for k in range(math.ceil(start * beat / FRAME), int((start + length) * beat / FRAME))})
        if not frames: stop(f"{name}: no notes long enough to measure")
        if frames[-1] >= min(ends): stop(f"{(then, now, old, new)[ends.index(min(ends))][0]}: ends {min(ends) * FRAME:.1f} s after bar 1, but {name} plays until {frames[-1] * FRAME:.1f} s")
        def added(file, song, gain, chosen):
            factor = 10 ** (gain / 10); return sum(((a * factor + b) * w + 1) ** .23 - (b * w + 1) ** .23 for hz, w in zip(BANDS, ear) for a, b in ((found[file, hz][k], found[song, hz][k]) for k in chosen))
        def move(chosen):
            want, low, high = added(old, then, gain, chosen), -60, 60
            for _ in range(20): half = (low + high) / 2; low, high = (half, high) if added(new, now, half, chosen) < want else (low, half)
            return low
        def highest(file, song, gain):
            over = [decibel(sum(found[file, hz][k] for k in frames)) + gain - decibel(sum(found[song, hz][k] for k in frames)) for hz in BANDS]; best = max(range(len(BANDS)), key=over.__getitem__)
            return f"{over[best]:+.0f} dB at {BANDS[best]:.0f} Hz"
        by = move(frames); pieces = collections.defaultdict(list)
        for k in frames: pieces[int(k * FRAME / beat / 4 / PART)].append(k)
        each = [move(chosen) - lack for chosen in pieces.values() if len(chosen) >= ENOUGH]
        print(f"{name[:10] + ' ' + pathlib.Path(new[0]).stem[:16]:28s}move the fader by {by - lack:+.1f} dB" + (f" ({min(each):+.1f} to {max(each):+.1f} in the parts of {PART} bars)" if len(each) > 1 else "")
              + f"; over the song: before {highest(old, then, gain)}, now {highest(new, now, by)}")
    if not any(gain or lack for *_, gain, lack in parts): print("every file is taken as it is. If only some of them went through the output of the DAW, the numbers above are wrong by its dB: see =GAIN")
print(f"{sum(which == 'new' for _, _, which, *_ in rows)} new sounds, {bad} not good for a guide"); raise SystemExit(1 if bad else 0)
