"""Read the notes of a MIDI file. Used by the other scripts here; not a command of its own."""
import bisect, os, struct, sys, traceback

def stop(message): sys.stdout.flush(); print(message, file=sys.stderr); sys.exit(2)       # the reason comes after all that was printed before

def unused(path, replace):
    """A script that writes a file calls this first: an older file stays as it is, unless --replace was given"""
    if os.path.lexists(path) and not replace: stop(f"{path} is there already; nothing was written. Give another name, or --replace to write over it")

def unusable(*error):
    """Python ends with 1 after an error, but 1 means "found something" in these scripts: end with 2 instead."""
    traceback.print_exception(*error); print("the input could not be used, see the last line above", file=sys.stderr)
    sys.stdout.flush(); sys.stderr.flush(); os._exit(2)
sys.excepthook = unusable
WORKERS = int(os.environ.get("CHECK_WORKERS") or max(1, min(6, (os.cpu_count() or 4) - 4)))   # run_checks.py lowers it; other programs use the processor too

def read_midi(path, bends=None):
    """{track name: [(start in beats, length in beats, pitch, velocity), ...]}
    Give an empty dict as `bends` to have it filled with {track name: [(beat, -1 to 1), ...]}, every move of the pitch bend, and, under None,
    with {track name: the places its notes and bends come from}, a place being the number of a track in the file and a MIDI channel."""
    data = open(path, "rb").read()
    if data[:4] != b"MThd": stop(f"{path}: not a MIDI file")
    count, division = struct.unpack(">HH", data[10:14]); position, tracks = 14, {}
    for number in range(count):
        end = position + 8 + struct.unpack(">I", data[position + 4:position + 8])[0]
        i, tick, status, name, notes, open_notes, moves = position + 8, 0, 0, f"track {number}", [], {}, []
        def length():
            nonlocal i
            value = 0
            while True:
                byte = data[i]; i += 1; value = value << 7 | byte & 127
                if byte < 128: return value
        while i < end:
            tick += length()
            if data[i] > 127: status = data[i]; i += 1
            if status == 255:
                kind = data[i]; i += 1; size = length()
                if kind == 3: name = data[i:i + size].decode("utf-8", "replace").strip()
                i += size
            elif status in (240, 247): size = length(); i += size
            elif status >> 4 in (12, 13): i += 1
            else:
                if bends is not None and status >> 4 in (9, 14): bends.setdefault(None, {}).setdefault(name, set()).add((number, status & 15))
                if status >> 4 in (8, 9):
                    pitch = data[i]; begun = open_notes.pop(pitch, None)
                    if begun is not None: notes.append((begun[0] / division, (tick - begun[0]) / division, pitch, begun[1]))
                    if status >> 4 == 9 and data[i + 1]: open_notes[pitch] = tick, data[i + 1]
                elif status >> 4 == 14: moves.append((tick / division, (data[i + 1] << 7 | data[i]) / 8192 - 1))
                i += 2
        tracks.setdefault(name, []).extend(sorted(notes)); position = end
        if bends is not None and moves: bends.setdefault(name, []).extend(moves)
    return tracks

BEND_TOLERANCE = .02  # fraction of a full bend

def bend_step(at, left, right, units_per_beat=1):
    """The value on a short linear bend, strictly between two source points."""
    start, low = left
    end, high = right
    # Subtracting two beat positions can round a span of exactly 0.3 beats up.
    rounding = sys.float_info.epsilon * (abs(start) + abs(end) + 1)
    if start < at < end and end - start <= .3 * units_per_beat + rounding:
        return low + (high - low) * (at - start) / (end - start)
    return None

def slides_of(bends, names, wide):
    """A function (track name, first beat, last beat) -> (lowest, highest), the semitones that the pitch bend adds between the two beats.
    `bends` was filled by read_midi, `wide` is how many semitones a full bend is, or None"""
    moves = {name: sorted(bends[name], key=lambda move: move[0]) for name in names if any(value for _, value in bends.get(name, []))}
    if moves and not wide: stop(f"{', '.join(moves)}: these tracks slide with the pitch bend. Give --bend, the semitones of a full bend that the notes were written for")
    mixed = [name for name in moves if len(bends.get(None, {}).get(name, ())) > 1]
    if mixed: stop(f"{', '.join(mixed)}: a pitch bend, and notes from more than one MIDI channel or from two tracks of this name. Which notes slide is not known: give every channel a track of its own")
    begins = {name: [at for at, _ in one] for name, one in moves.items()}
    def between(name, first, last):
        if name not in moves: return 0, 0
        at = bisect.bisect_right(begins[name], first); before = [moves[name][at - 1][1] if at else 0]      # a track begins without a bend
        values = [value * wide for value in before + [value for _, value in moves[name][at:bisect.bisect_right(begins[name], last)]]]
        return min(values), max(values)
    return between

def pitch_name(pitch): return ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")[pitch % 12] + str(pitch // 12 - 1)
