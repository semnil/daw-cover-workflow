"""Scripts for the mix: does a part or the whole cover the voice, does a drum begin too sharply, is there room for a voice"""
import contextlib, io, random, sys, unittest
import made
from made import BEAT, RATE, louder, midi, noise, play, strike, tone, write

HIGH = 48000
def song():
    """16 bars that never repeat: a shift of whole bars can then be told from the right place"""
    dice, root = random.Random(5), (0, -4, 3, -2); bars = range(16)
    return {"bell": [(bar * 4 + at, .45, 84 + dice.choice((0, 3, 7, 10))) for bar in bars for at in sorted(dice.sample([k / 2 for k in range(8)], 4))],
            "chord": [(bar * 4 + at, .9, 48 + root[bar % 4] + step) for bar in bars for at in (0, 1.5, 3) for step in (0, 3, 7)],
            "bass": [(bar * 4 + at, .9, 31 + root[bar % 4]) for bar in bars for at in (0, 1, 2.5)],
            "shaker": [(bar * 4 + at, .2, 60) for bar in bars for at in sorted(dice.sample([k / 4 for k in range(16)], 6))],
            "sung": [(bar * 4 + at, .9 if at < 3 else .7, 60 + dice.choice((0, 3, 5, 7))) for bar in bars for at in (0, 1, 2, 3.2)]}


