"""Does a drum stay too long after the hit, compared with the original? Every height is looked at by itself. Needs Python 3 and ffmpeg.

usage: hit_decay.py original.wav[@BAR1] mix.wav[@BAR1] --part part.wav[@BAR1][=DB] --midi song.mid --track NAME --bpm 140
                    [--pitch 42] [--bars 9-40] [--louder DB]
Use it before the user hears a new drum sound: one number for how close two sounds are hides this. A 0 does not say that the sounds are
alike. The attack is not looked at: a snare with a 0 is still wrong for the ear when it begins as noise where the original begins as a tone that
falls. Compare the attack first (references/tone.md).
original.wav is the song without the voice, mix.wav all of our parts together. Where our mix holds a spoken voice, take the song with its
voice: a separation takes the narration out together with the singing. BAR1 is where bar 1 begins in that file, in seconds. It must be right within 1 ms:
with 2 ms, a sound that is right can be called too long. For files of the original it comes from find_bar1.py. For our own
mix and part it follows from the bar where the export begins (nothing to write for bar 1); find_bar1.py can be 5 ms wrong there. Run
check_export.py on part.wav with the same BAR1 first: it finds a wrong bar, but no error under about half a second.
--part    the same part alone, with the gain it has in mix.wav (=-2). It tells which sounds after a hit belong to the part
--pitch   which sound of the track; needed when the track holds more than one, such as an open and a closed hi-hat
--louder  how much quieter mix.wav was made on purpose; it is raised by this before comparing
Printed: mix minus original in dB, the middle of all hits, for every third of an octave and five times after the hit. A time that reaches
the next hit of the same track is left out for that hit. Empty: the time is too short for so low a sound. In brackets, and not counted: the
part makes less than half of the sound there, or the ear hears it 40 dB weaker than the loudest of the hit (A-weighting: low sounds count
less).
"start" is the middle of what is counted in the first 20 ms: how loud the hit itself is. What comes later is compared with it. Over 80
bars the answer stays the same with the fader 6 dB up or down; over 8 bars it can change within 3 dB, as the other parts do
not move with the fader. Set it by hit_balance.py first, and measure a long stretch too.
Finding: from 20 ms after the hit on, two neighbouring rows are 5 dB or more louder than the start on average, or one row alone is 8 dB or
more: the sound does not stop in time. A shorter decay at that height or another sound mends it. If a note "too loud from the start" names
the same height, it is too loud from the hit on, or the rest of the drum is too quiet: mend that by an EQ first, and make it shorter only when
it is still found. A note "right in the hit, too loud just after it" asks for a shorter decay, not for an EQ. "Too weak in the hit, too loud
just after it" means that the sound begins too late or too softly there: compare the attack, a shorter decay does not mend it. Below 99 Hz the first 20 ms
cannot be measured, so no note can name such a height: if all its later numbers are about equally high, it is too loud, and if they grow with
time, it is too long.
The 5 dB lie between two measured snares of one song: one was turned down because its noise rang on, the other had less of it and was not
liked either. The 8 dB for one row were chosen without a sound that anybody heard. Neither is the point where an ear begins to notice.
Not found: a sound that stops too early (read the minus numbers, also those in brackets: other parts are louder where the drum is gone), a
sound that is too loud in the hit itself only (a note is printed for two neighbouring rows that are 4 dB or more above the start on average,
or 8 dB in one; the exit status stays 0), and anything later than 0.2 s after the hit. The last lines say how many numbers were counted, and at which
times none was: about those times a 0 says nothing.
To learn which part makes a sound, run it again with a mix.wav that lacks that part, the same --part, and compare the numbers: the levels of
single parts do not tell, because what they add up to depends on how they meet. Measure two places of the song. Other parts can hide a sound
that stays too long, so a 0 in one place does not take back a 1 in another. The last line names places with few other notes.
Exit status: 0 nothing stays too long, 1 something does, 2 the input could not be used or the part cannot be told from the rest.
"""
import argparse, bisect, cmath, collections, functools, math, os, statistics
from midi_notes import read_midi, stop
from sound import bars_of, decibel, load, source, spread_out

