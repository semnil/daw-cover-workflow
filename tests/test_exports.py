"""Scripts that join, convert, compare or guard finished files"""
import os, platform, re, subprocess, sys, unittest
import made
from made import BASS, CHORD, LEAD, SONG, again, louder, midi, noise, play, tone, write

MAC = unittest.skipUnless(platform.system() == "Darwin", "this script needs macOS")


class Files(made.Case):
    """adds_up, same_sound, to_flac, find_bar1, check_joined, only_there, check_export, check_key, check_original"""
    @classmethod
    def make(cls):
        d = cls.d; midi(d / "song.mid", {"lead": LEAD, "bass": BASS}); lead, bass = play(LEAD, .15), play(BASS, .15)
        write(d / "lead.wav", lead); write(d / "bass.wav", bass); write(d / "both.wav", lead + bass); write(d / "wrong.wav", lead + play(BASS, .15, without=[20])); write(d / "silent.wav", [])
        write(d / "late.wav", lead + bass, lead=.1); write(d / "other.wav", play(CHORD)); write(d / "lead-hole.wav", play(LEAD, .15, without=range(16, 20)))
        write(d / "down.wav", play(LEAD, .15, shift=-2)); write(d / "new.wav", lead + bass + [(10., tone(70, 1, 3), .1, .1)]); write(d / "new-twice.wav", lead + bass + [(at, tone(70, 1, 3), .1, .1) for at in (10., 20.)])
        thud = lambda k: (k * 4., tone(60 + 3 * k, 3, 3), .2, .2); write(d / "joined.wav", [thud(k) for k in range(5)], 20); write(d / "joined-gap.wav", [thud(k) for k in range(5) if k != 2], 20)
        ours = [(0., noise(40, 0, 0, 21), .1, 0), (0., noise(40, 0, 0, 22), 0, .1)]; theirs = [(0., noise(40, 0, 0, 23), .1, 0), (0., noise(40, 0, 0, 24), 0, .1)]
        write(d / "original.wav", theirs, 40); write(d / "clean.wav", ours, 40); write(d / "leak.wav", ours + louder(theirs, -3), 40)
        subprocess.run(["ffmpeg", "-v", "error", "-i", d / "lead.wav", "-af", "volume=20dB", "-c:a", "pcm_f32le", d / "too-loud.wav"], check=True)

    def test_adds_up(self): self.expect(0, "adds_up.py", self.d / "both.wav", self.d / "lead.wav", self.d / "bass.wav")
    def test_adds_up_a_note_is_missing(self): self.expect(1, "adds_up.py", self.d / "wrong.wav", self.d / "lead.wav", self.d / "bass.wav")
    def test_adds_up_no_such_file(self): self.expect(2, "adds_up.py", self.d / "both.wav", self.d / "lead.wav", self.d / "none.wav")

    def test_same_sound(self):
        line = self.expect(0, "same_sound.py", "--print", self.d / "lead.wav").strip().splitlines()[-1].strip(); name, mark = line.rsplit("=", 1)
        self.expect(0, "same_sound.py", line); self.expect(1, "same_sound.py", f"{self.d / 'bass.wav'}={mark}"); self.expect(2, "same_sound.py", f"{self.d / 'none.wav'}={mark}")

    def test_to_flac(self): self.expect(0, "to_flac.py", self.d / "other.wav"); self.assertTrue((self.d / "other.flac").exists())
    def test_to_flac_too_loud_for_whole_numbers(self): self.expect(1, "to_flac.py", self.d / "too-loud.wav"); self.assertFalse((self.d / "too-loud.flac").exists())
    def test_to_flac_no_such_file(self): self.expect(2, "to_flac.py", self.d / "none.wav")

    def test_find_bar1(self): self.expect(0, "find_bar1.py", self.d / "both.wav", self.d / "late.wav", says="0.1")
    def test_find_bar1_another_song(self): self.expect(1, "find_bar1.py", self.d / "both.wav", self.d / "clean.wav")
    def test_find_bar1_no_such_file(self): self.expect(2, "find_bar1.py", self.d / "both.wav", self.d / "none.wav")

    def test_check_joined(self): self.expect(0, "check_joined.py", self.d / "joined.wav", "--every", 4, "--length", 3)
    def test_check_joined_a_silent_piece(self): self.expect(1, "check_joined.py", self.d / "joined-gap.wav", "--every", 4, "--length", 3, says="silent")
    def test_check_joined_no_such_file(self): self.expect(2, "check_joined.py", self.d / "none.wav", "--every", 4)

    def test_only_there(self): self.expect(0, "only_there.py", self.d / "both.wav", self.d / "new.wav", "--from", 9.9, "--to", 11.1)
    def test_only_there_changed_elsewhere_too(self): self.expect(1, "only_there.py", self.d / "both.wav", self.d / "new-twice.wav", "--from", 9.9, "--to", 11.1)
    def test_only_there_no_such_file(self): self.expect(2, "only_there.py", self.d / "both.wav", self.d / "none.wav", "--from", 9.9, "--to", 11.1)

    def export(self, status, lead, mix, **says): return self.expect(status, "check_export.py", self.d / "song.mid", "--bpm", 120, f"lead={self.d / lead}", f"bass={self.d / 'bass.wav'}", "--mix", self.d / mix, **says)
    def test_check_export(self): self.export(0, "lead.wav", "both.wav")
    def test_check_export_a_silent_bar(self): self.export(1, "lead-hole.wav", "both.wav", says="lead")
    def test_check_export_no_such_file(self): self.export(2, "none.wav", "both.wav")

    def key(self, status, after, shift, **says): return self.expect(status, "check_key.py", self.d / "lead.wav", self.d / after, "--midi", self.d / "song.mid", "--track", "lead", "--bpm", 120, "--shift", shift, **says)
    def test_check_key_moved(self): self.key(0, "down.wav", -2)
    def test_check_key_not_moved(self): self.key(1, "lead.wav", -2)
    def test_check_key_no_such_file(self): self.key(2, "none.wav", -2)

    @MAC
    def test_check_original_clean(self): self.expect(0, "check_original.py", self.d / "clean.wav", self.d / "original.wav")
    @MAC
    def test_check_original_finds_a_copy_under_other_sound(self): self.expect(1, "check_original.py", self.d / "leak.wav", self.d / "original.wav", says="FOUND")
    @MAC
    def test_check_original_no_such_file(self): self.expect(2, "check_original.py", self.d / "none.wav", self.d / "original.wav")
    @unittest.skipIf(platform.system() == "Darwin", "what happens without macOS")
    def test_check_original_without_macos(self): self.expect(2, "check_original.py", self.d / "clean.wav", self.d / "original.wav", says="needs macOS")


