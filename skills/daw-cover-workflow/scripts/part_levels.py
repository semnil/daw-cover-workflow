"""Is a part louder than in the original, at the pitches of its own notes? Every part of a mix is looked at by itself. Needs Python 3 and ffmpeg.

usage: part_levels.py song.wav[@BAR1] no-voice.wav[@BAR1] mix.wav[@BAR1] --midi song.mid --parts FOLDER[@BAR1] --bpm 120
                      [--voice TRACK,TRACK] [--tracks NAME,NAME] [--bars 9-40] [--limit DB]
Use it when the parts have their sounds and levels, before the whole is played to anyone. band_levels.py adds up all that sounds in a wide
band, so one thin, high part that is far too loud does not show there. It covers the voice all the same.
song.wav      the original BEFORE IT IS SPLIT, with its voice
no-voice.wav  the same recording without the voice, from any separation, at any level. A separation takes away some of the other sounds
              too, so a part that is louder than in this file only is marked, but not listed. For a song that nobody sings give song.wav again
mix.wav       our mix, without a voice. It is brought to the loudness of no-voice.wav, both measured from bar 1 to the last note
--parts       a folder with the parts that mix.wav was made of, one file for each track, named like the track in the MIDI file (.flac or .wav).
              They tell which overtones a part is heard by and what else sounds there; their own level does not matter
--voice       the tracks that hold the sung melody. Notes at the pitch that is being sung are left out
--tracks      look at these parts only. --bars: at the notes in these bars only
--limit       dB, default 2.5
BAR1 is where bar 1 begins in the file, in seconds. 4/4 and one tempo.
For each note: the sound within half a semitone of its pitch and of its overtones 2 to 8, up to 7.6 kHz, as far as the part makes them and all the rest
of our mix is 4 dB weaker there. A note without such a place cannot be told; it is counted under "shared" if another part plays the same pitch then,
or under "covered". "voice" counts the notes at the pitch that is sung. Tracks that play the same notes are judged together, as one part (A + B).
"song" and "no voice" are our mix minus the original in dB, the middle of all judged notes. A voice in the song can only make the first too small,
what the separation took away can only make the second too large. So a part is listed (LOUDER) when both are above the limit.
"no voice only": above the limit against no-voice.wav, but not against the song. The voice sounds at the same pitch or an octave or more below, or the separation
took the part away: nobody can say without listening. A voice that sings the same tune some octaves below does that.
Not judged, and without numbers: a part with fewer than 12 judged notes, or with all of them in 3 bars ("few"), and one that has less than 40 % of its sound at the
pitches of its notes ("no pitch", such as noise and most drums). The sound at one pitch says nothing about those: a low effect that slides
in the original can come out many dB louder although it is not, over its whole range. Compare them with hit_balance.py, short_sounds.py
and band_levels.py.
The limit comes from one song: the original against its own repeats stayed below 2.1 dB, and 2 of the 28 parts that were accepted by ear
are above 2.5 dB. A part that is listed is a candidate: listen before you change what was accepted.
Not found: of 27 parts set to the level of the original, 15 were listed when they were raised by 3 dB, 21 by 4 dB, 25 by 6 dB, and none by 2 dB.
Least sure are echoes, and parts that make much of the whole: it gets louder with them, so a part raised by 6 dB can show 4. Not found either:
a part too loud in a few bars only (use --bars), one of several that play the same notes (about half of it is seen), one that is too quiet
(read the minus numbers), and a wrong tone colour. Louder at its pitches can also be another tone colour: look at the overtones before you turn the whole part
down. It takes about 40 s for a song of 4.5 minutes with 60 parts.
Exit status: 0 no part is louder, 1 at least one is, 2 the input could not be used, such as a --bpm with which the notes do not fall on the
sounds of the parts, or a part named with --tracks could not be judged, even if another one is louder (the table still says LOUDER).
"""
import sys; sys.dont_write_bytecode = True
import argparse, array, functools, math, os, statistics
from equal_loud import FIT, loudness, numbers, rhythm, rhythm_of, runs_with, same_recording, shifted
from midi_notes import read_midi, stop
from sound import RATE, bars_of, decibel, dot, hertz, load, must_reach, source, spread_out