class Voice(made.Case):
    """part_levels, voice_overlap, voice_room"""
    @classmethod
    def make(cls):
        d, notes = cls.d, song(); midi(d / "song.mid", {**notes, "empty": []}); (d / "parts").mkdir()
        parts = {"bell": play(notes["bell"], .03, overtones=2, fall=20), "chord": play(notes["chord"], .03, overtones=4, fall=10), "bass": play(notes["bass"], .1, overtones=3, fall=15), "shaker": strike(notes["shaker"], noise(.12, 200, 0, 3), .1)}
        cls.sung = play(notes["sung"], .05, overtones=12); rest = [one for part in parts.values() for one in part]
        for name, part in parts.items(): write(d / "parts" / f"{name}.wav", part)
        def file(name, *events, **more): write(d / name, [one for some in events for one in some], **more)
        file("rest.wav", rest); file("song.wav", rest, cls.sung); file("voice.wav", cls.sung); file("soft-voice.wav", louder(cls.sung, -6)); file("silent.wav", [])
        file("soft.wav", louder(rest, -7)); file("loud-bell.wav", rest, louder(parts["bell"], 5 - 7.2)); file("lost-bell.wav", *(louder(part, -9) if name == "bell" else part for name, part in parts.items()))
        file("late.wav", rest, lead=2, seconds=34); file("hiss.wav", rest, [(10., noise(2, 0, 0, 4), .12, .12)]); file("short.wav", rest, seconds=20)
        file("loud-end.wav", [one for one in rest if one[0] < 24], louder([one for one in rest if one[0] >= 24], 6)); hiss = [(20., noise(2, 0, 0, 4), .12, .12)]
        def waits(events): return [(at + .7 * (at >= 16), *more) for at, *more in events]
        file("waits-rest.wav", waits(rest), seconds=33); file("waits-voice.wav", waits(cls.sung), seconds=33); file("waits-hiss.wav", waits(rest + hiss), seconds=33); file("late-hiss.wav", rest, hiss)

    def levels(self, status, mix, *more, song="song.wav", without="rest.wav", bpm=120, **says):
        return self.expect(status, "part_levels.py", *(self.d / name for name in (song, without, mix)), "--midi", self.d / "song.mid", "--parts", self.d / "parts", "--bpm", bpm, "--voice", "sung", *more, **says)
    def test_part_levels_the_same_parts_at_another_level(self): self.levels(0, "soft.wav", says=("0 more than 2.5 dB louder", "no pitch"), never="LOUDER")
    def test_part_levels_one_part_is_louder(self): self.assertEqual([line.split()[0] for line in self.levels(1, "loud-bell.wav").splitlines() if "LOUDER" in line], ["bell"])
    def test_part_levels_the_separation_took_a_part_away(self): self.levels(0, "soft.wav", without="lost-bell.wav", says="no voice only", never="LOUDER")
    def test_part_levels_a_named_part_without_a_pitch(self): self.levels(2, "loud-bell.wav", "--tracks", "bell,shaker", says=("LOUDER", "could not be judged: shaker"))
    def test_part_levels_a_track_without_notes(self): self.levels(2, "soft.wav", "--tracks", "empty")
    def test_part_levels_another_tempo(self): self.levels(2, "soft.wav", bpm=121, says="do not begin where the parts do")
    def test_part_levels_the_mix_is_a_bar_late(self): self.levels(2, "late.wav", says="does not run together")
    def test_part_levels_the_mix_ends_early(self): self.levels(2, "short.wav", says="ends")

    def overlap(self, status, mix, *more, voice="voice.wav", **says): return self.expect(status, "voice_overlap.py", self.d / mix, "--pair", f"{self.d / voice},{self.d / 'rest.wav'}", "--bpm", 120, "--bars", "1-16", *more, **says)
    def test_voice_overlap_as_in_the_original(self): self.overlap(0, "soft.wav", says="0 bars and 0 ranges")
    def test_voice_overlap_noise_in_one_bar(self): self.assertEqual([line.split(":")[0] for line in self.overlap(1, "hiss.wav").splitlines() if line.startswith("bar ")], ["bar 6"])
    def test_voice_overlap_the_recorded_voice_has_the_right_level(self): self.overlap(0, "rest.wav", "--voice", self.d / "voice.wav", never="set its level first")
    def test_voice_overlap_the_recorded_voice_is_too_soft(self): self.overlap(1, "rest.wav", "--voice", self.d / "soft-voice.wav", says="6.0 dB softer against the mix than the voice in the original: set its level first")
    def test_voice_overlap_the_mix_is_a_bar_late(self): self.overlap(2, "late.wav", says="does not run together"); self.overlap(0, "late.wav@2")
    def test_voice_overlap_the_song_in_place_of_the_voice(self): self.overlap(2, "rest.wav", voice="song.wav", says="it is no voice alone")
    def test_voice_overlap_the_voice_is_too_brief_to_measure_a_bar(self):
        """A call of 0.15 s in a bar: no bar can be measured, so nothing found is no pass. Longer notes with rests between them are measured"""
        for name, seconds, bars in (("calls.wav", .15, range(8)), ("long.wav", .8, range(0, 8, 2)), ("both.wav", .8, range(8))):
            write(self.d / name, [(bar * 2 + .5, tone(64, .15 if name == "both.wav" and bar > 3 else seconds, 12), .1, .1) for bar in bars])
        def judge(status, voice, *bars, **says):
            for more in ((), ("--voice", self.d / voice)):
                with self.subTest(voice=voice, recorded=bool(more)): self.expect(status, "voice_overlap.py", self.d / "rest.wav", "--pair", f"{self.d / voice},{self.d / 'rest.wav'}", "--bpm", 120, *(word for one in bars for word in ("--bars", one)), *more, **says)
        judge(2, "calls.wav", "1-8", says=("0 of 8 bars measured", "not judged: bars 1-8:")); judge(0, "long.wav", "1-8", says="4 of 8 bars measured", never="not judged")
        judge(2, "both.wav", "1-4", "5-8", says=("4 of 8 bars measured", "not judged: bars 5-8:"))
    def sections(self, status, mix, *bars, before="", **says):
        return self.expect(status, "voice_overlap.py", self.d / f"{before}{mix}", "--pair", f"{self.d / f'{before}voice.wav'},{self.d / f'{before}rest.wav'}", "--bpm", 120, *(word for one in bars for word in ("--bars", one)), **says)
    def test_voice_overlap_one_section_is_too_loud(self):
        """One run for all sections finds it. The section alone is brought to the loudness of the original, and nothing is left to find"""
        text = self.sections(1, "loud-end.wav", "1-12", "13-16"); self.assertLessEqual({line.split(":")[0] for line in text.splitlines() if line.startswith("bar ")}, {f"bar {number}" for number in range(13, 17)})
        self.assertIn("*", next(line for line in reversed(text.splitlines()) if line.startswith("13-16"))); self.sections(0, "loud-end.wav", "13-16")
    def test_voice_overlap_the_second_half_begins_later(self):
        """The song waits .7 s before bar 9: with the number of seconds after the @ the same is measured as in the song that does not wait"""
        steady = self.sections(1, "late-hiss.wav", "1-8", "9-16"); self.assertEqual([line.split(":")[0] for line in steady.splitlines() if line.startswith("bar ")], ["bar 11"])
        def places(text): return [line.split(",")[0] for line in text.splitlines() if line.startswith(("bar ", "1-8", "9-16"))]
        def numbers(text): return [float(word.strip("*")) for line in text.splitlines() if line.startswith(("1-8", "9-16")) for word in line.split()[1:] if word != "->"]
        waiting = self.sections(1, "hiss.wav", "1-8", "9-16@0.7", before="waits-"); self.assertEqual([line.split(":")[0] for line in waiting.splitlines() if line.startswith("bar ")], ["bar 11"])
        for one, other in zip(numbers(steady), numbers(waiting), strict=True): self.assertAlmostEqual(one, other, delta=1)
        self.assertNotEqual(places(self.sections(1, "hiss.wav", "1-8", "9-16", before="waits-")), places(waiting))
    def test_voice_overlap_a_start_that_cannot_be_used(self):
        for bars, says in ((["1-8@nan"], "needs one number"), (["1-8", "8-16@0.7"], "two places"), (["1-8@-0.5"], "before bar 1"), (["1-8@x"], "not a list of bars"), (["1-16@2"], "ends")):
            with self.subTest(bars=bars): self.sections(2, "rest.wav", *bars, says=says)
    def test_voice_overlap_nobody_sings(self): self.overlap(2, "rest.wav", voice="silent.wav", says="silent")

    def room(self, status, *files, **says): return self.expect(status, "voice_room.py", *(self.d / name for name in files), "--at", "0,2", **says)
    def test_voice_room_enough(self): self.room(0, "soft.wav", "voice.wav", says="reaches 0 dB in 0 of 31")
    def test_voice_room_too_little(self): write(self.d / "full.wav", [(0., tone(60, 32., 1), .9, .9)]); self.room(1, "full.wav", "voice.wav", says="reaches 0 dB in 31 of 31")
    def test_voice_room_a_silent_voice(self): self.room(2, "soft.wav", "silent.wav", says="silent")


