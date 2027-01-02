"""Scripts that measure level, width and single hits against the original"""
import made
from made import BASS, CHORD, HAT, KICK, LEAD, SNARE, SONG, again, louder, midi, noise, play, strike, tone, write

HIGH = 48000                                            # the scripts for drums look at pitches up to 10 kHz
def drum(decay, *pitches, level=.05):
    """A hit made of steady tones; decay: seconds until it is 20 dB softer"""
    import array, math
    return array.array("d", (min(1, i / 24) * 10 ** (-i / HIGH / decay) * sum(level * math.sin(2 * math.pi * hz * i / HIGH + k) for k, hz in enumerate(pitches)) for i in range(int(.4 * HIGH))))
BRIGHT = 1000, 1600, 2500, 4000, 6350, 8000, 10079


class Bands(made.Case):
    """band_levels, two_pictures, mix_parts, find_gains, step_levels, only_one_sounds, short_sounds"""
    @classmethod
    def make(cls):
        d = cls.d; midi(d / "song.mid", {**SONG, "fx": again([(3, .5, 84)], 8, 8)}); dust = noise(32, 0, 0, 6), noise(32, 0, 0, 7)
        cls.lead, cls.chord, cls.bass = play(LEAD, .12), play(CHORD, .08, .05), play(BASS, .15); air = [(0., dust[0], .02, 0), (0., dust[1], 0, .02)]
        write(d / "song.wav", cls.lead + cls.chord + cls.bass + air); write(d / "soft-bass.wav", cls.lead + cls.chord + louder(cls.bass, -8) + air); write(d / "narrow.wav", play(LEAD, .12) + play(CHORD, .065) + cls.bass + [(0., dust[0], .02, .02)])
        write(d / "lead.wav", cls.lead); write(d / "chord.wav", cls.chord); write(d / "bass.wav", cls.bass); write(d / "sum.wav", louder(cls.lead, -3) + louder(cls.chord, 2) + cls.bass)
        fx = again([(3, .5, 84)], 8, 8); write(d / "fx.wav", cls.lead + play(fx, .1)); write(d / "fx-soft.wav", cls.lead + play(fx, .04))
        write(d / "stops.wav", play(LEAD[:32], .12)); write(d / "short.wav", cls.lead, seconds=3); write(d / "silent.wav", [])

    def bands(self, status, trial, *more, **says): return self.expect(status, "band_levels.py", self.d / "song.wav", self.d / trial, "--seconds", 6, "--at", "0,8,16", *more, **says)
    def test_band_levels_equal(self): self.bands(0, "song.wav")
    def test_band_levels_a_soft_bass(self): self.bands(1, "soft-bass.wav", says="*")
    def test_band_levels_equal_width(self): self.bands(0, "song.wav", "--side")
    def test_band_levels_too_narrow(self): self.bands(1, "narrow.wav", "--side", says="no width")
    def test_band_levels_file_too_short(self): self.bands(2, "short.wav")

    def test_two_pictures(self): self.expect(0, "two_pictures.py", self.d / "song.wav", self.d / "narrow.wav", "--seconds", 6, "--out", self.d / "pair.png"); self.assertEqual((self.d / "pair.png").read_bytes()[:4], b"\x89PNG")
    def kept(self, name, script, *words):
        """A file that is there stays as it is, and only --replace writes over it"""
        out = self.d / name; out.write_bytes(b"the work of the user"); self.expect(2, script, *words, "--out", out, says="is there already"); self.assertEqual(out.read_bytes(), b"the work of the user")
        self.expect(0, script, *words, "--out", out, "--replace"); return out.read_bytes()[:4]
    def test_two_pictures_keeps_a_file_that_is_there(self): self.assertEqual(self.kept("there.png", "two_pictures.py", self.d / "song.wav", self.d / "narrow.wav", "--seconds", 6), b"\x89PNG")
    def test_mix_parts_keeps_a_file_that_is_there(self): self.assertEqual(self.kept("there.wav", "mix_parts.py", *self.parts()), b"RIFF")
    def test_two_pictures_no_such_file(self): self.expect(2, "two_pictures.py", self.d / "song.wav", self.d / "none.wav", "--seconds", 6, "--out", self.d / "none.png")

    def parts(self): return self.d / "lead.wav", self.d / "chord.wav", self.d / "bass.wav"
    def test_mix_parts_adds_with_the_faders(self):
        lead, chord, bass = self.parts(); made_here = self.d / "made.wav"; self.expect(0, "mix_parts.py", f"{lead}=-3", f"{chord}=2", bass, "--out", made_here, says="loudest moment")
        self.expect(0, "find_gains.py", made_here, lead, chord, bass, "--seconds", 10, says=("-3.0", "2.0"))
    def test_mix_parts_finds_the_faders_of_an_earlier_mix(self): self.expect(0, "mix_parts.py", *self.parts(), "--like", self.d / "sum.wav", "--out", self.d / "like.wav", says="-3.0")
    def test_mix_parts_an_earlier_mix_of_other_parts(self): self.expect(1, "mix_parts.py", self.d / "lead.wav", self.d / "chord.wav", "--like", self.d / "sum.wav", "--out", self.d / "unlike.wav")
    def test_mix_parts_no_such_file(self): self.expect(2, "mix_parts.py", self.d / "none.wav", "--out", self.d / "nothing.wav")

    def test_find_gains(self): self.expect(0, "find_gains.py", self.d / "sum.wav", *self.parts(), "--seconds", 10, says=("-3.0", "2.0"))
    def test_find_gains_shows_a_shifted_start(self):
        """The files are lined up first, so only `moved` tells that one of them begins 20 ms late. Each step of the finish that uses the script asks for it"""
        for lead, moved in ((0, "+0.0"), (.02, "+20.0"), (-.02, "-20.0")):
            with self.subTest(lead=lead):
                write(self.d / "begins.wav", self.lead + self.chord, lead=lead); write(self.d / "right.wav", self.lead + self.chord)
                self.expect(0, "find_gains.py", self.d / "right.wav", self.d / "begins.wav", "--seconds", 10, says=("both   +0.0", f"moved {moved} ms"))
        steps = [line for line in (made.SKILL / "references" / "master.md").read_text().splitlines() if "`left over` is below" in line or "`left over` below" in line]
        self.assertEqual(len(steps), 2); [self.assertIn("`moved`", line) for line in steps]
    def test_find_gains_a_part_is_missing(self): self.expect(2, "find_gains.py", self.d / "sum.wav", self.d / "chord.wav", self.d / "lead.wav", "--seconds", 10)

    def steps(self, status, mine, **says): return self.expect(status, "step_levels.py", self.d / "song.wav", self.d / mine, "--bpm", 120, "--bars", "1-16", "--period", 4, **says)
    def test_step_levels_equal(self): self.steps(0, "song.wav", says="0 sixteenths apart")
    def test_step_levels_the_chords_are_missing(self): self.steps(1, "lead.wav", says="weaker")
    def test_step_levels_no_such_file(self): self.steps(2, "none.wav")

    def only(self, status, *files, **says): return self.expect(status, "only_one_sounds.py", *(self.d / f for f in files), "--bpm", 120, **says)
    def test_only_one_sounds_none(self): self.only(0, "lead.wav", "lead.wav")
    def test_only_one_sounds_the_pattern_stops_earlier(self): self.only(1, "stops.wav", "lead.wav", says="only in mine")
    def test_only_one_sounds_no_such_file(self): self.only(2, "lead.wav", "none.wav")

    def effects(self, status, mine, **says): return self.expect(status, "short_sounds.py", self.d / "fx.wav", self.d / mine, "--midi", self.d / "song.mid", "--track", "fx", "--bpm", 120, **says)
    def test_short_sounds_equal(self): self.effects(0, "fx.wav")
    def test_short_sounds_too_soft(self): self.effects(1, "fx-soft.wav")
    def test_short_sounds_no_such_file(self): self.effects(2, "none.wav")