SIZES, SKIP, TAIL = (1280, 2560, 5120), .005, .05        # samples measured of a note, the longest that fits; seconds left out at its start, and added after its end
OVERTONES, NEAR, TOP = 8, .03, .475                      # of a note; half of the width as a ratio; highest frequency as a share of the samples in a second
REST, DROP, TONE = -4, 20, .4                            # dB: how much weaker all the rest must be; overtones that much weaker than the strongest do not count; share of a part at its pitches
FEW, BARS, SAME, LATE = 12, 4, .5, 1 / 32                # notes, and bars they must lie in, to be judged; share of the notes of the longer track that two tracks have in common to be one part; bars: as good as the same start

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("song"); parser.add_argument("without"); parser.add_argument("mix"); parser.add_argument("--midi", required=True); parser.add_argument("--parts", required=True)
parser.add_argument("--bpm", type=float, required=True); parser.add_argument("--voice", default=""); parser.add_argument("--tracks"); parser.add_argument("--bars", type=bars_of); parser.add_argument("--limit", type=float, default=2.5)
args = parser.parse_args()
if not args.bpm > 0 or not args.limit > 0: stop("--bpm and --limit must be above 0")
beat, tracks, (folder, parts_bar1) = 60 / args.bpm, read_midi(args.midi), source(args.parts); song, without, mix = map(source, (args.song, args.without, args.mix))
def named(text): return [name for name in text.split(",") if name]
for name in named(args.voice) + named(args.tracks or ""): tracks.get(name) or stop(f"no notes in {name}; tracks: {', '.join(name for name in tracks if tracks[name])}")
if not os.path.isdir(folder): stop(f"{folder}: not a folder")
files = {name: path for name in tracks for path in (os.path.join(folder, name + end) for end in (".wav", ".flac")) if tracks[name] and os.path.isfile(path)}
for name in named(args.tracks or ""): name in files or stop(f"{folder} has no {name}.flac or {name}.wav")
missing = [name for name in tracks if tracks[name] and name not in files and name not in named(args.voice)]; names = [name for name in files if name not in named(args.voice)]
if not names: stop(f"{folder}: no file is named like a track of {args.midi}")

starts = {name: {(round(start / 4 / LATE), pitch) for start, _, pitch, _ in tracks[name]} for name in names}; groups = []
for name in names:                                       # tracks with the same notes are one part
    fits = [group for group in groups if any(len(starts[name] & starts[other]) >= SAME * max(len(starts[name]), len(starts[other])) for other in group)]
    groups = [group for group in groups if group not in fits] + [[other for group in fits for other in group] + [name]]
groups.sort(key=lambda group: names.index(group[0])); everything = [(start, start + length, pitch, number) for number, group in enumerate(groups) for name in group for start, length, pitch, _ in tracks[name]]
voice = [(start, start + length, pitch, -1) for name in named(args.voice) for start, length, pitch, _ in tracks[name]]
wanted = [group for group in groups if not args.tracks or set(group) & set(named(args.tracks))]

end = max(last for _, last, *_ in everything) * beat
raise_song = same_recording(song, without); ours = loudness(*without, [(0, end)]) + raise_song - loudness(*mix, [(0, end)]); sounds = [numbers(load(*one), one[0]) for one in (song, without, mix)]
for sound, (path, _) in zip(sounds, (song, without, mix)): must_reach(sound, max(start for start, *_ in everything) * beat, path)
runs_with(rhythm(sounds[2]), rhythm(sounds[1]), mix[0], without[0]); GAINS = [1, 10 ** (raise_song / 20), 10 ** (ours / 20)]

@functools.lru_cache(None)
def table(size): turn = 2 * math.pi / size; return [1 - math.cos(turn * (i + .5)) for i in range(size)], [math.cos(turn * i) for i in range(size)], [math.sin(turn * i) for i in range(size)]
@functools.lru_cache(None)
def waves(size, k):
    hann, even, odd = table(size); at = [k * i % size for i in range(size)]; return array.array("f", map(float.__mul__, hann, map(even.__getitem__, at))), array.array("f", map(float.__mul__, hann, map(odd.__getitem__, at)))
def spectrum(sound, first, size, places):
    """Both sides at these frequencies, as plain numbers, so that sounds can be added and taken away"""
    cuts = [side[first:first + size] for side in sound]; cuts = [cut if len(cut) == size else cut + array.array("f", bytes(4 * (size - len(cut)))) for cut in cuts]
    return [dot(cut, wave) * 2 / size for cut in cuts for k in places for wave in waves(size, k)]
def same_pitch(start, last, pitch, others): return any(key == pitch and begin < last and start < stopped for begin, stopped, key, _ in others)

def solve(rows):
    """Gauss elimination: [[a, b, ..., result], ...] -> the unknowns; a part that is silent gets 0"""
    size = len(rows)
    for k in range(size):
        best = max(range(k, size), key=lambda n: abs(rows[n][k])); rows[k], rows[best] = rows[best], rows[k]
        if abs(rows[k][k]) < 1e-12: rows[k] = [float(n == k) for n in range(size)] + [0.0]; continue
        for n in range(size):
            if n != k: factor = rows[n][k] / rows[k][k]; rows[n] = [a - factor * b for a, b in zip(rows[n], rows[k])]
    return [rows[k][-1] / rows[k][k] for k in range(size)]