class Together(unittest.TestCase):
    """equal_loud.runs_with: whether two sounds begin together, from the places where their notes begin"""
    def runs(self, mine, original, says=None, size=24000):
        sys.path.insert(0, str(made.SCRIPTS)); self.addCleanup(sys.path.remove, str(made.SCRIPTS)); from equal_loud import rhythm_of, runs_with
        one, other = (rhythm_of(starts, size) for starts in (mine, original))
        if says is None: return runs_with(one, other, "mine", "original")
        with contextlib.redirect_stderr(io.StringIO()) as text, self.assertRaises(SystemExit) as end: runs_with(one, other, "mine", "original")
        self.assertEqual(end.exception.code, 2); self.assertIn(says, text.getvalue())
    def notes(self, seed, count): dice = random.Random(seed); return [dice.uniform(3, 117) for _ in range(count)]
    def setUp(self): self.both = self.notes(1, 60); self.mine, self.original = self.both + self.notes(2, 200), self.both + self.notes(3, 200)
    def test_a_song_without_drums_few_beginnings_in_common(self): self.assertLess(self.runs(self.mine, self.original), .3)
    def test_few_beginnings_in_common_and_a_bar_late(self): self.runs([start + 1.8 for start in self.mine], self.original, "comes 1.80 s too late")
    def test_few_beginnings_in_common_and_a_bar_early(self): self.runs([start - 1.8 for start in self.mine], self.original, "comes 1.80 s too early")
    def test_nothing_in_common(self): self.runs(self.notes(2, 260), self.notes(3, 260), "no rhythm in common")
    def test_nothing_in_common_but_both_begin_softly(self):
        """Nearly all notes lie in the last 72 of 240 s. Every shift is then alike by a little, and the best of them means nothing"""
        late = lambda seed: [168 + start * .6 for start in self.notes(seed, 690)] + [start * 1.4 for start in self.notes(seed + 50, 10)]; self.runs(late(2), late(3), "no rhythm in common", size=48000)
    def test_no_beginnings_at_all(self): self.runs([], [], "no rhythm in common"); self.runs([], [], "no rhythm in common", size=0)