CENTRES = [125 * 2 ** (n / 3) for n in range(-5, 22)]                                                   # Hz, 39 to 16000
TIMES = (-.002, .008), (.008, .020), (.020, .050), (.050, .100), (.100, .200)                          # seconds after the hit
RATE, SIZE, EDGE, WAVES = 48000, 8192, 2 ** (1 / 6), 1.15     # samples a second, length of the transform, half a row, so many waves of a row must fit into a time
HALF, LINE, ALONE, BRIGHT, FAINT, SILENCE, ASTRAY = -3, 5, 8, 4, 40, -80, 9          # dB
LATE, FEW, FADE = .02, 8, 48                                             # seconds, hits, samples: a short time may only be faded at its ends, or the hit itself is lost

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("original"); parser.add_argument("mix"); parser.add_argument("--part", required=True)
parser.add_argument("--midi", required=True); parser.add_argument("--track", required=True); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--pitch", type=int); parser.add_argument("--bars", type=bars_of); parser.add_argument("--louder", type=float, default=0)
args = parser.parse_args(); beat, tracks = 60 / args.bpm, read_midi(args.midi)
if not tracks.get(args.track): stop(f"no notes in {args.track}; tracks: {', '.join(name for name in tracks if tracks[name])}")
kinds = collections.Counter(note[2] for note in tracks[args.track])
if args.pitch is None and len(kinds) > 1: stop(f"{args.track} holds several sounds, give --pitch: " + ", ".join(f"{pitch} ({count} hits)" for pitch, count in sorted(kinds.items())))
if args.pitch is not None and args.pitch not in kinds: stop(f"{args.track} has no note {args.pitch}, only " + ", ".join(map(str, sorted(kinds))))
name = args.track + (f" {args.pitch}" if len(kinds) > 1 else "")
def bar_of(hit): return int(hit // 4) + 1
every = sorted({round(note[0], 3) for note in tracks[args.track]}); mine = sorted({round(note[0], 3) for note in tracks[args.track] if args.pitch in (None, note[2])})
hits = [hit for hit in mine if not args.bars or bar_of(hit) in args.bars]
if len(hits) < FEW: stop(f"{name}: {len(hits)} hits here, at least {FEW} are needed")
part, _, gain = args.part.partition("="); gain = float(gain or 0); files = args.original, args.mix, part
sounds = []
for text in files:
    path, start = source(text); os.path.exists(path) or stop(f"no such file: {path}"); sounds.append(load(path, start - 1, rate=RATE))       # a second more, for a hit at the very start
    long, needed = len(sounds[-1][0]) / RATE - 1, hits[-1] * beat + TIMES[-1][1]
    if long < needed: stop(f"{text}: ends {long:.2f} s after bar 1, but {needed:.2f} s is needed")
def room(hit):
    """seconds until the next hit of this track"""
    n = bisect.bisect_right(every, hit); return (every[n] - hit) * beat if n < len(every) else 9

@functools.lru_cache(None)
def turns(size): return [cmath.exp(-2j * math.pi * k / size) for k in range(size // 2)]
def spectrum(x):
    if len(x) == 4: a, b, c, d = x; return [a + c + b + d, a - c - (b - d) * 1j, a + c - b - d, a - c + (b - d) * 1j]
    even, odd = spectrum(x[::2]), [t * o for t, o in zip(turns(len(x)), spectrum(x[1::2]))]
    return [a + b for a, b in zip(even, odd)] + [a - b for a, b in zip(even, odd)]
@functools.lru_cache(None)
def window(count, fade):
    """The fade at both ends. A long time is faded all the way: a strong low tone that is cut off sharply would show in all higher rows"""
    edge = [.5 - .5 * math.cos(math.pi * (i + .5) / fade) for i in range(fade)]; return edge + [1] * (count - 2 * fade) + edge[::-1]

def measure(task):
    """The level in every band of CENTRES in one time after one hit. Left and right go through one transform, as its two halves."""
    number, hit, (first, last) = task; left, right = sounds[number]; at, count = round((hit * beat + 1 + first) * RATE), round((last - first) * RATE)
    shape = window(count, count // 2 if first >= LATE else FADE)
    y = spectrum([complex(l * w, r * w) for l, r, w in zip(left[at:at + count], right[at:at + count], shape)] + [0j] * (SIZE - count))
    def band(centre):
        low, high = centre / EDGE / RATE * SIZE, centre * EDGE / RATE * SIZE
        return sum((abs(y[k]) ** 2 + abs(y[-k]) ** 2) * max(0, min(high, k + .5) - max(low, k - .5)) for k in range(max(1, int(low)), min(SIZE // 2, int(high) + 2)))
    return [decibel(band(centre) / SIZE / sum(w * w for w in shape) / 2) for centre in CENTRES]

def ear(hz):
    """How much weaker the ear hears a height than 1000 Hz, in dB (A-weighting)"""
    f = hz * hz; return 2 + 20 * math.log10(12194 ** 2 * f * f / ((f + 20.6 ** 2) * math.sqrt((f + 107.7 ** 2) * (f + 737.9 ** 2)) * (f + 12194 ** 2)))
HEARD = [ear(centre) for centre in CENTRES]

tasks = [(number, hit, time) for time in TIMES for number in range(3) for hit in hits if room(hit) >= time[1]]
found = dict(zip(tasks, spread_out(measure, tasks))); table, heard = {}, []
floor = statistics.median(max(level + weaker for time in TIMES if room(hit) >= time[1] for level, weaker in zip(found[1, hit, time], HEARD)) for hit in hits if room(hit) >= TIMES[0][1]) - FAINT
for time in TIMES:
    own = [hit for hit in hits if room(hit) >= time[1]]
    if len(own) < FEW: continue
    heard.append(time)
    for n, centre in enumerate(CENTRES):
        if centre * (time[1] - time[0]) < WAVES: continue
        song, mix, alone = ([found[number, hit, time][n] for hit in own] for number in range(3))
        table[time, n] = statistics.median(two + args.louder - one for one, two in zip(song, mix)), statistics.median(a + gain - m for m, a in zip(mix, alone)) >= HALF and statistics.median(mix) + HEARD[n] > floor
def words(time): return f"{time[0] * 1000:.0f}-{time[1] * 1000:.0f} ms"
def named(over, line):
    """The rows of one time that are too loud: two neighbours that reach the line on average, or one row that reaches ALONE. Rows under half of the line are left out"""
    pairs = [n for n in over if n + 1 in over and over[n] + over[n + 1] >= 2 * line]
    return [n for n in sorted({*pairs, *(n + 1 for n in pairs), *(n for n in over if over[n] >= ALONE)}) if over[n] >= line / 2]
def quiet_bars():
    """A line that names the places of the song where the drum has the fewest other notes around it"""
    others = [note for track, notes in tracks.items() if track != args.track for note in notes]; places = collections.Counter((bar_of(hit) - 1) // 8 for hit in mine)
    many = {eight: sum(bar_of(note[0]) in range(eight * 8 + 1, eight * 8 + 9) for note in others) for eight, count in places.items() if count >= FEW}
    return "fewest other notes in the MIDI file: bars " + ", ".join(f"{eight * 8 + 1}-{eight * 8 + 8} ({many[eight]} notes)" for eight in sorted(many, key=many.get)[:3]) + "\n" if others and len(many) > 1 else ""
for number, text in enumerate(files):
    if max(max(found[task]) for task in tasks if task[0] == number) < SILENCE: stop(f"{text}: silent at the hits of {name}, check BAR1")
late = [time for time in heard if time[0] >= LATE]; begun = [value for (time, _), (value, own) in table.items() if own and time[0] < LATE]
if not late: stop(f"{name}: the next hit comes too soon to measure how the sound stops")
if not begun: stop(f"cannot tell: other parts are louder than {name} in the hit itself. Is its gain or BAR1 right?\n" + quiet_bars())
start = statistics.median(begun)
print(f"{name}, {len(hits)} hits, mix minus original in dB\n{'Hz':>7s}" + "".join(f"{words(time):>12s}" for time in TIMES))
for n, centre in enumerate(CENTRES):
    print(f"{centre:7.0f}" + "".join(f"{'':>12s}" if (time, n) not in table else f"{(f'{table[time, n][0]:+.1f} ' if table[time, n][1] else f'({table[time, n][0]:+.1f})'):>12s}" for time in TIMES))
print(f"start: {start:+.1f}, the middle of {len(begun)} numbers")
if abs(start) > ASTRAY: stop(f"cannot tell: the hit itself is {abs(start):.0f} dB {'louder' if start > 0 else 'weaker'} than in the original. Is the drum there, are both BAR1 right, is --louder missing?")
counted = {(time, n): value - start for (time, n), (value, own) in table.items() if own and time in late}
if not counted: stop(f"cannot tell: from {LATE * 1000:.0f} ms after the hit on, other parts are louder than {name} at every height. Measure a place with fewer of them\n" + quiet_bars())
wrong = False
for time in heard:
    if time in late:
        rows = named({n: value for (other, n), value in counted.items() if other == time}, LINE); wrong |= bool(rows)
        if rows: print(f"{name} stays too long, {words(time)} after the hit, against the start: " + ", ".join(f"{CENTRES[n]:.0f} Hz {counted[time, n]:+.1f}" for n in rows))
    else:
        over = {n: table[time, n][0] - start for n in range(len(CENTRES)) if (time, n) in table and table[time, n][1]}; rows = named(over, BRIGHT)
        kinds = collections.defaultdict(list)
        for n in rows:
            hit = (table.get((TIMES[0], n)) or table.get((TIMES[0], n + 1)) or (start + BRIGHT,))[0] - start      # 99 Hz is too low for the first time: the row above it tells
            kinds["too loud from the start" if time == TIMES[0] or hit >= BRIGHT / 2 else "right in the hit, too loud just after it" if hit > -BRIGHT else "too weak in the hit, too loud just after it"].append(n)
        for kind, some in kinds.items(): print(f"note, {kind}, {words(time)}, against the start: " + ", ".join(f"{CENTRES[n]:.0f} Hz {over[n]:+.1f}" for n in some))
print(f"{name}: " + ("" if wrong else "nothing stays too long, ") + f"{len(counted)} of {sum(time in late for time, _ in table)} numbers from {LATE * 1000:.0f} ms on could be counted"
      + ("" if late == [time for time in TIMES if time[0] >= LATE] else f"; not measured, the next hit comes too soon: {', '.join(words(time) for time in TIMES if time not in heard)}")
      + ("; nothing could be counted at " + ", ".join(map(words, hidden)) if (hidden := [time for time in late if not any(other == time for other, _ in counted)]) else ""))
print(quiet_bars(), end="")
raise SystemExit(1 if wrong else 0)
