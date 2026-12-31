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


class GuideRepeats(made.Case):
    def compare(self, status, notes, *starts, pickup=1, length=3, tolerance=(.2, .05), **more):
        path = made.midi(self.d / "line.mid", {"guide": notes, "other": [(4, 1, 60)]})
        return self.expect(status, "guide_repeats.py", path, "--track", "guide", "--starts", *starts,
                           "--length", length, "--pickup", pickup, "--tolerance", *tolerance, **more)

    def test_matching_pickups_and_body_ignore_the_end_boundary(self):
        notes = [(at + offset, .2, 60) for at in (4, 12, 20) for offset in (-1, 0, 2)]
        text = self.compare(0, notes + [(7, 1, 62)], 4, 12, 20,
                            says=("pickup 1, body 2", "12 vs 20", "3 pairs"))
        self.assertEqual(text.count("3 pairs"), 6)

    def test_pair_by_time_even_when_pitch_changes_and_test_a_narrower_window(self):
        self.compare(1, [(4, .5, 61), (12.125, .75, 64)], 4, 12,
                     says=("start +0.125", "pitch +3", "duration +0.25", "only 4", "only 12.125"))

    def test_maximize_pairs_before_minimizing_distance(self):
        self.compare(1, [(4.2, .1, 60), (4.4, .1, 62), (12, .1, 62), (12.25, .1, 60)], 4, 12,
                     says=("2 pairs", "pitch +2", "pitch -2"))

    def test_an_extra_attack_cannot_serve_two_notes(self):
        self.compare(1, [(4, .05, 60), (4.1, .05, 62), (12.1, .05, 60)], 4, 12,
                     says=("only 4 ", "pitch -2"), never="only 4.1 ")

    def test_tie_is_unresolved_and_no_pitch_tiebreak_is_used(self):
        self.compare(1, [(4, .05, 60), (4.2, .05, 62), (12.1, .05, 62)], 4, 12,
                     says="ambiguous")

    def test_ambiguity_survives_skipping_an_unmatched_last_note(self):
        self.compare(1, [(4, .05, 60), (4.25, .05, 62), (12.125, .05, 62), (12.5, .05, 63)], 4, 12,
                     tolerance=(.125, 0), says=("ambiguous", "only 12.5"))

    def test_single_note_can_cross_the_pickup_boundary(self):
        self.compare(1, [(3.975, .5, 62), (12.025, .5, 62)], 4, 12,
                     says=("pickup 1, body 0", "pickup 0, body 1", "1 pair"), never="only ")

    def test_count_matching_starts_with_different_duration(self):
        self.compare(1, [(4, .25, 60), (12, .5, 60)], 4, 12, says="duration +0.25", never="only ")

    def test_one_repeat_can_be_silent(self):
        self.compare(1, [(3.75, .5, 60), (4.5, .5, 60)], 4, 12,
                     says=("pickup 1, body 1", "pickup 0, body 0", "only 3.75", "only 4.5"))

    def test_tick_boundaries_and_tolerance_precision(self):
        notes = [(4, .25, 60), (12, .25, 60)]
        self.compare(0, notes, 4, 12, length="1/3", pickup=0, tolerance=("1/480", 0))
        self.compare(2, notes, 4, 12, length="1/7", says="not on a tick", never="Traceback")
        self.compare(2, notes, 4, 12, length="1/0", says="invalid beat", never="Traceback")
        self.compare(2, notes, 4, 12, tolerance=("1/960", 0), says="distinct tolerances")

    def test_track_name_must_be_unambiguous(self):
        path = made.midi(self.d / "duplicate.mid", {"guide": [(4, .25, 60)], "other": [(12, .25, 60)]})
        path.write_bytes(path.read_bytes().replace(b"other", b"guide"))
        for track in ("guide", "missing"):
            with self.subTest(track=track):
                self.expect(2, "guide_repeats.py", path, "--track", track, "--starts", 4, 12,
                            "--length", 3, "--pickup", 0, "--tolerance", .1, .05, says="one named guide")

    def test_reject_unmeasurable_input(self):
        for starts, notes, reason in [((4, 7), [(4, .5, 60)], "overlapping ranges"),
                                      ((4, 12), [(1, .5, 60)], "no guide notes"),
                                      ((4, 12), [(4, .5, 60), (4, .5, 64)], "simultaneous starts")]:
            with self.subTest(starts=starts, notes=notes):
                self.compare(2, notes, *starts, says=reason, never="Traceback")
        self.compare(2, [(4, .5, 60)], 4, 12, tolerance=(.1, .2), says="wider first", never="Traceback")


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
