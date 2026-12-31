"""Scripts that read only MIDI files and lists"""
import made


class Clashes(made.Case):
    @classmethod
    def make(cls):
        made.midi(cls.d / "good.mid", {"line": [(0, 1, 64), (4, 1, 67)], "chord": [(0, 8, 48), (0, 8, 55)]})
        made.midi(cls.d / "rub.mid", {"line": [(0, 1, 64), (4, 1, 71)], "chord": [(0, 8, 48), (0, 8, 55)]})
        made.midi(cls.d / "voices.mid", {"line": [(0, 1, 60)], "voice": [(0, 1, 62)]})

    def test_no_clash(self): self.expect(0, "clashes.py", self.d / "good.mid", "--check", "line", "--key", "C", says="0 rub")
    def test_a_semitone(self): self.expect(1, "clashes.py", self.d / "rub.mid", "--check", "line", "--key", "C", says=("1 rub", "B4", "at 2:0", "against C of chord"))
    def test_two_voices_a_whole_tone_apart(self): self.expect(1, "clashes.py", self.d / "voices.mid", "--check", "line", "--key", "C", "--voices", "voice", says="a whole tone")
    def test_no_such_track(self): self.expect(2, "clashes.py", self.d / "good.mid", "--check", "guide", "--key", "C")

    def test_utf8_track_name_length_in_bytes(self):
        for name, size in (("\u00e9" * 63 + "a", b"\x7f"), ("\u00e9" * 64, b"\x81\x00")):
            with self.subTest(bytes=len(name.encode())):
                path = made.midi(self.d / "named.mid", {name: [(0, 1, 71)], "backing": [(0, 1, 60)]})
                self.assertIn(b"\xff\x03" + size + name.encode(), path.read_bytes())
                self.expect(1, "clashes.py", path, "--check", name, "--key", "C", says="1 rub")


class CountNotes(made.Case):
    @classmethod
    def make(cls):
        made.midi(cls.d / "guide.mid", {"guide": made.LEAD}); (cls.d / "right.csv").write_text("bar,bars,sounds\n1,2,8\n3,2,8\n5,2,8\n"); (cls.d / "wrong.csv").write_text("bar,bars,sounds\n1,2,8\n3,2,9\n5,2,8\n")

    def test_every_line_has_its_notes(self): self.expect(0, "count_notes.py", self.d / "guide.mid", self.d / "right.csv")
    def test_one_note_is_missing(self): self.expect(1, "count_notes.py", self.d / "guide.mid", self.d / "wrong.csv", says="9")
    def test_no_list(self): self.expect(2, "count_notes.py", self.d / "guide.mid", self.d / "none.csv")


class SameMidi(made.Case):
    @classmethod
    def make(cls):
        made.midi(cls.d / "source.mid", made.SONG); made.midi(cls.d / "exported.mid", dict(reversed(made.SONG.items())))
        made.midi(cls.d / "lost.mid", {**made.SONG, "bass": made.BASS[:-1]}); made.midi(cls.d / "short.mid", {**made.SONG, "lead": [(s, l / 2, p) for s, l, p in made.LEAD]})

    def test_the_order_of_the_tracks_does_not_matter(self): self.expect(0, "same_midi.py", self.d / "exported.mid", self.d / "source.mid")

    def test_transferred_notes_appear_once_on_the_intended_midi_track(self):
        short, held = made.LEAD[::2], made.LEAD[1::2]
        expected = made.midi(self.d / "intended.mid", {"short": short, "held": held})
        for label, notes, status in (("split", held, 0), ("doubled", held + short[:1], 1),
                                     ("misplaced", held[1:] + short[:1], 1)):
            with self.subTest(label=label):
                moved = made.midi(self.d / (label + ".mid"), {"held": notes, "short": short})
                self.expect(status, "same_midi.py", moved, expected,
                            says="only in the exported file" if status else "the same as the sources")

    def test_a_lost_note(self): self.expect(1, "same_midi.py", self.d / "lost.mid", self.d / "source.mid", says="bass")
    def test_shorter_notes(self): self.expect(1, "same_midi.py", self.d / "short.mid", self.d / "source.mid", says="lead")
    def test_not_a_midi_file(self): (self.d / "junk.mid").write_bytes(b"junk"); self.expect(2, "same_midi.py", self.d / "junk.mid", self.d / "source.mid", says="not a MIDI file")
