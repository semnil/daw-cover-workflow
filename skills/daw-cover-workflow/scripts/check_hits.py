"""Check the hits of drum tracks against the drums of the original, in both directions. Needs Python 3 and ffmpeg.

usage: check_hits.py drums.mid drums.wav --bpm 120 --repeat 9-40/2 [--repeat 41-56/2 ...]
                     [--bar1 SECONDS] [--late SECONDS] [--tracks NAME,NAME] [--only] [--export] [--all] [--song song.wav[@BAR1]]
drums.wav is the drum stem BEFORE it is split into single drums (splitting again loses quiet hits), or your own export.
If your tool gave single drums only, add them up with mix_parts.py and give the original with --song too.
--repeat  bars that repeat the same pattern, and the length of the pattern in bars; bars outside are not checked
--bar1    where bar 1 begins in the sound; negative when an export starts later (from bar 8 at 120 BPM: -14)
--late    how much later than the bar lines the hits lie: a MIDI converted from a sound that was not aligned is late too
--tracks  the tracks to check, default all; the others still explain sounds. A part of a name is enough if it is unique
--only    the sound holds nothing but the --tracks: one drum that was exported alone. Without it every drum of the MIDI must sound
--export  the sound was played from this MIDI: a hit with a low velocity may be as much quieter. Leave it out for the
          original, where a low velocity of a converted hit is a guess, and often the mark of a false one; such a hit is
          listed with its velocity, and in a finished MIDI it may be right
--song    only for a stem of the original, never with --export: the original BEFORE ANY SPLITTING. A split loses quiet hits, so every "extra" is measured there again, in the
          strongest band of the drum, against the other repeats of the same place with and without the hit. If it is as loud
          as with the hit, the MIDI is right: it becomes "lost by split". Where too few repeats have it, it stays "extra".
          BAR1 is where bar 1 begins in the song; left out, it is --bar1, because the stem was split from it
For every drum (each key of each track) the script learns which bands its hits fill, from the hits where no other drum
sounds. A hit is heard when the sound added at that moment fills all of these bands. Listed:
  extra        a hit in the MIDI that is not heard
  missing      heard, but not in the MIDI, at a place where at least half of the repeats have the hit or sound like it.
               Many of these on one drum, all quieter than its usual hit, can be another soft drum in the same bands
  lost by split  only with --song: not in the stem, but in the song. Not counted as trouble, and listed only with --all
  cannot tell  heard at a place where few repeats have it: another instrument, or a hit played once. Not counted as
               trouble, and listed only with --all
The first lines say how much louder the left is than the right for each drum (middle of its hits that sound alone); run
the script on the original and on your export and compare them to place the drums left and right.
Exit status: 0 no trouble, 1 trouble, 2 the input could not be used. Assumes 4/4, one tempo, hits on the sixteenth grid.
A drum hidden behind a louder one that fills the same bands (a hi-hat under a snare), or behind one that still rings,
is not judged. The bands are learned from the sound itself, so a WRONG drum sound on the right places passes: the first lines
name the strongest band of each drum, and band_levels.py compares the sound with the original.
"""
import argparse, math, pathlib, statistics
from concurrent.futures import ThreadPoolExecutor
from midi_notes import WORKERS, pitch_name, read_midi, stop
from sound import decibel, load, must_reach, patterns, power, report, source

