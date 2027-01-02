"""Bring two songs to the same loudness, and see whether they run together. Used by part_levels.py and voice_overlap.py; not a command of its own."""
import array, math, re, statistics, subprocess
from midi_notes import stop
from sound import RATE, dot, form, load

LOW, TOGETHER = "highpass=f=40,lowpass=f=150,lowpass=f=150", .9     # low tones, where no voice is; how alike they must be (1: the same). 1 ms of shift gives 0.85
MIXED = .5      # so alike in the low tones are no voice and its accompaniment
GATE, PIECE, STEP = -70, .4, .1     # LUFS; seconds: the pieces that the meter measures, and how often
HOP, FAR, OFF, CLEAR, FIT = .005, 40, 2, .3, .2     # seconds: piece of the rhythm, farthest shift looked at; pieces of it that do not matter; how alike two rhythms must be at least, and notes and sound
TIE = .002                                             # so much more alike says nothing about the place
RARE = 7        # or so many spreads above the mean of all shifts: without drums the right place was alike by .18 only, but that was 11 spreads above. Pieces of 15 s and more of songs that have nothing in common reached 5.1

def both_sides(path):
    """ffmpeg makes a sound with one channel 3 dB quieter when it turns it into two, but a DAW plays it at its full level on both sides"""
    return "pan=stereo|c0=c0|c1=c0" if form(path)[1] == 1 else "aformat=channel_layouts=stereo"

def numbers(sound, path):
    """The sound, if it holds numbers only. One NaN makes every sum after it NaN, and a comparison with NaN finds nothing. (The meter below says nan for plain silence, too.)"""
    if not all(math.isfinite(dot(side, side)) for side in sound): stop(f"{path}: holds values that are no numbers (NaN)")
    return sound

def loudness(path, bar1, spans):
    """LUFS of the spans [(first second, last second), ...] taken together as one piece of music (ITU-R BS.1770)"""
    cut = f"atrim=start={bar1}" if bar1 >= 0 else f"adelay=delays={round(-bar1 * 48000)}S:all=1"
    done = subprocess.run(["ffmpeg", "-v", "error", "-nostats", "-i", path, "-af", f"aresample=48000,{both_sides(path)},{cut},asetpts=PTS-STARTPTS,ebur128=metadata=1:framelog=quiet,ametadata=print:key=lavfi.r128.M:file=-",
                           "-f", "null", "-"], capture_output=True, text=True)
    if done.returncode: stop(f"cannot read {path}: {done.stderr.strip()[-300:]}")
    found = [float(value) for value in re.findall(r"^lavfi\.r128\.M=(-?[\d.]+|-?inf|nan)$", done.stdout, re.M)]; end = max(last for _, last in spans)
    if len(found) * STEP < end - .15: stop(f"{path}: ends {len(found) * STEP:.1f} s after bar 1, but {end:.1f} s is needed")
    loud = [10 ** (level / 10) for at, level in enumerate(found, 1) if level > GATE and any(first + PIECE - .05 <= at * STEP <= last + .05 for first, last in spans)]
    if not loud: stop(f"{path}: silent in these bars")
    gate = statistics.fmean(loud) / 10; return 10 * math.log10(statistics.fmean(value for value in loud if value > gate))

def low_tones(one, other):
    """Sums of the products of the low tones of two files: one with the other, and each with itself"""
    a, b = load(*one, LOW), load(*other, LOW); size = min(len(a[0]), len(b[0]))
    return [sum(dot(x[:size], y[:size]) for x, y in pairs) for pairs in (zip(a, b), zip(a, a), zip(b, b))]

def only_a_voice(voice, rest):
    """Stop if a file that should hold a voice alone holds the rest too, such as the whole song or the finished mix"""
    both, its, whole = low_tones(voice, rest)
    if its * whole > 0 and both / math.sqrt(its * whole) > MIXED: stop(f"{voice[0]} has the low tones of {rest[0]} too: it is no voice alone")

def same_recording(song, other):
    """dB by which `other`, the song without its voice, has to be raised to lie in the song. Stops if it is another recording or begins elsewhere."""
    both, mine, its = low_tones(song, other)
    if not mine * its > 0: stop(f"{other[0] if mine > 0 else song[0]} is silent, or holds values that are no numbers")
    alike = both / math.sqrt(mine * its)
    if alike < TOGETHER: stop(f"{other[0]} does not run together with {song[0]}: the low tones are alike by {alike:.2f}, {TOGETHER} is needed. Check BAR1 of both")
    return 20 * math.log10(both / its)

def rhythm(sound):
    """How much louder each piece is than the one before, smoothed over four pieces: a shift that lies between two pieces is then seen as well"""
    hop = round(HOP * RATE); loud = [sum(dot(side[i:i + hop], side[i:i + hop]) for side in sound) for i in range(0, len(sound[0]) - hop + 1, hop)]
    floor = sum(loud) / max(1, len(loud)) * 1e-4
    if not floor > 0: return array.array("f")
    levels = [math.log(value + floor) for value in loud]; rises = [max(0, after - before) for before, after in zip(levels, levels[1:])]; rises = [a + 2 * b + 2 * c + d for a, b, c, d in zip(rises, rises[1:], rises[2:], rises[3:])]; middle = statistics.fmean(rises)
    return array.array("f", (value - middle for value in rises))

def rhythm_of(starts, size):
    """What rhythm() would show for a short, loud sound at each of these seconds"""
    found = array.array("f", bytes(4 * size))
    for start in starts:
        for back, much in ((4, 1), (3, 2), (2, 2), (1, 1)):
            at = round(start / HOP) - back
            if 0 <= at < size: found[at] = max(found[at], much)
    middle = statistics.fmean(found) if size else 0; return array.array("f", (value - middle for value in found))

def shifted(one, other, lag=0):
    """How alike two rhythms are if `one` is taken `lag` pieces later"""
    a, b = (one[lag:], other) if lag >= 0 else (one, other[-lag:]); size = min(len(a), len(b)); a, b = a[:size], b[:size]
    return dot(a, b) / math.sqrt(dot(a, a) * dot(b, b) + 1e-12)

def runs_with(one, other, name, against):
    """Stop if two rhythms fit better with one of them shifted. A shift of whole bars is found too, as long as the song does not repeat itself exactly: where a shift fits no better than the files as given, they stay as given."""
    def alike(lag): return shifted(one, other, lag)
    reach = max(0, min(round(FAR / HOP), min(len(one), len(other)) // 2)); every = [alike(lag) for lag in range(-reach, reach + 1)]; best = 0 if alike(0) > max(every) - TIE else every.index(max(every)) - reach
    if reach == 0 or max(every) <= min(CLEAR, statistics.fmean(every) + RARE * statistics.pstdev(every)): stop(f"{name} and {against} have no rhythm in common, so nobody can say whether they run together" + (f" ({alike(best):.2f})" if reach > 0 else ""))
    if abs(best) > OFF: stop(f"{name} does not run together with {against}: it comes {abs(best) * HOP:.2f} s too {'late' if best > 0 else 'early'} (alike by {alike(best):.2f} if it is moved, {alike(0):.2f} as given). Check BAR1 of both")
    return alike(best)
