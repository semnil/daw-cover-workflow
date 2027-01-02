"""Scripts that compare the tone of a part with the original, with an accepted trial, or with the sound before"""
import math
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