def listen(group):
    """(tracks, notes, gains, tone, [(our mix minus the song, minus the song without voice, bar), ...], [shared, covered, voice], how well notes and sound run together)"""
    number, parts, notes, cells, left = groups.index(group), [numbers(load(files[name], parts_bar1), files[name]) for name in group], {}, [], [0, 0, 0]
    for name, part in zip(group, parts):
        must_reach(part, max(start for start, *_ in tracks[name]) * beat, files[name])
    beats = [(rhythm(part), name) for name, part in zip(group, parts)]; fit = max(shifted(one, rhythm_of([start * beat for start, *_ in tracks[name]], len(one)), lag) for one, name in beats for lag in range(-3, 4))
    for name in group:
        for start, length, pitch, _ in tracks[name]:
            if not args.bars or int(start // 4) + 1 in args.bars: notes.setdefault((round(start / 4 / LATE), pitch), (start, start + length, pitch))
    others, whole, its = [note for note in everything if note[3] != number], {}, 0
    for start, last, pitch in sorted(notes.values()):
        if same_pitch(start, last, pitch, voice): left[2] += 1; continue
        size = max((size for size in SIZES if size <= ((last - start) * beat + TAIL) * RATE), default=SIZES[0]); first, hz, one = round((start * beat + SKIP) * RATE), hertz(pitch), []
        for overtone in range(1, OVERTONES + 1):
            low, high = (overtone * hz * (1 + side) * size / RATE for side in (-NEAR, NEAR)); places = sorted({*range(math.ceil(low), math.floor(high) + 1), round(overtone * hz * size / RATE)})
            if places[-1] > TOP * size: break
            one.append([spectrum(sound, first, size, places) for sound in (*sounds, *parts)])
            its += sum(dot(part, part) for part in one[-1][3:])
        cells.append((start, last, pitch, one)); whole[round(start / 4 / LATE)] = max(whole.get(round(start / 4 / LATE), (0, 0)), (size, first))
    all_its = sum(dot(cut, cut) * 2 / size for size, first in whole.values() for part in parts for side in part for cut in (array.array("f", map(float.__mul__, table(size)[0], side[first:first + size])),))   # all that sounds then, once for each chord
    count = len(parts); rows = [[sum(dot(one[3 + i], one[3 + k] if k < count else one[2]) for *_, note in cells for one in note) for k in range(count + 1)] for i in range(count)]; gains = solve(rows); found = []
    for start, last, pitch, note in cells:
        places = []
        for heard in note:
            part = [sum(map(float.__mul__, gains, values)) for values in zip(*heard[3:])]; rest = list(map(float.__sub__, heard[2], part)); places.append((dot(part, part), dot(rest, rest), *(dot(sound, sound) for sound in heard[:3])))
        top = max((part for part, *_ in places), default=0); clear = [(one, two, three) for part, rest, one, two, three in places if part > max(1e-12, top * 10 ** (-DROP / 10)) and rest <= part * 10 ** (REST / 10)]
        if not clear: left[0 if same_pitch(start, last, pitch, others) else 1] += 1; continue
        one, two, three = (decibel(sum(values) * gain ** 2) for values, gain in zip(zip(*clear), GAINS)); found.append((three - one, three - two, int(start // 4)))
    return group, len(notes), gains, its / all_its if all_its > 0 else 0, found, left, fit

results = spread_out(listen, wanted); fits = [fit for *_, fit in results if fit]
if fits and statistics.median(fits) < FIT: stop(f"the notes of {args.midi} do not begin where the parts do (alike by {statistics.median(fits):.2f}, {FIT} is needed): check --bpm, and that bar 1 is the same in both")
print(f"no-voice.wav raised by {raise_song:+.1f} dB and our mix by {ours:+.1f} dB, both as loud as the song then\n{'part':46s} notes judged shared covered voice  in mix    song  no voice")
loud, judged, unsure = [], 0, []
for group, notes, gains, tone, found, left, _ in results:
    name = " + ".join(group); known = bool(found) and tone >= TONE and len(found) >= FEW and len({bar for *_, bar in found}) >= BARS; gaps = [statistics.median(values) for values in list(zip(*found))[:2]]; judged += known
    why = "" if known else "nothing heard there" if not any(gains) else "no pitch" if tone < TONE else "few" if found else "no note is clear" if notes else "no note here"
    shown = [f"{gap:+.1f}" if known else "" for gap in gaps or ("", "")]; level = decibel(statistics.fmean(gain * gain for gain in gains)) if any(gains) else None
    if known and min(gaps) > args.limit: loud.append(name); why = "LOUDER"
    elif known and gaps[1] > args.limit: why = "no voice only"
    elif not known: unsure.append(name)
    print(f"{name:46s} {notes:5d} {len(found):6d} {left[0]:6d} {left[1]:7d} {left[2]:5d} {'' if level is None else f'{level:+.1f}':>7s} {shown[0]:>7s} {shown[1]:>9s}  {why}".rstrip())
if missing: print(f"no sound file, not looked at: {', '.join(missing)}")
if not judged: stop("no part could be judged")
print(f"{judged} parts judged, {len(loud)} more than {args.limit:g} dB louder than the original at their own notes" + (f": {', '.join(loud)}" if loud else "") + f"; {len(unsure)} could not be judged")
if args.tracks and unsure: stop(f"could not be judged: {', '.join(unsure)}")
raise SystemExit(1 if loud else 0)