class HandingOver(made.Case):
    """join_parts, finish_exports"""
    @classmethod
    def make(cls):
        d = cls.d; cls.parts = d / "parts"; cls.parts.mkdir(); write(cls.parts / "chord.wav", play(CHORD, .08), rate=48000); write(cls.parts / "bass.wav", play(BASS, .12), rate=48000)
        write(d / "guide.wav", play(LEAD, .1), rate=48000); write(d / "short-guide.wav", play(LEAD[:4], .1), 2, rate=48000)

    def deliver(self, status, version, names, *more, **says):
        guide = self.d / "short-guide.wav"
        options = [part for name in names for part in ("--guide", f"{name}={guide}")]
        self.expect(status, "finish_exports.py", version, "--backing", guide, *options, "--out", self.d, *more, **says)
        return self.d / f"backing-guides-{version}.wav"

    def test_delivery_layout_is_explicit(self):
        self.assertFalse(self.deliver(0, "pair", "AB").exists())
        self.assertTrue(self.deliver(0, "three", "ABC", "--together", -6, 0, 0, -6, -3, -3).exists())
        for names, levels in [("A", [0, 0]), ("AB", [1, 2]), ("AB", [0, 0, 0, "nan"])]:
            self.deliver(2, "bad", names, "--together", *levels, says="--together")
        self.deliver(2, "collision", ["guides", "b"], "--together", 0, 0, 0, 0, says="same file")

    def test_delivery_adds_only_absent_guides(self):
        parts = {"band": [(0, 1, 50)], "A": [(1, .5, 60)], "B": [(1, .5, 64)]}
        guides = midi(self.d / "guides.mid", {k: parts[k] for k in "AB"})
        target = midi(self.d / "expected.mid", parts)
        for count in range(3):
            current = midi(self.d / "band.mid", {k+"-v1": parts[k] for k in list(parts)[:1+count]})
            version = f"part{count}"
            self.deliver(0, version, "AB", "--midi", current, "--notes", guides, says="3 tracks")
            self.expect(0, "same_midi.py", self.d / f"song-{version}.mid", target)
        for wrong in [{"A": [(1, .5, 63)]}, {"A": [], "A-v2": parts["A"]}, {"A": []}]:
            current = midi(self.d / "band.mid", wrong)
            self.deliver(2, "wrong", "AB", "--midi", current, "--notes", guides, says="A")
            self.assertFalse((self.d / "a-wrong.wav").exists())

    def test_delivery_preserves_short_linear_bend_steps_but_requires_the_original_points(self):
        notes = {"A": [(0, 1, 60)]}
        first, middle, last = (0, 0), (.125, .375), (.25, .75)
        source = midi(self.d / "approved.mid", notes, {"A": [first, last]})
        actual = midi(self.d / "steps.mid", notes, {"A": [first, middle, last]})
        self.expect(0, "same_midi.py", actual, source)
        self.deliver(0, "steps", "A", "--midi", actual, "--notes", source)
        self.assertEqual((self.d / "song-steps.mid").read_bytes(), actual.read_bytes())
        for bends in ([first, (.125, -.5), last], [first, middle], [first, middle, (.25, .74)],
                      [first, last, (.5, .75)], [middle, last], []):
            with self.subTest(bends=bends):
                midi(actual, notes, {"A": bends})
                self.deliver(2, "off", "A", "--midi", actual, "--notes", source, says="bends")
        midi(source, notes, {"A": [first, (.5, .75)]})
        midi(actual, notes, {"A": [first, (.25, .375), (.5, .75)]})
        self.expect(1, "same_midi.py", actual, source)
        self.deliver(2, "long", "A", "--midi", actual, "--notes", source, says="bends")

    def test_delivery_bend_limit_is_independent_of_start_position(self):
        notes = {"A": [(1, 1, 60)]}
        for length, status in [(144, 0), (145, 1)]:
            end = 1 + length / 480
            source = midi(self.d / "limit.mid", notes, {"A": [(1, 0), (end, .75)]})
            actual = midi(self.d / "filled.mid", notes, {"A": [(1, 0), (1.15, .375), (end, .75)]})
            self.expect(status, "same_midi.py", actual, source)
            self.deliver(2 if status else 0, f"span{length}", "A", "--midi", actual, "--notes", source)

    def test_join_and_finish(self):
        self.expect(0, "join_parts.py", self.d / "backing.wav", self.parts / "chord.wav", f"{self.parts / 'bass.wav'}=-2", "--gain", -1, "--length", 32, "--fade", "29+3")
        out = self.d / "out"; out.mkdir(); self.expect(0, "finish_exports.py", "v01", "--backing", self.d / "backing.wav", "--guide", f"A={self.d / 'guide.wav'}", "--out", out)
        self.assertTrue([f for f in out.iterdir() if "v01" in f.name])

    def test_project_rate_for_measurement_and_delivery(self):
        def check(path, rate, frames):
            text = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                                            "stream=sample_rate,duration_ts", "-of", "csv=p=0", path], text=True)
            self.assertEqual(text.strip(), f"{rate},{frames}")

        for rate in (44100, 48000, 96000):
            with self.subTest(rate=rate):
                folder = self.d / str(rate)
                folder.mkdir()
                part, guide, mix, backing = [folder / name for name in ("part.wav", "guide.wav", "mix.wav", "backing.wav")]
                write(part, [(0, noise(.1, 0, rate=rate), .1, .1)], seconds=.5, rate=rate)
                write(guide, [(0, noise(.1, 0, rate=rate, seed=2), .1, .1)], seconds=.5, rate=rate)
                self.expect(0, "mix_parts.py", part, f"{guide}@-0.25", "--out", mix)
                check(mix, rate, rate * 3 // 4)
                if rate != 48000:
                    self.expect(2, "join_parts.py", backing, part, says="48000 Hz")
                    self.assertFalse(backing.exists())
                options = [] if rate == 48000 else ["--rate", rate]
                self.expect(0, "join_parts.py", backing, part, *options)
                check(backing, rate, rate // 2)
                self.expect(0, "finish_exports.py", "v01", "--backing", backing, "--guide", f"A={guide}", "--out", folder, *options)
                check(folder / "backing-a-v01.wav", rate, rate // 2)
                check(folder / "a-v01.wav", rate, rate // 2)

    def test_project_rate_mismatch_is_only_mixed_for_measurement(self):
        other = self.d / "other.wav"
        write(other, [(0, noise(.1, 0, rate=44100), .1, .1)], seconds=.5, rate=44100)
        part, mix = self.parts / "bass.wav", self.d / "different.wav"
        self.expect(2, "join_parts.py", mix, other, part, "--rate", 44100, says="44100 Hz")
        self.assertFalse(mix.exists())
        self.expect(0, "mix_parts.py", other, part, "--out", mix)
        rate = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", mix], text=True)
        self.assertEqual(rate.strip(), "48000")

    def test_join_parts_no_such_file(self): self.expect(2, "join_parts.py", self.d / "x.wav", self.parts / "none.wav")
    def test_finish_exports_no_such_file(self): out = self.d / "out2"; out.mkdir(); self.expect(2, "finish_exports.py", "v01", "--backing", self.d / "none.wav", "--guide", f"A={self.d / 'guide.wav'}", "--out", out)


class ProjectFolder(made.Case):
    """Only inspect paths. No project or test data is written outside the test folder."""
    def test_planned_and_existing_folders(self):
        # Give the fixture its own temporary root. The checkout itself may be under /tmp.
        import importlib.util
        from unittest.mock import patch
        spec = importlib.util.spec_from_file_location("folders", made.SCRIPTS / "check_project_folder.py")
        folders = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(folders)
        stable, scratch = self.d / "chosen", self.d / "scratch"
        stable.mkdir()
        scratch.mkdir()
        planned = stable / "new project"
        alias = stable / "link"
        alias.symlink_to(scratch, target_is_directory=True)
        with patch.object(folders, "temporary_roots", return_value=[scratch]):
            self.assertEqual(folders.project_folder(planned), planned)
            self.assertFalse(planned.exists())
            self.assertEqual(folders.project_folder(stable, stable), stable)
            with self.assertRaisesRegex(SystemExit, "different"): folders.project_folder(stable, self.d)
            with self.assertRaisesRegex(SystemExit, "temporary"): folders.project_folder(stable, scratch)
            with self.assertRaisesRegex(SystemExit, "temporary"): folders.project_folder(alias / "song")
            with self.assertRaises(FileNotFoundError): folders.project_folder(stable, planned)
            with patch.object(os, "access", return_value=False):
                with self.assertRaisesRegex(ValueError, "access"): folders.project_folder(stable)

    def test_temporary_project_folder(self):
        for path in ("/tmp", "/tmp/a new song", "/var/tmp", self.d, self.d / "session"):
            with self.subTest(path=path):
                self.expect(1, "check_project_folder.py", path, says="temporary")

    @MAC
    def test_case_alias_of_tmp(self):
        if not os.path.exists("/private/TMP") or not os.path.samefile("/tmp", "/private/TMP"):
            self.skipTest("case-sensitive volume")
        self.expect(1, "check_project_folder.py", "/private/TMP/new song", says="temporary")

    def test_temporary_alias_and_environment(self):
        link = self.d / "alias"
        link.symlink_to("/tmp", target_is_directory=True)
        self.expect(1, "check_project_folder.py", link / "song", says="temporary")
        keys = ("TMPDIR", "TEMP", "TMP")
        env = {k: v for k, v in os.environ.items() if k not in keys}
        for key in keys:
            with self.subTest(variable=key):
                self.expect(1, "check_project_folder.py", made.ROOT / "tests",
                            env={**env, key: str(made.ROOT)}, says=f"temporary location ({made.ROOT})")

    def test_unusable_project_folder(self):
        link = self.d / "missing"
        link.symlink_to(self.d / "not there")
        for path in ("relative", made.ROOT / "README.md", link, made.ROOT / self.d.name / "child"):
            with self.subTest(path=path):
                self.expect(2, "check_project_folder.py", path, says="cannot check")


class Lists(made.Case):
    """run_checks, wait_exports, check_space, rebuild_blind"""
    def checks(self, status, *lines, **says): f = self.d / "checks.txt"; f.write_text("\n".join(lines) + "\n"); return self.expect(status, "run_checks.py", f, **says)
    def test_run_checks_all_pass(self): self.checks(0, 'must a: sh -c "echo fine"', 'hint b: sh -c "echo fine"', says="2 checks, 0 wrong, 0 to listen to, 0 could not measure")
    def test_run_checks_one_finds_something(self): self.checks(1, 'must a: sh -c "exit 1"', 'hint b: sh -c "exit 1"', says="2 checks, 1 wrong, 1 to listen to")
    def test_run_checks_one_cannot_measure(self): self.checks(2, 'must a: sh -c "exit 2"', says="1 could not measure")
    def test_run_checks_a_line_without_a_command(self): self.checks(2, "must a:", says="line 1")

    def review_id(self, listing, status=1, *options, **says):
        text = self.expect(status, "run_checks.py", listing, *options, **says)
        return re.findall(r"^review ([a-f0-9]{64})$", text, re.M)[0]

    def test_known_records_only_the_reviewed_run_without_running_any_commands(self):
        listing, source = self.d / "jobs.txt", self.d / "source"
        listing.write_text('# reason\nknown a: sh -c "cat source; exit 1"\nb: sh -c "echo once >> calls"\n')
        source.write_bytes(b"before\r\n")
        token = self.review_id(listing)
        source.write_text("after")
        self.expect(2, "run_checks.py", listing, "--accept", "a")
        self.expect(2, "run_checks.py", listing, "--review", token)
        self.expect(0, "run_checks.py", listing, "--accept", "a", "--review", token, says="no checks run")
        self.assertEqual((self.d / "calls").read_text(), "once\n")
        self.expect(1, "run_checks.py", listing, says="NOT AS ACCEPTED")
        source.write_bytes(b"before\r\n")
        self.expect(0, "run_checks.py", listing, "--out", self.d / "next", says="known")

    def test_known_refuses_stale_incomplete_or_tampered_reviews(self):
        listing = self.d / "batch.txt"
        spec = '# reason\nknown a: sh -c "echo test; exit 1"\n# reason\nknown b: sh -c "echo bad; exit 2"\n# reason\nknown c: echo good\n'
        listing.write_text(spec)
        out = self.d / "isolated"
        def check(token, names="a"):
            self.expect(2, "run_checks.py", listing, "--out", out, "--accept", names, "--review", token)
            self.assertFalse((self.d / "checks-known/batch.txt.reviews/a.json").exists())
        old = self.review_id(listing, 2, "--out", out)
        token = self.review_id(listing, 2, "--out", out)
        check(old)
        check(token, "a,b")
        check(token, "a,c")
        listing.write_text(spec + "# changed\n")
        check(token)
        listing.write_text(spec)
        for path in [out / "a.txt", out / "review.json"]:
            original = path.read_bytes()
            path.write_bytes(original + b" ")
            check(token)
            path.unlink()
            check(token)
            path.write_bytes(original)
        self.expect(0, "run_checks.py", listing, "--out", out, "--accept", "a", "--review", token)

    def test_known_groups_reviewed_findings_and_protects_other_files(self):
        listing = self.d / "together.txt"
        listing.write_text('# reason A\nknown a: sh -c "echo A; exit 1"\n# reason B\nknown b: sh -c "echo B; exit 1"\n')
        folder = self.d / "batch-out"
        folder.mkdir()
        unrelated = folder / "review.json"
        unrelated.write_text("{}")
        self.expect(2, "run_checks.py", listing, "--out", folder, says="separate output folder")
        self.assertEqual(unrelated.read_text(), "{}")
        token = self.review_id(listing)
        self.expect(0, "run_checks.py", listing, "--accept", "a,b", "--review", token)
        self.expect(0, "run_checks.py", listing, says="2 checks, 0 found something")

    def test_known_compares_each_finding_exactly(self):
        report = self.d / "finding"
        listing = self.d / "checks.txt"
        listing.write_text('# v1, reviewed difference\nknown hint level: sh -c "cat finding; exit 1"\n')
        original = "bar 4: -3.0 dB, 0.50 s, 120 ms, 440 Hz, +2, 1.2"
        report.write_text(original)
        self.expect(0, "run_checks.py", listing, "--accept", "level", "--review", self.review_id(listing), says="recorded")
        for before, after in [("-3.0", "-2.9"), ("0.50", "0.51"), ("120", "121"), ("440", "441"),
                              ("+2", "+3"), ("1.2", "1.3"), ("bar 4", "bar 5"), (" ms", " s")]:
            with self.subTest(change=after):
                report.write_text(original.replace(before, after))
                self.expect(1, "run_checks.py", listing, says=["NOT AS ACCEPTED", "1 to listen to"])
        report.write_text(original)
        self.expect(0, "run_checks.py", listing, says="known")

    def test_known_belongs_to_the_reviewed_check(self):
        listing = self.d / "one-check.txt"
        line = '# v1, reviewed level\nknown hint level: sh -c "echo loud; exit 1"\n'
        listing.write_text(line)
        old = self.d / "one-check-known"; old.mkdir(exist_ok=True)
        (old / "level.txt").write_text("loud\n")
        token = self.review_id(listing, says="not accepted yet")
        self.expect(0, "run_checks.py", listing, "--accept", "level", "--review", token)
        for change in [line.replace("v1", "v2"), line.replace("hint", "must"), line.replace("echo", ":; echo")]:
            listing.write_text(change)
            self.expect(1, "run_checks.py", listing, says="NOT AS ACCEPTED")
        listing.write_text(line.replace("exit 1", "exit 2"))
        self.expect(2, "run_checks.py", listing, says="could not measure")
        self.expect(2, "run_checks.py", listing, "--accept", "level", "--review", token)
        listing.write_text(line.replace("exit 1", "exit 0"))
        self.expect(0, "run_checks.py", listing, says="no longer needs known")
        listing.write_text(line)
        self.expect(0, "run_checks.py", listing)
        self.assertEqual((old / "level.txt").read_text(), "loud\n")

    def test_known_keeps_reviews_for_different_lists_separate(self):
        first, second = self.d / "practice.txt", self.d / "recording.txt"
        for listing in first, second:
            listing.write_text('# v1, reviewed level\nknown level: sh -c "echo loud; exit 1"\n')
            self.expect(0, "run_checks.py", listing, "--accept", "level", "--review", self.review_id(listing))
        self.expect(0, "run_checks.py", first)
        self.expect(0, "run_checks.py", second)

    def test_known_requires_a_note_and_a_finding(self):
        listing = self.d / "review.txt"
        listing.write_text('known empty: sh -c "exit 1"\n')
        self.expect(2, "run_checks.py", listing, "--accept", "empty", "--review", "none", says="reason")
        listing.write_text('# v2, no output\nknown empty: sh -c "exit 1"\n')
        self.expect(1, "run_checks.py", listing, never="review ")
        self.expect(2, "run_checks.py", listing, "--accept", "empty", "--review", "none")

    def test_wait_exports(self):
        waiting = subprocess.Popen([sys.executable, "-B", str(made.SCRIPTS / "wait_exports.py"), str(self.d), "done", "--minutes", ".5"], stdout=subprocess.PIPE, text=True)
        self.assertIn("waiting for 1 files", waiting.stdout.readline()); write(self.d / "done.wav", play(LEAD[:4]), 3); text = waiting.communicate(timeout=60)[0]; self.assertEqual(waiting.returncode, 0, text)
    def test_wait_exports_time_is_over(self): self.expect(2, "wait_exports.py", self.d, "never.wav", "--minutes", .02, says="not finished: never")

    @MAC
    def test_check_space(self):
        folder = self.d / "work"; folder.mkdir()
        self.expect(0, "check_space.py", folder, "--min-free", 0.001, "--max-folder", 0.00001)
        (folder / "a.bin").write_bytes(bytes(range(256)) * 400)
        self.expect(1, "check_space.py", folder, "--max-folder", 0.00001, says="MORE THAN")
        self.expect(1, "check_space.py", folder, "--min-free", 10**9, says="LESS THAN")
        self.expect(2, "check_space.py", self.d / "no-folder")

    def test_space_limits_must_be_positive_and_finite(self):
        for option in "--min-free", "--max-folder":
            for value in ("0", "-1", "nan", "inf"):
                self.expect(2, "check_space.py", self.d, option, value, says="positive")

    def blind(self, status, name, program, original, **says):
        """A project with one original and one sound of its own; program makes OUT/a.wav in a shell"""
        root = self.d / name; ready = root / "made"; ready.mkdir(parents=True); (root / "reference").mkdir(); (root / "reference/song.wav").write_bytes(b"original"); (root / "own.wav").write_bytes(b"own")
        (ready / "a.wav").write_bytes(b"original" if original else b"own"); (root / "build.sh").write_text(f'cd "$(dirname "$0")"; out=$1\n{program}\n')
        return self.expect(status, "rebuild_blind.py", ready, "--hide", root, "--show", root / "own.wav", "--", "/bin/sh", root / "build.sh", "OUT", **says)
    @MAC
    def test_rebuild_blind_made_without_the_original(self): self.blind(0, "clean", 'cat own.wav > "$out/a.wav"', False)
    @MAC
    def test_rebuild_blind_made_from_the_original(self): self.blind(1, "copied", 'cat reference/song.wav > "$out/a.wav" 2>/dev/null || cat own.wav > "$out/a.wav"', True, says="DIFFERENT")
    @MAC
    def test_rebuild_blind_stops_without_the_original(self): self.blind(2, "stops", 'cat reference/song.wav > "$out/a.wav"', True)


class HeardWords(made.Case):
    """heard_words with a stand-in for whisper-cli: the program and its model are large, and the decision is made in the script"""
    STAND_IN = """#!{python}
import json, os, sys
text, sure = os.environ["HEARD"].split("|"); out = [sys.argv[k + 1] for k, word in enumerate(sys.argv) if word == "-of"]
for name in out: open(name + ".json", "w").write(json.dumps({{"transcription": [{{"offsets": {{"from": 0, "to": 5000}}, "text": text}}]}})); print(f"auto-detected language: en (p = {{sure}})", file=sys.stderr)
"""
    @classmethod
    def make(cls):
        d = cls.d; write(d / "voice.wav", play([(k, .5, 60) for k in range(48)]), 24); write(d / "hiss.wav", [(0., noise(24, 0), .1, .1)], 24); (d / "model.bin").write_bytes(b"stand-in")
        (d / "bin").mkdir(); one = d / "bin/whisper-cli"; one.write_text(cls.STAND_IN.format(python=sys.executable)); one.chmod(0o755)

    def words(self, status, heard, sound="voice.wav", **says): return self.expect(status, "heard_words.py", self.d / sound, "--from", 1, "--to", 22, "--model", self.d / "model.bin", "--count", env={**os.environ, "HEARD": heard, "PATH": f"{self.d / 'bin'}{os.pathsep}{os.environ['PATH']}"}, **says)
    def test_words_in_a_sure_language(self): self.words(0, "one two three four|0.97", says="words, language en")
    def test_a_language_that_is_not_sure(self): self.words(1, "one two three four|0.40", says="not sure")
    def test_no_words(self): self.words(1, "[Music]|0.97", says="no words")
    def test_remarks_in_wide_brackets_are_no_words(self): self.words(1, "\uff08applause and laughter\uff09|0.97", says="no words")
    def test_only_noise(self): self.words(1, "one two three four|0.97", "hiss.wav", says="no voice")
    def test_no_such_file(self): self.words(2, "one two three four|0.97", "none.wav")
