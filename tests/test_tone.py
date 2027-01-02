"""Scripts that compare the tone of a part with the original, with an accepted trial, or with the sound before"""
import contextlib, io, math, os, subprocess, sys
import made
from made import BASS, CHORD, LEAD, SONG, again, louder, midi, noise, play, strike, write


class Tone(made.Case):
    """tone_compare, same_as_trial, new_sound, guide_sound, harmony_level, echo_sides, sound_shape"""
    @classmethod
    def make(cls):
        d = cls.d; harmony = [(s, l, p - 5) for s, l, p in LEAD]; source = [(4 * b, .5, 60) for b in range(16)]; midi(d / "song.mid", {**SONG, "harmony": harmony, "ping": source})
        write(d / "lead.wav", play(LEAD)); write(d / "dull.wav", play(LEAD, .25, overtones=1)); write(d / "soft.wav", play(LEAD, .1)); write(d / "octave.wav", play(LEAD, shift=-12)); write(d / "dies.wav", play(LEAD, fall=60))
        write(d / "uneven.wav", play(LEAD, change={k: -8 for k in range(64) if k % 16 in (3, 4, 10, 11, 12, 13)})); write(d / "harmony.wav", play(harmony)); write(d / "harmony-soft.wav", play(harmony, .08))
        echo = lambda left, right: play([(s + .75, l, p) for s, l, p in source], left, right)
        write(d / "echo.wav", play(source) + echo(.08, .01)); write(d / "echo-other-side.wav", play(source) + echo(.01, .08)); write(d / "dry.wav", play(source)); write(d / "few.wav", play(LEAD[:3]), seconds=2)
        crash = [(0, 1, 49), (16, 1, 49), (32, 1, 49), (48, 1, 49)]; write(d / "crash.wav", strike(crash, noise(6, 10, 0, 9))); write(d / "crash-cut.wav", strike(crash, noise(1, 10, 0, 9)))

        low = [(k, .8, p) for k, p in enumerate((36, 28, 29, 28, 33, 35, 36, 38))]; midi(d / "low.mid", {"bass": low})
        third = {1: -22, 2: 0, 3: 9, 4: -5, 5: -8}
        for name, tones in {"low": {1: 0, 2: -6, 3: -12}, "low-no-base": {.5: -36, 1: 0, 1.5: -13, 2: -19, 2.5: -38}, "low-second": {.5: -39, 1: -22, 1.5: -3, 2: 0, 2.5: -2, 3: -8}, "low-fifth": {1: 0, 1.5: -1, 2: -5, 3: -6}, "low-sub": {.5: -12, 1: 0, 2: -6, 3: -12}, "low-thin": {1: -22, 2: 0, 3: -3, 4: -5, 5: -8},
                            "low-third": third, "low-third-down": {times / 2: level for times, level in third.items()}, "low-silent": {1: -120}}.items():
            write(d / f"{name}.wav", [event for times, level in tones.items() for event in louder(play(low, overtones=1, shift=12 * math.log2(times)), level)], seconds=5)

    def pair(self, status, script, trial, **says): return self.expect(status, script, self.d / "lead.wav", self.d / trial, "--midi", self.d / "song.mid", "--track", "lead", "--bpm", 120, **says)
    def test_tone_compare_equal(self): self.pair(0, "tone_compare.py", "lead.wav")
    def test_tone_compare_overtones_are_missing(self): self.pair(1, "tone_compare.py", "dull.wav", says="*")
    def test_tone_compare_no_such_file(self): self.pair(2, "tone_compare.py", "none.wav")
    def test_same_as_trial_equal(self): self.pair(0, "same_as_trial.py", "lead.wav")
    def test_same_as_trial_softer(self): self.pair(1, "same_as_trial.py", "soft.wav", says="*")
    def test_same_as_trial_no_such_file(self): self.pair(2, "same_as_trial.py", "none.wav")

    def new(self, status, sound, **says): return self.expect(status, "new_sound.py", self.d / "song.mid", f"lead={self.d / 'lead.wav'},{self.d / sound}", "--bpm", 120, **says)
    def test_new_sound_plays_the_same(self): self.new(0, "soft.wav")
    def test_new_sound_an_octave_too_low(self): self.new(1, "octave.wav", says="octave")
    def low(self, status, sound, **says): return self.expect(status, "new_sound.py", self.d / "low.mid", f"bass={self.d / 'low.wav'},{self.d / sound}", "--bpm", 120, **says)
    def test_new_sound_low_notes_without_their_base(self): self.low(1, "low-no-base.wav", says=("x0.5", "by +12 semitones"))
    def test_new_sound_low_notes_strongest_at_an_overtone(self): self.low(1, "low-second.wav", says=("x0.5", "by +12 semitones"))
    def test_new_sound_low_notes_as_written_with_a_weak_base(self): self.low(0, "low-thin.wav")
    def test_new_sound_a_fifth_or_a_quiet_octave_below_is_not_another_pitch(self): self.low(0, "low-fifth.wav"); self.low(0, "low-sub.wav")
    def test_new_sound_low_notes_strongest_at_the_third_overtone(self):
        self.low(0, "low-third.wav"); self.low(1, "low-third-down.wav", says=("x0.5", "by +12 semitones"))
        self.expect(1, "new_sound.py", self.d / "low.mid", f"bass={self.d / 'low-third-down.wav'},{self.d / 'low.wav'}", "--bpm", 120, says=("x0.5", "by -12 semitones"))
    def test_new_sound_nothing_sounds(self): self.low(1, "low-silent.wav", says="silent: ")
    def test_new_sound_fast_notes_whose_octave_cannot_be_told(self):
        fast = [(k / 4, .2, p) for k, p in enumerate((36, 28, 29, 28, 33, 35, 36, 38))]; midi(self.d / "fast.mid", {"bass": fast})
        write(self.d / "fast.wav", [event for times, level in {1: -22, 2: 0, 3: 9, 4: -5, 5: -8}.items() for event in louder(play(fast, overtones=1, shift=12 * math.log2(times)), level)], seconds=5)
        self.expect(1, "new_sound.py", self.d / "fast.mid", f"bass={self.d / 'fast.wav'},{self.d / 'fast.wav'}", "--bpm", 120, says="cannot be told")
    def test_new_sound_no_such_file(self): self.new(2, "none.wav")

    def guide(self, status, sound, **says): return self.expect(status, "guide_sound.py", self.d / "song.mid", f"lead={self.d / sound}", "--bpm", 120, **says)
    def test_guide_sound_even(self): self.guide(0, "lead.wav")
    def test_guide_sound_high_and_low_notes_differ(self): self.guide(1, "uneven.wav", says="*")
    def test_guide_sound_no_such_file(self): self.guide(2, "none.wav")

    def harmony(self, status, sound, **says): return self.expect(status, "harmony_level.py", self.d / "song.mid", f"harmony={self.d / sound}", f"lead={self.d / 'lead.wav'}", "--bpm", 120, **says)
    def test_harmony_level_as_loud(self): self.harmony(0, "harmony.wav")
    def test_harmony_level_too_soft(self): self.harmony(1, "harmony-soft.wav")
    def test_harmony_level_no_such_file(self): self.harmony(2, "none.wav")

    def echo(self, status, *files, **says): return self.expect(status, "echo_sides.py", self.d / "song.mid", *(self.d / f for f in files), "--track", "ping", "--with", "none", "--bpm", 120, "--gaps", 8, **says)
    def test_echo_sides_found(self): self.echo(0, "echo.wav", says=("echo candidate", "3 later left"))
    def test_echo_sides_none(self): self.echo(1, "dry.wav", says="none found")
    def test_echo_sides_the_same_in_the_trial(self): self.echo(0, "echo.wav", "echo.wav", says="candidate levels agree")

    def test_echo_sides_a_repeat_beyond_the_search_is_not_ruled_out(self):
        notes = [(4 * bar, .5, 60) for bar in range(16)]
        late = play([(beat + 2.5, length, pitch) for beat, length, pitch in notes], .05)
        write(self.d / "late.wav", play(notes) + late)
        self.echo(1, "late.wav", "late.wav", says="no reference candidate in the measured range",
                  never="no echo in the original")
        self.expect(0, "echo_sides.py", self.d / "song.mid", self.d / "late.wav", "--track", "ping",
                    "--with", "none", "--bpm", 120, "--gaps", 12, says="10 later left")

    def test_echo_sides_louder_repeat_can_fall_outside_the_candidate_range(self):
        notes = [(4 * bar, .5, 60) for bar in range(16)]
        strong = play([(beat + .75, length, pitch) for beat, length, pitch in notes], .15, .01)
        write(self.d / "strong.wav", play(notes) + strong)
        self.echo(1, "echo.wav", "strong.wav", says=("candidate only in the original", "trial -2 dB"),
                  never="nothing starts there")

    def test_echo_sides_on_the_other_side(self): self.echo(1, "echo.wav", "echo-other-side.wav")
    def test_echo_sides_no_such_file(self): self.echo(2, "none.wav")

    def shape(self, status, sound, **says): return self.expect(status, "sound_shape.py", f"crash={self.d / 'crash.wav'},{self.d / sound}", "--bpm", 120, **says)
    def test_sound_shape_equal(self): self.shape(0, "crash.wav", says="0 move")
    def test_sound_shape_cut_off(self): self.shape(1, "crash-cut.wav", says="weaker")
    def test_sound_shape_no_such_file(self): self.shape(2, "none.wav")


