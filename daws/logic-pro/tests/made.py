"""What the tests need: folders with the outer shape of a Logic Pro project, a short sound that is calculated here, and a way to run a script.
No file of Logic Pro is copied: the data of a made-up project is only a placeholder."""
import array, math, pathlib, plistlib, subprocess, sys, tempfile, unittest, wave

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "daw-cover-workflow-for-logic-pro"
SCRIPTS = SKILL / "scripts"


def project(path, audio={}, listed=(), unused=()):
    """path.logicx with one saved state. audio: {name: bytes} in the project; listed, unused: what the project says about them"""
    state = path / "Alternatives" / "000"; state.mkdir(parents=True); sounds = path / "Media" / "Audio Files"
    if audio: sounds.mkdir(parents=True)
    for name, content in audio.items(): (sounds / name).write_bytes(content)
    (state / "MetaData.plist").write_bytes(plistlib.dumps({"BeatsPerMinute": 120., "AudioFiles": [f"Audio Files/{name}" for name in listed], "UnusedAudioFiles": [f"Audio Files/{name}" for name in unused]}))
    (state / "ProjectData").write_bytes(b"placeholder"); return path

def tone(path, hertz=440, seconds=1., rate=16000):
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1); out.setsampwidth(2); out.setframerate(rate)
        out.writeframes(array.array("h", (round(9000 * math.sin(2 * math.pi * hertz * i / rate)) for i in range(round(seconds * rate)))).tobytes())
    return path


class Case(unittest.TestCase):
    """make() writes the files of a class into self.d, a folder that is deleted at the end"""
    @classmethod
    def setUpClass(cls):
        cls._folder = tempfile.TemporaryDirectory(prefix="daw-cover-tests-"); cls.addClassCleanup(cls._folder.cleanup); cls.d = pathlib.Path(cls._folder.name).resolve(); cls.make()

    @classmethod
    def make(cls): pass

    def expect(self, status, script, *words, says=(), never=(), **more):
        """The script ends with this status and says these words. An error of Python itself may only appear with 2, the input could not be used"""
        done = subprocess.run([sys.executable, "-B", str(SCRIPTS / script), *map(str, words)], capture_output=True, text=True, timeout=300, **more); text = done.stdout + done.stderr
        self.assertEqual(done.returncode, status, f"{script} {' '.join(map(str, words))}\n{text[-3000:]}")
        if status != 2: self.assertNotIn("Traceback", text)
        for word in [says] if isinstance(says, str) else says: self.assertIn(word, text)
        for word in [never] if isinstance(never, str) else never: self.assertNotIn(word, text)
        return text
