"""Scripts that look into the folder of a Logic Pro project, on folders that are made in made.py"""
import os
from made import Case, project, tone


class Projects(Case):
    """project_audio, take_bounce"""
    @classmethod
    def make(cls):
        d = cls.d; a = b"x" * 1000
        project(d / "clean.logicx", {"a.wav": a}, ["a.wav"]); project(d / "rest.logicx", {"a.wav": a, "b.wav": a, "c.wav": a}, ["a.wav"], ["b.wav"])

    def test_project_audio_all_used(self): self.expect(0, "project_audio.py", self.d / "clean.logicx", says="1 used")
    def test_project_audio_left_over(self): self.expect(1, "project_audio.py", self.d / "rest.logicx", says=("1 used", "1 unused but registered", "1 not registered"))
    def test_project_audio_a_file_that_may_go(self): self.expect(0, "project_audio.py", self.d / "rest.logicx", "--delete", "c.wav", says="1 of 1 may be deleted"); self.assertTrue((self.d / "rest.logicx/Media/Audio Files/c.wav").exists())
    def test_project_audio_a_file_in_use(self): self.expect(1, "project_audio.py", self.d / "rest.logicx", "--delete", "a.wav", says="NO, KEEP IT")
    def test_project_audio_no_such_file(self): self.expect(2, "project_audio.py", self.d / "rest.logicx", "--delete", "d.wav", never="may be deleted  ")

    def test_take_bounce(self):
        song = project(self.d / "bounce.logicx", {"bass_bip.wav": b"old"}); folder = song / "Media/Audio Files"; temporary = {**os.environ, "TMPDIR": str(self.d)}
        self.expect(2, "take_bounce.py", "take", song, f"bass={self.d / 'early.wav'}", "--minutes", .02, says="start was not run", env=temporary); self.expect(0, "take_bounce.py", "start", song, env=temporary)
        self.expect(2, "take_bounce.py", "take", song, f"bass={self.d / 'old.wav'}", "--minutes", .02, says="no new sound of bass", env=temporary); self.assertFalse((self.d / "old.wav").exists())
        tone(folder / "bass_bip_1.wav"); self.expect(0, "take_bounce.py", "take", song, f"bass={self.d / 'new.wav'}", "--minutes", .2, env=temporary); self.assertEqual((self.d / "new.wav").read_bytes(), (folder / "bass_bip_1.wav").read_bytes())