BANDS = (35, 110), (160, 320), (600, 1200), (1200, 3500), (4500, 8000), (8000, 16000)   # Hz
RATE, AFTER, BEFORE = 44100, (-.004, .045), (-.034, .025)     # windows: start against the grid and length, in seconds
OWN = 8        # dB below its strongest band: a band this strong belongs to the drum
HIT = 7        # dB below its usual hit: real kicks and snares lie above this, the sounds of others below
RISE = 6       # dB above the moment before: something started
COVER = 12     # dB below its usual hit: another drum this loud in all of its bands hides it
SOFT = .85     # of the usual velocity: a softer hit is named as soft
TELL = 4       # dB: with and without the hit must be this far apart in the song, or it cannot decide

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("midi"); parser.add_argument("sound"); parser.add_argument("--bpm", type=float, required=True)
parser.add_argument("--repeat", action="append", required=True); parser.add_argument("--bar1", type=float, default=0)
parser.add_argument("--late", type=float, default=0); parser.add_argument("--tracks", type=lambda text: text.split(","))
parser.add_argument("--song"); parser.add_argument("--only", action="store_true"); parser.add_argument("--export", action="store_true"); parser.add_argument("--all", action="store_true")
args = parser.parse_args()
if args.song and args.export: stop("--song excuses hits that a split of the original lost; your own export has no such excuse. Leave one of the two out")
if args.song and not pathlib.Path(source(args.song)[0]).is_file(): stop(f"cannot read {source(args.song)[0]}")
if args.only and not args.tracks: stop("--only needs --tracks")
groups, cell, drums = [patterns(text) for text in args.repeat], 15 / args.bpm, {}
wanted = sorted({i for repeats in groups for repeat in repeats for i in repeat})
tracks = {name: notes for name, notes in read_midi(args.midi).items() if notes}
for name, notes in tracks.items():
    for start, _, pitch, velocity in notes: drums.setdefault((name, pitch), {})[round((start * 60 / args.bpm - args.late) / cell)] = velocity
velocities, total = drums, sum(map(len, drums.values()))
drums = {key: set(hits) & set(wanted) for key, hits in drums.items() if set(hits) & set(wanted)}
chosen = []
for part in args.tracks or tracks:
    names = [name for name in tracks if name == part] or [name for name in tracks if part in name]
    if len(names) != 1: stop(f"{part}: {len(names)} tracks match; tracks: {', '.join(tracks)}")
    found = [key for key in drums if key[0] == names[0]]; chosen += found
    if not found: stop(f"{names[0]}: no hits in the bars of --repeat") if args.tracks else print(f"not checked, no hits in these bars: {names[0]}")
if not chosen: stop("no hits in the bars of --repeat")
if args.only: drums = {key: drums[key] for key in chosen}

def listen(band):
    """{sixteenth: (sound added there, rise, what still rang, left minus right)} of one band; the first three are of
    the side where more is added"""
    low, high = band
    sides = load(args.sound, args.bar1, f"highpass=f={low},highpass=f={low},lowpass=f={high},lowpass=f={high}", RATE)
    must_reach(sides, last * cell, args.sound, RATE)
    pairs = {i: [[power(side, i * cell + start, length, RATE) for start, length in (AFTER, BEFORE)] for side in sides] for i in wanted}
    return {i: (*max((decibel(now - then), decibel(now) - decibel(then), decibel(then)) for now, then in both),
                decibel(both[0][0] - both[0][1]) - decibel(both[1][0] - both[1][1])) for i, both in pairs.items()}

last = max(max(hits & set(wanted)) for hits in drums.values())
with ThreadPoolExecutor(min(3, WORKERS)) as pool: table = list(pool.map(listen, BANDS))
usual, side = {}, {}
for key, hits in drums.items():
    alone = hits - set().union(*(other for name, other in drums.items() if name != key)); alone = alone if len(alone) > 4 else hits
    usual[key] = [statistics.median(sound[i][0] for i in alone) for sound in table]
    strongest = table[usual[key].index(max(usual[key]))]; side[key] = statistics.median(strongest[i][3] for i in alone)
    if max(usual[key]) < -100: stop(f"{key[0]} {pitch_name(key[1])}: the sound is silent at its hits, check --bar1" + ("" if args.only else "; if this file holds only some of the drums, name them with --tracks and add --only"))