class AfterACorrection(made.Case):
    """got_worse, eq_curve"""
    QUICK = (("quick-33", 33, .2, .95, 3), ("quick-40", 40, .25, .8, 1), ("quick-47", 47, .2, .95, 1))       # pitch, beats between two notes, how much of that a note sounds, overtones
    @classmethod
    def make(cls):
        d = cls.d; midi(d / "song.mid", SONG); rest, lead = play(BASS, .1) + play(CHORD, .03, .01), play(LEAD, .1); two = play(LEAD, .05)
        def mix(name, *parts, **more): write(d / f"{name}.wav", sum(parts, rest), **more)
        mix("original", lead); mix("soft", play(LEAD, .05)); mix("one", play(LEAD, .1, change={20: -12})); mix("last", play(LEAD, .1, change={20: -6, 27: -40})); mix("hidden", play(LEAD, .1, change={23: -12})); mix("early", lead, lead=1, seconds=33)
        mix("cancels", two, play(LEAD, .05, without=range(40, 44)), play(LEAD[40:44], -.035)); write(d / "narrow.wav", lead + play(BASS, .1) + play(CHORD, .02)); write(d / "quiet.wav", louder(rest + lead, -6)); write(d / "short.wav", rest + lead, seconds=1); write(d / "tail.wav", rest + lead, seconds=33)
        for seconds in (19.95, 20, 22, 30, 31): write(d / f"to-{seconds}.wav", rest + lead, seconds=seconds)
        soft = [event for event in louder(rest + lead, -40) if event[0] < 20] + [event for event in rest + lead if event[0] >= 20]; write(d / "rises.wav", soft); write(d / "rises-19.wav", soft, seconds=19)
        uneven = [(k * 1.27 % 57.6, .5, (60, 67, 64, 71, 62, 69, 65, 72)[k % 8]) for k in range(45)]; softer = {k: -13 for k, (at, *_) in enumerate(uneven) if at >= 54}
        write(d / "bars.wav", play(uneven, .15), seconds=28.8); write(d / "bars-last.wav", play(uneven, .15, change=softer), seconds=28.8); high = [(bar * 4, 3.9, 113) for bar in range(16)]
        steady, end = strike([(0, 0, 0)], noise(28.5, 0, seed=5), .1), noise(.3, 0, seed=6)
        for name, level in (("steady", .1), ("steady-last", .02)): write(d / f"{name}.wav", steady + strike([(57, 0, 0)], end, level), seconds=28.8)
        for seconds in (28.75, 28.795): write(d / f"steady-{seconds}.wav", steady + strike([(57, 0, 0)], end, .1), seconds=seconds)
        for name, level in (("trace", .001), ("between", .004), ("clear", .01)): mix(name, lead, play(high, level, overtones=1))
        write(d / "other.wav", play([(s * 1.37 % 60, l, p) for s, l, p in LEAD], .2))
        part = strike(again([(0, 0, 0), (1.5, 0, 0)], 20, 3), noise(.6, 20, seed=3), .3, change={k: -3 * (k * 7 % 8) for k in range(40)}) + play(BASS[:-2], .1); write(d / "before.wav", part); write(d / "late.wav", part, lead=.3); write(d / "notes.wav", play(LEAD, .2)); write(d / "silent.wav", []); fast = [(k * .25, .2, (40, 40, 40, 40, 43, 43, 40, 40)[k % 8]) for k in range(80)]
        for name, notes in (("lead", LEAD[:40]), ("fast", fast), ("chord", CHORD[:30])):
            for what, plays in (("full", play(notes, .1)), ("first", play(notes, .1, without=(0,))), ("middle", play(notes, .1, without=(13,))), ("last", play(notes, .1, without=(len(notes) - 1,))), ("more", play(notes + [(21, .5, 76)], .1)), ("softer", play(notes, .1, change={13: -6}))): write(d / f"{name}-{what}.wav", plays, seconds=20)
        slow = [(k, .8, (40, 40, 40, 40, 43, 43, 40, 40)[k % 8]) for k in range(16)]
        for what, without in (("full", ()), ("last", (15,))): write(d / f"slow-{what}.wav", play(slow, .1, overtones=1, without=without), seconds=8)
        write(d / "lead-short.wav", play(LEAD[:40], .1), seconds=19); write(d / "low.wav", play([(k * .5, .4, (35, 36, 38, 41, 43, 45, 40, 36)[k % 8]) for k in range(80)], .1), seconds=20); write(d / "steep.wav", play([(k * .5, .4, (53, 55, 53, 55, 51, 55, 53, 52)[k % 8]) for k in range(40)], .1), seconds=20)
        deep = [(k * .5, .4, (35, 36, 38, 41, 43, 45, 40, 36)[k % 8]) for k in range(80)]; write(d / "deep.wav", play(deep, .1, overtones=1), seconds=20); write(d / "deep-middle.wav", play(deep, .1, overtones=1, without=(26,)), seconds=20)
        for name, pitch, gap, share, overtones in cls.QUICK:
            quick = [(k * gap, gap * share, pitch + (0, 0, 0, 0, 3, 3, 0, 0)[k % 8]) for k in range(round(16 / gap))]
            for what, without in (("full", ()), ("gap", (round(8 / gap) // 8 * 8 + 7,))): write(d / f"{name}-{what}.wav", play(quick, .1, overtones=overtones, without=without), seconds=8)
        held = play([(0, 32, pitch) for pitch in (60, 64, 67)], .03, overtones=1); write(d / "notch.wav", held + play([(0, 32, 36)], .2, overtones=1) + play([(0, 32, 40)], .03, overtones=1), seconds=16); write(d / "once.wav", louder(held, 10) + play([(5, .9, 40), (21, .9, 40)], .08, overtones=1), seconds=16)
        close = [(k, .9, pitch) for pitch in (28, 31) for k in range(16)]; write(d / "close.wav", play(close, .1, overtones=1), seconds=8); write(d / "close-gap.wav", play(close, .1, overtones=1, without=(7,)), seconds=8)
        rare = [(k * .5, .45, 40 if k % 6 == 5 else (36, 56, 45, 48)[k % 4]) for k in range(80)] + [(k * .5, .45, (68, 57, 60, 48)[k % 4]) for k in range(80)]; write(d / "rare.wav", play(rare, .07), seconds=20)
        few = play([note for note in LEAD[:40] if note[0] < 12], .1); write(d / "few.wav", few, seconds=20); write(d / "hiss.wav", few + strike([(0, 0, 0)], noise(20, 0, seed=4), .0002), seconds=20)
        for before, name, sound in (*((f"{name}-{what}", "cut", "equalizer=f=175:t=q:w=8:g=-5") for name, *_ in cls.QUICK for what in ("full", "gap")), *((f"{name}-{what}", "cut", "equalizer=f=175:t=q:w=8:g=-5") for name in ("fast", "slow") for what in ("full", "last")), ("low", "cut", "equalizer=f=82:t=q:w=9:g=-20"), ("notch", "cut", "equalizer=f=65.4:t=q:w=12:g=-45"), ("once", "cut", "equalizer=f=82.4:t=q:w=3:g=-30"), ("steep", "cut", "equalizer=f=164.8:t=q:w=12:g=-20"), ("lead-full", "boost", "equalizer=f=1046:t=q:w=3:g=18"), *((name, *two) for name in ("low", "rare") for two in (("two", "equalizer=f=66:t=q:w=7:g=-15,equalizer=f=102:t=q:w=7:g=-18"), ("without", "highpass=f=130:p=2,highpass=f=130:p=2"))), *((name, "cut", "equalizer=f=392:t=q:w=3:g=-12") for name in ("few", "hiss")), ("few", "half", "equalizer=f=392:t=q:w=3:g=-6")):
            subprocess.run(["ffmpeg", "-v", "error", "-i", d / f"{before}.wav", "-af", sound, "-c:a", "pcm_f32le", d / f"{before}-{name}.wav"], check=True)
        for name, sound in (("cut", "equalizer=f=400:t=q:w=3:g=-12"), ("wide", "equalizer=f=400:t=q:w=1:g=-12"), ("gain", "volume=-3dB"), ("right", "pan=stereo|c0=c0|c1=.5*c1"), ("squeezed", "acompressor=threshold=-30dB:ratio=8:attack=5:release=60")):
            subprocess.run(["ffmpeg", "-v", "error", "-i", d / "before.wav", "-af", sound, "-c:a", "pcm_f32le", d / f"{name}.wav"], check=True)

    def worse(self, status, before, after, *more, original="original", notes=("--midi", "song.mid", "--track", "lead"), **says):
        return self.expect(status, "got_worse.py", *(f"{name}.wav" for name in (original, before, after)), "--bpm", 120, *notes, *more, cwd=self.d, **says)
    def test_got_worse_nothing(self): self.worse(0, "soft", "original", says=("raised by +2.3 dB (before) and +0.0 dB (after)", "ranges: ", "notes: 128 places", "-> 0.0 dB on average; 0 worse by more than 2 dB, 128 better"))
    def test_got_worse_every_note(self): text = self.worse(1, "original", "soft", "--louder", 0, says=("raised by +0.0 dB (before) and +0.0 dB (after)", "128 worse"), never="..."); self.assertEqual(text.split("notes: ")[1].count("\n  bar "), 128)
    def test_got_worse_one_note(self):
        text = self.worse(1, "original", "one", "--louder", 0, says="; 2 worse by more than 2 dB, 0 better"); self.assertEqual(sorted(line[:30].split() for line in text.split("notes: ")[1].splitlines()[1:]), [["bar", "6", "beat", beat, "G4", "lead"] for beat in ("1", "1.5")])
        self.assertRegex(text, r"bar 6 beat 1 G4 lead +from  [+-]0\.\d to -1[12]\.\d"); self.assertRegex(text, r"bar 6 middle \d+ Hz")
    def test_got_worse_a_note_that_its_neighbours_hide_in_the_ranges(self): self.worse(1, "original", "hidden", "--louder", 0, says=("dB on average; 0 worse", "; 2 worse by more than 2 dB"))
    def test_got_worse_the_last_note_of_a_bar(self):
        text = self.worse(1, "original", "last", "--louder", 0, says="bar 7 middle 504 Hz"); self.assertNotIn("bar 8 ", text); self.assertNotIn("bar 5 ", text)
        self.assertEqual([line.split()[1] for line in text.split("notes: ")[1].splitlines()[1:]], ["7", "7", "6", "6"])
    def test_got_worse_two_parts_cancel_each_other(self): self.worse(1, "original", "cancels", "--louder", 0, says=("bar 11 beat 1 ", "; 8 worse by more than 2 dB"))
    def test_got_worse_only_the_bars_that_are_asked_for(self): self.worse(0, "original", "one", "--louder", 0, "--bars", "1-5,7-16", says="0 worse"); self.worse(1, "original", "one", "--louder", 0, "--bars", 6, says="notes: 8 places"); self.worse(2, "original", "one", "--bars", 30, says="ends")
    def test_got_worse_a_larger_limit(self): self.worse(0, "original", "one", "--louder", 0, "--limit", 20)
    def test_got_worse_the_sides(self): text = self.worse(1, "original", "narrow", "--louder", 0, notes=(), never="notes:"); self.assertIn(" sides ", text); self.assertNotIn(" middle ", text)
    def test_got_worse_a_range_far_below_the_loudest_is_left_out(self):
        self.worse(0, "trace", "between", "--louder", 0, original="trace", notes=(), says="0 worse"); self.worse(1, "clear", "between", "--louder", 0, original="clear", notes=(), says=("16 worse", "bar 2 middle 5080 Hz"))
    def test_got_worse_a_softer_mix_is_raised(self): self.worse(0, "quiet", "original", says=("raised by +6.0 dB (before) and +0.0 dB (after)", "from the original 0.0 -> 0.0 dB")); self.worse(0, "original", "quiet", says="from the original 0.0 -> 0.0 dB")
    def test_got_worse_a_file_that_begins_before_bar_1(self): self.expect(0, "got_worse.py", "early.wav@1", "original.wav", "early.wav@1", "--bpm", 120, "--midi", "song.mid", "--track", "lead", cwd=self.d, says="0 worse")
    def test_got_worse_another_song(self): self.worse(2, "other", "other"); self.worse(2, "original", "other")
    def test_got_worse_shorter_than_a_bar(self): self.worse(2, "short", "short", original="short", notes=(), says="shorter than one bar")
    def test_got_worse_one_mix_is_cut_off(self):
        for seconds in (20, 30, 31):
            for pair in (("original", f"to-{seconds}"), (f"to-{seconds}", "original")):
                with self.subTest(pair): self.worse(2, *pair, notes=(), says=(f"to-{seconds}.wav ends {seconds}.0 s", "goes on with sound", "--bars"))
        self.worse(0, "original", "to-20", "--bars", "1-10", notes=(), says="0 worse"); self.worse(2, "original", "to-31", "--bars", "15-16", notes=(), says="to-31.wav ends 31.0 s")
        self.worse(2, "original", "original", original="to-31", says="to-31.wav ends 31.0 s"); self.worse(2, "to-31", "to-31", says="to-31.wav ends 31.0 s")
    def test_got_worse_a_twentieth_of_a_second_is_missing(self):
        for status, seconds, bars in ((2, 28.75, ()), (0, 28.795, ()), (0, 28.75, ("--bars", "1-16"))):      # with named bars the end of the last one is only as exact as --bpm
            with self.subTest(seconds=seconds, bars=bars): self.expect(status, "got_worse.py", "steady.wav", "steady.wav", f"steady-{seconds}.wav", "--bpm", 133.3333, *bars, cwd=self.d, says="0 worse" if status == 0 else "goes on with sound")
    def test_got_worse_looks_exactly_up_to_the_end_of_the_named_bars(self):
        sys.path.insert(0, str(made.SCRIPTS)); self.addCleanup(sys.path.remove, str(made.SCRIPTS)); from sound import RATE, must_end_together; files = [("short.wav", 0), ("long.wav", 0)]
        short, long = ([[.1] * RATE + [0] * (rest // 2) + [.1] * (rest // 2)] * 2 for rest in (0, RATE // 10)); must_end_together(files, [short, long], 1.05)       # silence up to there, sound right after it
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()) as said: must_end_together(files, [short, long], 1.08)
        self.assertIn("short.wav ends 1.0 s", said.getvalue())
    def test_got_worse_sound_after_the_named_bars_does_not_matter(self):
        for original, before, after in (("to-19.95", "to-22", "to-22"), ("to-22", "to-19.95", "to-22"), ("to-22", "to-22", "to-19.95")):
            with self.subTest(original=original, before=before): self.worse(0, before, after, "--bars", "1-10", original=original, notes=(), says="0 worse"); self.worse(2, before, after, "--bars", "1-11", original=original, notes=(), says="ends 19.9 s")
        self.worse(0, "to-22", "to-20", "--bars", "1-10", "--bpm", 119.7, original="to-22", notes=(), says="0 worse"); self.worse(2, "rises", "rises-19", "--bars", "1-10", original="rises", notes=(), says="rises-19.wav ends 19.0 s")
    def test_got_worse_silence_after_the_end(self): self.worse(0, "original", "tail", says="0 worse"); self.worse(0, "tail", "original", says="notes: 128 places")
    def test_got_worse_the_last_bar_with_a_rounded_tempo(self):
        for bars in ((), ("--bars", "16"), ("--bars", "15-16")):
            with self.subTest(bars): self.expect(1, "got_worse.py", "bars.wav", "bars.wav", "bars-last.wav", "--bpm", 133.3333, *bars, cwd=self.d, says="  bar 16 middle ")
        self.expect(2, "got_worse.py", "bars.wav", "bars.wav", "bars-last.wav", "--bpm", 133.3333, "--bars", "17", cwd=self.d, says="ends 28.8 s")
    def test_got_worse_a_moment_after_the_last_bar_is_no_bar(self):
        for status, bpm, said in ((0, 133.6, {"never": "bar 17"}), (1, 134.2, {"says": "  bar 17 "})):
            with self.subTest(bpm): self.expect(status, "got_worse.py", "steady.wav", "steady.wav", "steady-last.wav", "--bpm", bpm, cwd=self.d, **said)
    def test_got_worse_wrong_words(self): self.worse(2, "soft", "original", notes=("--midi", "song.mid"), says="--midi needs --track"); self.worse(2, "soft", "original", notes=("--midi", "song.mid", "--track", "flute"), says="no notes in flute"); self.expect(2, "got_worse.py", "original.wav", "soft.wav", "one.wav", "--bpm", 0, cwd=self.d, says="--bpm must be above 0")

    def curve(self, status, after, planned, *more, before="before", **says): return self.expect(status, "eq_curve.py", *(f"{name}.wav" for name in (before, after, planned)), *more, cwd=self.d, **says)
    def test_eq_curve_the_same(self): text = self.curve(0, "cut", "cut", says="\n0 of "); self.assertAlmostEqual(float(next(line for line in text.splitlines() if line.startswith("G4 ")).split()[2]), -11.3, delta=.4)
    def test_eq_curve_wider_than_planned(self): text = self.curve(1, "wide", "cut", says=" instead of "); self.assertRegex(text, r"\nC4 +262 +-\d+\.\d +-\d\.\d \*")
    def test_eq_curve_a_larger_limit(self): self.curve(0, "wide", "cut", "--limit", 9)
    def test_eq_curve_the_level_counts(self): self.curve(1, "gain", "before", says="-3.0 instead of +0.0 dB")
    def test_eq_curve_both_sides_count(self): self.curve(1, "right", "before", says="-2.0 instead of +0.0 dB")
    def test_eq_curve_something_else_was_done(self):
        for after in ("squeezed", "late", "notes"):
            with self.subTest(after): self.curve(2, after, "cut", says=f"{after}.wav is not before.wav with another EQ")
        self.curve(2, "cut", "notes", says="notes.wav is not before.wav")
    def test_eq_curve_one_note_is_missing_or_added(self):
        for name in ("lead", "fast", "chord"):
            for what, word in (("first", "weaker"), ("middle", "weaker"), ("last", "weaker"), ("more", "louder")):
                with self.subTest(name=name, what=what): self.curve(2, f"{name}-{what}", f"{name}-full", before=f"{name}-full", says=(f"{name}-{what}.wav does not play what {name}-full.wav plays", word))
            self.curve(0, f"{name}-softer", f"{name}-full", before=f"{name}-full")
        self.curve(2, "lead-middle", "lead-full", before="lead-full", says="6.4 s after its start, G4 is much weaker than"); self.curve(2, "lead-more", "lead-full", before="lead-full", says="10.4 s after its start, E5 is much louder"); text = self.curve(2, "fast-first", "fast-full", before="fast-full", says="0.0 s after its start, E2 is much weaker"); self.assertIn(" semitones differ by more than 1 dB", text)
    def test_eq_curve_one_low_note_without_overtones(self): self.curve(2, "deep-middle", "deep", before="deep", says="D2 is much weaker"); self.curve(2, "deep", "deep-middle", before="deep-middle", says="D2 is much louder"); self.curve(0, "deep", "deep", before="deep", says="\n0 of ")
    def test_eq_curve_one_of_many_fast_low_notes(self):
        for name, *_ in self.QUICK:
            with self.subTest(name): self.curve(2, f"{name}-gap-cut", f"{name}-full-cut", before=f"{name}-full", says="is much weaker"); self.curve(2, f"{name}-full-cut", f"{name}-gap-cut", before=f"{name}-gap", says="is much louder"); self.curve(0, f"{name}-full-cut", f"{name}-full-cut", before=f"{name}-full", says="\n0 of ")
    def test_eq_curve_names_the_place_where_the_two_files_differ(self):        # another pitch is clearly heard only where the last note is missing, so it looks odd everywhere else
        for name, at in (("fast", 9.8), ("slow", 7.4)):
            with self.subTest(name): self.curve(2, f"{name}-last-cut", f"{name}-full-cut", before=f"{name}-full", says=f"plays: {at} s after its start, E2 is much weaker"); self.curve(2, f"{name}-full-cut", f"{name}-last-cut", before=f"{name}-last", says=f"plays: {at} s after its start, E2 is much louder")
    def test_eq_curve_one_of_two_low_notes_close_together(self): self.curve(2, "close-gap", "close", before="close", says="is much weaker"); self.curve(2, "close", "close-gap", before="close-gap", says="is much louder")
    def test_eq_curve_the_reason_comes_last(self):
        done = subprocess.run([sys.executable, "-B", str(made.SCRIPTS / "eq_curve.py"), "lead-full.wav", "lead-middle.wav", "lead-full.wav"], cwd=self.d, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env={**os.environ, "CHECK_WORKERS": "1"}); self.assertIn("does not play", done.stdout.splitlines()[-1])
    def test_eq_curve_a_pitch_that_sounds_only_once_is_missing(self): self.curve(2, "lead-full", "lead-more", before="lead-more", says="10.4 s after its start, E5 is much weaker")
    def test_eq_curve_the_equalizer_was_not_put_on(self): self.curve(1, "low", "low-cut", before="low", says="at 82 Hz: +0.0 instead of -")
    def test_eq_curve_far_from_the_planned_one(self):
        for name in ("low", "rare"):
            with self.subTest(name): self.curve(1, f"{name}-two", f"{name}-without", before=name, says="at 31 Hz: -0.")
            with self.subTest(name, what="a pitch that the first file hides comes back"): self.curve(1, name, f"{name}-without", before=f"{name}-without")
        self.curve(1, "notch", "notch-cut", before="notch-cut", says="at 65 Hz: +4"); self.curve(1, "once-cut", "once", before="once", says="at 82 Hz: -")
        self.curve(1, "lead-full-boost", "lead-full", before="lead-full", says="at 1047 Hz: +18.0 instead of +0.0 dB")
    def test_eq_curve_a_steep_cut_as_planned(self): self.curve(0, "steep-cut", "steep-cut", before="steep", says="\n0 of ")
    def test_eq_curve_noise_in_a_long_rest(self): self.curve(0, "few-cut", "hiss-cut", before="hiss", says="\n0 of "); self.curve(0, "hiss-cut", "few-cut", before="few", says="\n0 of "); self.curve(1, "few-half", "hiss-cut", before="hiss", says="at 392 Hz: -6.0 instead of -12.0 dB")
    def test_eq_curve_one_file_is_cut_off(self): self.curve(2, "lead-short", "lead-full", before="lead-full", says="lead-short.wav ends 19.0 s")
    def test_eq_curve_the_start_is_given(self): self.expect(0, "eq_curve.py", "before.wav", "late.wav@0.3", "before.wav", cwd=self.d)
    def test_eq_curve_silence(self):
        for before, after, planned in (("silent", "cut", "cut"), ("before", "silent", "cut"), ("before", "cut", "silent")):
            with self.subTest(before=before, after=after): self.curve(2, after, planned, before=before, says="silent.wav is silent")