class SingleHits(made.Case):
    """hit_balance, hit_decay, hit_width, same_hits, attack_shape"""
    @classmethod
    def make(cls):
        d = cls.d; hits = [(1 + 2 * k, .1, 38) for k in range(16)]; midi(d / "song.mid", {"snare": hits, "few": hits[:3]})
        good, long = drum(.06, *BRIGHT), drum(.3, *BRIGHT)
        def file(name, *events, rate=HIGH, seconds=17): write(d / name, [e for one in events for e in one], seconds, rate=rate)
        file("song.wav", strike(hits, good, .5)); file("strong.wav", strike(hits, good, 1.)); file("long.wav", strike(hits, long, .5)); file("left.wav", strike(hits, good, .6, .1))
        file("one-soft.wav", strike(hits, good, .5, change={5: -4}))
        falling = lambda top: [(.03, tone(top, .15, 1, 60, HIGH), .5, .5)]; one = [(.03, tone(62, .15, 1, 60, HIGH), .5, .5)]
        file("hit.wav", one, seconds=.4); file("same-hit.wav", one, seconds=.4); file("noise-hit.wav", [(.03, noise(.15, 60, 0, 8, HIGH), .3, .3)], seconds=.4)

    def drum(self, status, script, mine, track="snare", *more, **says): return self.expect(status, script, self.d / "song.wav", self.d / mine, "--part", self.d / mine, "--midi", self.d / "song.mid", "--track", track, "--bpm", 120, *more, **says)
    def test_hit_balance_equal(self): self.drum(0, "hit_balance.py", "song.wav")
    def test_hit_balance_too_strong(self): self.drum(1, "hit_balance.py", "strong.wav")
    def test_hit_balance_too_few_hits(self): self.drum(2, "hit_balance.py", "song.wav", "few")
    def test_hit_decay_equal(self): self.drum(0, "hit_decay.py", "song.wav", says="nothing stays")
    def test_hit_decay_too_long(self): self.drum(1, "hit_decay.py", "long.wav", says="stays too long")
    def test_hit_decay_too_few_hits(self): self.drum(2, "hit_decay.py", "song.wav", "few", says="at least 8")

    def width(self, status, mine, **says): return self.expect(status, "hit_width.py", self.d / "song.mid", self.d / "song.wav", self.d / mine, "--track", "snare", "--with", "none", "--bpm", 120, **says)
    def test_hit_width_equal(self): self.width(0, "song.wav")
    def test_hit_width_too_wide(self): self.width(1, "left.wav")
    def test_hit_width_no_such_file(self): self.width(2, "none.wav")

    def same(self, status, new, **says): return self.expect(status, "same_hits.py", self.d / "song.wav", self.d / new, "--midi", self.d / "song.mid", "--track", "snare", "--bpm", 120, **says)
    def test_same_hits_equal(self): self.same(0, "song.wav")
    def test_same_hits_one_is_softer(self): self.same(1, "one-soft.wav")
    def test_same_hits_no_such_file(self): self.same(2, "none.wav")

    def test_attack_shape_the_same_kind(self): self.expect(0, "attack_shape.py", f"{self.d / 'hit.wav'}@0.03", f"{self.d / 'same-hit.wav'}@0.03")
    def test_attack_shape_noise_in_place_of_a_tone(self): self.expect(1, "attack_shape.py", f"{self.d / 'hit.wav'}@0.03", f"{self.d / 'noise-hit.wav'}@0.03")
    def test_attack_shape_no_such_file(self): self.expect(2, "attack_shape.py", self.d / "hit.wav", self.d / "none.wav")
