"""What the tests need: MIDI files and sounds that are calculated here, and a way to run a script.
Nothing in the tests comes from a recording, from a DAW or from its library."""
import array, functools, math, pathlib, random, struct, subprocess, sys, tempfile, unittest, wave

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "daw-cover-workflow"
SCRIPTS = SKILL / "scripts"
BPM, BEAT, RATE = 120, .5, 16000        # every made-up song is in 4/4 at 120 BPM: a bar lasts 2 s


# MIDI

def number(value):
    out = [value & 127]; value >>= 7
    while value: out.insert(0, value & 127 | 128); value >>= 7
    return bytes(out)

def midi(path, tracks, bends={}):
    """tracks: {name: [(start, length, pitch[, velocity]), ...]} in beats; bends: {name: [(beat, -1 to 1), ...]}"""
    out = b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), 480)
    for name, notes in tracks.items():
        events = [(round((s + l) * 480), 0, bytes((0x80, p, 0))) for s, l, p, *_ in notes] + [(round(s * 480), 2, bytes((0x90, p, *(v or [100])))) for s, _, p, *v in notes]
        for beat, turn in bends.get(name, []): value = min(16383, round((turn + 1) * 8192)); events.append((round(beat * 480), 1, bytes((0xe0, value & 127, value >> 7))))
        title = name.encode("utf-8")
        body, now = b"\0\xff\x03" + number(len(title)) + title, 0
        for at, _, data in sorted(events): body += number(at - now) + data; now = at
        body += b"\0\xff\x2f\0"; out += b"MTrk" + struct.pack(">I", len(body)) + body
    pathlib.Path(path).write_bytes(out); return path


# Sound. An event is (second, wave, left, right)

@functools.lru_cache(maxsize=None)
def tone(pitch, seconds, overtones=3, fall=0., rate=RATE):
    """fall: dB per second"""
    hz, size = 440 * 2 ** ((pitch - 69) / 12), round(seconds * rate); edge = rate / 200
    return array.array("d", (min(1, i / edge, (size - i) / edge) * 10 ** (-fall * i / rate / 20) * sum(math.sin(2 * math.pi * hz * h * i / rate) / h for h in range(1, overtones + 1)) for i in range(size)))

@functools.lru_cache(maxsize=None)
def noise(seconds, fall, dull=0., seed=1, rate=RATE):
    """dull: 0 keeps the highs, near 1 leaves only lows; below 0 leaves only highs"""
    dice, out, last = random.Random(seed), array.array("d"), 0.
    for i in range(round(seconds * rate)):
        x = dice.uniform(-1, 1); last += (1 - abs(dull)) * (x - last); out.append((x - last if dull < 0 else last if dull else x) * min(1, i / 8) * 10 ** (-fall * i / rate / 20))
    return out

def play(notes, left=.2, right=None, overtones=3, fall=0., shift=0, longer=0., change={}, without=(), rate=RATE):
    """The notes of a track as tones. change: {number of the note: dB}, without: numbers of notes that are left out"""
    right = left if right is None else right; events = []
    for k, (s, l, p, *_) in enumerate(notes):
        if k not in without: gain = 10 ** (change.get(k, 0) / 20); events.append((s * BEAT, tone(p + shift, (l + longer) * BEAT, overtones, fall, rate), left * gain, right * gain))
    return events

def strike(notes, wave_of, left=.3, right=None, change={}, without=()):
    """The notes of a drum as copies of one wave"""
    right = left if right is None else right
    return [(s * BEAT, wave_of, left * 10 ** (change.get(k, 0) / 20), right * 10 ** (change.get(k, 0) / 20)) for k, (s, *_) in enumerate(notes) if k not in without]

def louder(events, decibel): gain = 10 ** (decibel / 20); return [(at, one, left * gain, right * gain) for at, one, left, right in events]

def write(path, events, seconds=32., lead=0., rate=RATE, channels=2):
    """lead: seconds of silence before the first bar; below 0 the file begins that much later"""
    size = round(seconds * rate); sides = [array.array("d", bytes(8 * size)) for _ in range(channels)]
    for at, one, *levels in events:
        first = round((at + lead) * rate)
        for side, level in zip(sides, levels):
            if not level: continue
            for i in range(max(0, -first), min(len(one), size - first)): side[first + i] += level * one[i]
    with wave.open(str(path), "wb") as out:
        out.setnchannels(channels); out.setsampwidth(2); out.setframerate(rate)
        out.writeframes(array.array("h", (max(-32767, min(32767, round(x * 32767))) for frame in zip(*sides) for x in frame)).tobytes())
    return path


# A small song: 16 bars, the same four bars four times

def again(one, times, beats): return [(s + k * beats, *rest) for k in range(times) for s, *rest in one]

LEAD = again([(k, .8, p) for k, p in enumerate((60, 62, 64, 65, 67, 65, 64, 62, 60, 64, 67, 72, 71, 67, 64, 62))], 4, 16)
CHORD = again([(0, 1.8, p) for p in (48, 52, 55)] + [(4, 1.8, p) for p in (53, 57, 60)], 8, 8)
BASS = again([(k, .8, 36 if k < 4 else 41) for k in range(8)], 8, 8)
KICK, SNARE = again([(0, .2, 36), (2, .2, 36)], 16, 4), again([(1, .2, 38), (3, .2, 38)], 16, 4)
HAT = again([(k / 2, .2, 42) for k in range(8)], 16, 4)
SONG = {"lead": LEAD, "chord": CHORD, "bass": BASS, "kick": KICK, "snare": SNARE, "hat": HAT}


# Running a script

class Case(unittest.TestCase):
    """make() writes the files of a class into self.d, a folder that is deleted at the end"""
    @classmethod
    def setUpClass(cls):
        cls._folder = tempfile.TemporaryDirectory(prefix="daw-cover-tests-"); cls.addClassCleanup(cls._folder.cleanup); cls.d = pathlib.Path(cls._folder.name).resolve(); cls.make()

    @classmethod
    def make(cls): pass

    def run_script(self, script, *words, **more):
        done = subprocess.run([sys.executable, "-B", str(SCRIPTS / script), *map(str, words)], capture_output=True, text=True, timeout=300, **more); return done.returncode, done.stdout + done.stderr

    def expect(self, status, script, *words, says=(), never=(), **more):
        """The script ends with this status and says these words. An error of Python itself may only appear with 2, the input could not be used"""
        got, text = self.run_script(script, *words, **more)
        self.assertEqual(got, status, f"{script} {' '.join(map(str, words))}\n{text[-3000:]}")
        if status != 2: self.assertNotIn("Traceback", text)
        for word in [says] if isinstance(says, str) else says: self.assertIn(word, text)
        for word in [never] if isinstance(never, str) else never: self.assertNotIn(word, text)
        return text