bands_of_song = {}
def in_song(i, cells, hits, false, level):
    """Is the hit at i in the unsplit song? Returns (yes or no, what was measured)"""
    low, high = BANDS[level.index(max(level))]
    if (low, high) not in bands_of_song:
        path, bar1 = source(args.song, args.bar1); bands_of_song[low, high] = load(path, bar1, f"highpass=f={low},highpass=f={low},lowpass=f={high},lowpass=f={high}", RATE); must_reach(bands_of_song[low, high], last * cell, path, RATE)
    loud = lambda k: decibel(sum(power(side, k * cell + AFTER[0], AFTER[1], RATE) for side in bands_of_song[low, high]) / 2)
    if max(map(loud, hits - false), default=0) < -100: stop(f"{args.song}: silent at the hits, check BAR1")
    there, others = loud(i), [[loud(k) for k in cells if k != i and k not in false and (k in hits) == has] for has in (True, False)]
    if min(map(len, others)) < 2: return False, "the song cannot decide: too few repeats " + ("without it" if len(others[0]) > 1 else "with it")
    with_it, without = map(statistics.median, others); text = f"{there:.0f} dB in the song, repeats with it {with_it:.0f}, without {without:.0f}"
    if with_it - without < TELL: return False, "the song cannot decide: " + text
    return there > (with_it + without) / 2, text

trouble, checked, names = [], 0, {}
for key in chosen:
    hits, level = drums[key], usual[key]; own = [k for k in range(len(BANDS)) if level[k] > max(level) - OWN]; checked += len(hits)
    name = f"{key[0]} {pitch_name(key[1])}" if sum(other[0] == key[0] for other in drums) > 1 else key[0]
    names[name] = side[key], BANDS[level.index(max(level))]
    steady = sum(count for repeats in groups for cells in zip(*repeats) if 2 * (count := sum(i in hits for i in cells)) >= len(cells))
    regular = 5 * steady >= len(hits)          # at least a fifth of its hits follow the pattern; if not, it is played freely
    margin = lambda i, bands: min((table[k][i][0] - level[k] for k in bands), default=0)
    strike = velocities[key]; normal = statistics.median(strike[i] for i in hits)
    soft = lambda i: max(0, -40 * math.log10(strike[i] / normal)) if args.export else 0     # dB: how much quieter a low velocity plays at most
    clear = lambda i: [k for k in own if table[k][i][2] < level[k] - HIT]
    starts = lambda i: min(table[k][i][1] for k in own) > RISE
    hidden = set().union(*(other for other_key, other in drums.items() if other_key != key
                                 and (other_key[0] == key[0] or all(usual[other_key][k] > level[k] - COVER for k in own))))
    for repeats in groups:
        for cells in zip(*repeats):
            heard = [margin(i, own) >= -HIT and starts(i) and i not in hidden for i in cells]
            likely = 2 * max(sum(i in hits for i in cells), sum(heard) if regular else 0) >= len(cells)
            false = {i for i in cells if i in hits and i not in hidden and margin(i, clear(i)) < -HIT - soft(i)}
            for i, there in zip(cells, heard):
                if i in false:
                    kind, why = "extra", f"{-margin(i, clear(i)):.0f} dB below its usual hit" + (f"; soft in the MIDI too: velocity {strike[i]}, usually {normal:.0f}" if strike[i] < SOFT * normal else "")
                    if args.song: found, text = in_song(i, cells, hits, false, level); kind, why = "lost by split" if found else kind, f"{why}; {text}"
                    trouble.append((i, name, kind, why))
                elif i in hits: continue
                elif there: trouble.append((i, name, "missing" if likely else "cannot tell", f"in {sum(i in hits for i in cells)} of {len(cells)} repeats of the MIDI, heard in {sum(heard)}; {margin(i, own):+.0f} dB against its usual hit"))
print("left minus right: " + ", ".join(f"{name} {value:+.1f} dB" for name, (value, _) in names.items()))
print("strongest band: " + ", ".join(f"{name} {low}-{high} Hz" for name, (_, (low, high)) in names.items())); raise SystemExit(report(trouble, checked, total, args.all))