class FirstMoment(made.Case):
    """hit_start"""
    @classmethod
    def make(cls):
        d = cls.d; hits = [(1 + 2 * k, .1, 36) for k in range(16)]; notes = song(); midi(d / "song.mid", {"kick": hits, "few": hits[:3], "hat": [(1, .1, 42)]})
        def seconds(text): return [(at, one, .5, .5) for at, one in text]
        low, body, click = tone(40, .2, 1, 60, HIGH), tone(76, .05, 2, 400, HIGH), noise(.004, 1500, 0, 8, HIGH); rest = play(notes["chord"], .004, rate=HIGH)
        def file(name, gain, late=0): write(d / name, rest + [(at * BEAT + late * k, one, much, much) for k, (at, *_) in enumerate(hits) for one, much in ((low, .3), (body, .1), (click, .1 * 10 ** (gain / 20)))], 17, rate=HIGH)
        file("song.wav", 0); file("sharp.wav", 9); file("dull.wav", -9); file("slower.wav", 0, .002)

    def start(self, status, mix, track="kick", *more, **says): return self.expect(status, "hit_start.py", self.d / "song.wav", self.d / mix, "--midi", self.d / "song.mid", "--track", track, "--bpm", 120, *more, **says)
    def test_hit_start_equal(self): self.start(0, "song.wav", says="not sharper")
    def test_hit_start_at_every_part_of_a_beat(self):
        """The written time is used as it stands in the file (480 ticks a beat): a third of a beat is no round number"""
        for parts in (3, 6, 7):
            ticks = [round((1 + 2 * k + k % parts / parts) * 480) for k in range(14)]; midi(self.d / "parts.mid", {"kick": [(tick / 480, .1, 36) for tick in ticks]})
            low, body, click = tone(40, .2, 1, 60, HIGH), tone(76, .05, 2, 400, HIGH), noise(.004, 1500, 0, 8, HIGH)
            for name, gain in (("even.wav", 0), ("strong.wav", 9)): write(self.d / name, [(tick / 480 * BEAT, one, much, much) for tick in ticks for one, much in ((low, .3), (body, .1), (click, .1 * 10 ** (gain / 20)))], 15, rate=HIGH)
            for status, name in ((0, "even.wav"), (1, "strong.wav")):
                with self.subTest(parts=parts, mix=name): self.expect(status, "hit_start.py", self.d / "even.wav", self.d / name, "--midi", self.d / "parts.mid", "--track", "kick", "--bpm", 120, says=name)
    def test_hit_start_softer_is_no_finding(self): self.start(0, "dull.wav")
    def test_hit_start_sharper(self): self.start(1, "sharp.wav", says="begins sharper than in the original")
    def test_hit_start_not_at_the_written_times(self): self.start(2, "slower.wav", says="does not begin at its written times")
    def test_hit_start_too_few_hits(self): self.start(2, "song.wav", "few", says="at least 5 are needed")
    def test_hit_start_an_unknown_drum(self): self.start(2, "song.wav", "kick", "--others", "cowbell", says="no track called cowbell")
