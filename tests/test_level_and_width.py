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


class SingleNotes(made.Case):
    """note_balance"""
    @classmethod
    def make(cls):
        d = cls.d; bells = again([(6, .8, 120), (7, .8, 108)], 8, 8); many = [(k / 2, .4, 60 + k * 5 % 12) for k in range(128)]
        bars = again([(0, .9, 60), (1, .9, 64), (2, .9, 67), (3, .9, 72)], 16, 4); steps = again([(0, 4, 69)], 8, 8); rings = again([(0, 1, 69)], 16, 4); rare = again([(0, 1, 69)], 3, 20); octaves = again([(0, 1, 69), (3, 4, 57)], 8, 8); pairs = again([(0, 1, 69), (3, 1, 69)], 16, 4); eighths = again([(0, .5, 69)], 8, 8); extra = [(k, .9, 69) for k in range(44)] + [(16, .9, 72), (44, .9, 72)]
        midi(d / "song.mid", {**SONG, "sung": again([(8, .8, 60)], 4, 16), "bells": bells, "many": many, "bars": bars, "steps": steps, "rings": rings, "rare": rare, "octaves": octaves, "extra": extra, "pairs": pairs, "eighths": eighths, "switches": LEAD + [(k / 2, .2, 24) for k in range(128)]})
        cls.rest = play(CHORD, .05, .04, change={k: -(k // 3 * 7 % 11) for k in range(len(CHORD))}) + play(BASS, .1); lead = play(LEAD, .1, fall=6)
        def mix(name, part, file=None, **more): write(d / f"{name}.wav", cls.rest + part, **more); write(d / f"{name}-part.wav", file or part, **more)
        mix("song", lead); mix("soft", lead); write(d / "soft.wav", louder(cls.rest + lead, -7)); write(d / "soft-original.wav", louder(cls.rest + lead, -3)); mix("short", lead, seconds=20); mix("long", lead, seconds=36)
        loop = play(CHORD, .05, .04) + play(BASS, .1); write(d / "loop-original.wav", loop + lead); write(d / "loop.wav", loop + play(LEAD, .1, fall=6, change={10: -8})); write(d / "loop-part.wav", play(LEAD, .1, fall=6, change={10: -8}))
        mix("one", play(LEAD, .1, fall=6, change={10: -8})); mix("pitch", play(LEAD, .1, fall=6, change={k: -5 for k, note in enumerate(LEAD) if note[2] == 72}))
        mix("bright", lead + play([(at, length, pitch + 12) for at, length, pitch in LEAD], .1, fall=6)); mix("fades", play(LEAD, .1, fall=30))
        mix("panned", play(LEAD, .1, .05, fall=6, change={10: -8}), play(LEAD, .2, fall=6, change={10: -8})); mix("faded", play(LEAD, .1, fall=6, change={k: -3 * (k // 10) for k in range(64)}), lead); mix("late", lead, [(at + .013, *more) for at, *more in lead])
        write(d / "faint-original.wav", cls.rest + play(LEAD, .1, fall=6, change={10: -30}))
        for name, others, own, whole in (("doubled", .05, .05, .079), ("under", .1, .02, .1), ("nearly", .05, .1, .11)):
            write(d / f"{name}.wav", play(LEAD[:8], others) + play(LEAD, own)); write(d / f"{name}-part.wav", play(LEAD, own)); write(d / f"{name}-original.wav", play(LEAD[:8], whole) + play(LEAD, own, without=range(8)))
        mix("bells", play(bells, .1, overtones=1)); mix("many-original", play(many, .1)); mix("many", play(many, .1, change={k: -8 if k % 2 else 0 for k in range(128)}))

        for name, what, change in (("ending", bars, lambda k: -8 * (k >= 56)), ("turns", bars, lambda k: -8 * (k // 4 % 2)), ("rising", steps, lambda k: 2.5 * k - 17.5), ("falling", steps, lambda k: -2.5 * k)): mix(name, play(what, .1, change={k: change(k) for k in range(len(what))}), seconds=36)
        mix("rings", play(rings, .1, longer=.9, change={14: -12, 15: -12}), seconds=36); mix("octaves", play(octaves, .1, change={k: -14 for k in range(0, 16, 2)}), seconds=36); mix("extra", play(extra, .1) + play([(12, .9, 72), (40, .9, 72)], .2), seconds=36)
        mix("rare", play(rare, .1), seconds=36); mix("pairs", play(pairs, .1), seconds=36); write(d / "eighths.wav", play(eighths, .1, change={k: 2.6 * k - 18 for k in range(8)}), 36); mix("swells", play([(at + k % 2, 4 - k % 2, pitch) for k, (at, _, pitch) in enumerate(steps)], .1), seconds=36)
        mix("softer", play(LEAD, .1, fall=6, change={k: -8 for k in range(56, 64)}), seconds=36)

    def notes(self, status, name, *more, original="song", track="lead", **says):
        return self.expect(status, "note_balance.py", self.d / f"{original}.wav", self.d / f"{name}.wav", "--part", self.d / f"{name}-part.wav", "--midi", self.d / "song.mid", "--track", track, "--bpm", 120, *more, **says)
    def shifted(self, name, track, bar1, *more, status=2, **says):
        """Bar 1 is given wrong by the same seconds for all files"""
        return self.expect(status, "note_balance.py", *[f"{self.d / name}.wav@{bar1}"] * 2, "--part", f"{self.d / name}-part.wav@{bar1}", "--midi", self.d / "song.mid", "--track", track, "--bpm", 120, *more, **says)
    def listed(self, text): return [line[:20].strip() for line in text.splitlines() if line.startswith("bar ")]
    def row(self, text, pitch): return next(line.split() for line in text.splitlines() if line.startswith(f"{pitch} "))
    def test_note_balance_equal(self): self.notes(0, "song", says=("64 of 64 notes judged", "from the original: 0.0 dB away", "0 notes to play louder"))
    def test_note_balance_the_whole_mix_is_softer(self): self.notes(0, "soft", says="raised by +7.0 dB")
    def test_note_balance_a_softer_copy_of_the_original_changes_nothing(self): self.notes(0, "song", original="soft-original", says=("raised by -3.0 dB", "from the original: 0.0 dB away"))
    def test_note_balance_a_level_that_is_given(self): self.assertEqual(self.row(self.notes(1, "soft", "--louder", 0), "E4")[4], "-7.0")
    def test_note_balance_one_note_is_softer(self):
        text = self.notes(1, "one"); self.assertEqual(self.listed(text), ["bar 3 beat 3"]); line = next(line for line in text.splitlines() if line.startswith("bar ")).split()
        self.assertEqual(line[4:7], ["5.0", "G4", "100"]); self.assertAlmostEqual(float(line[7]), -8, delta=.8); self.assertAlmostEqual(float(line[-1]), .7 * 8, delta=.5)
    def test_note_balance_a_song_that_repeats_itself(self): self.assertEqual(self.listed(self.notes(1, "loop", original="loop-original")), ["bar 3 beat 3"])
    def test_note_balance_one_pitch_is_softer(self):
        text = self.notes(1, "pitch", says="from the middle of their own pitch: 0.0 dB away"); self.assertAlmostEqual(float(self.row(text, "C5")[4]), -5, delta=.5); self.assertLess(abs(float(self.row(text, "E4")[4])), .6); self.assertEqual(len(self.listed(text)), 4)
    def test_note_balance_only_the_bars_that_are_asked_for(self): self.notes(0, "one", "--bars", "5-8", says="16 of 16 notes judged"); self.notes(2, "one", "--bars", "40", says="no note of lead in these bars")
    def test_note_balance_too_many_overtones(self): self.notes(1, "bright", "--louder", 0, says="\n0 notes to play louder or softer, 64 only for their overtones")
    def test_note_balance_a_note_fades_sooner(self): _, _, _, _, _, start, later, *_ = self.row(self.notes(1, "fades"), "C5"); self.assertLess(float(later), float(start) - 3)
    def test_note_balance_fader_and_pan_are_found(self):
        text = self.notes(1, "panned", "--louder", 1.2); self.assertEqual(self.listed(text), ["bar 3 beat 3"]); self.assertAlmostEqual(float(next(line for line in text.splitlines() if line.startswith("bar ")).split()[-1]), 5.6, delta=.5); found = text.split("in the mix at ")[1].split(" dB")[0].split(", "); self.assertAlmostEqual(float(found[0]), -6, delta=.4); self.assertAlmostEqual(float(found[1]), -12, delta=.4)
    def test_note_balance_the_part_begins_elsewhere(self): self.notes(2, "late", says="is not in")
    def test_note_balance_a_part_that_is_faded_in_the_mix_only(self): self.notes(2, "faded", original="faded", says="at one level")
    def test_note_balance_all_files_a_bar_off(self): self.shifted("song", "lead", -2, says="they fit better about 4 beats later")
    def test_note_balance_another_tempo(self): self.expect(2, "note_balance.py", self.d / "long.wav", self.d / "long.wav", "--part", self.d / "long-part.wav", "--midi", self.d / "song.mid", "--track", "lead", "--bpm", 116, says=("beats earlier", "Check --bpm"))
    def test_note_balance_loud_and_soft_passages_are_no_other_place(self):
        for name, track, *some in (("ending", "bars", "1-16", "1", "2", "15-16"), ("turns", "bars", "1-16", "1", "2", "15-16"), ("rising", "steps", "3-4", "9-10"), ("falling", "steps", "1-16", "3-4")):
            for bars in some:
                with self.subTest(name, bars=bars): self.notes(0, name, "--bars", bars, original=name, track=track, says="0 notes to play louder or softer")
    def test_note_balance_a_loud_note_that_rings_on_is_no_other_place(self): self.notes(0, "rings", "--bars", "15-16", original="rings", track="rings", says="2 of 2 notes judged")
    def test_note_balance_the_overtone_of_a_low_note_is_no_other_place(self): self.notes(0, "octaves", original="octaves", track="octaves", says="16 of 16 notes judged")
    def test_note_balance_a_few_sounds_that_are_not_written_are_no_other_place(self): self.notes(0, "extra", original="extra", track="extra", says="46 of 46 notes judged"); self.notes(0, "extra", "--bars", 12, original="extra", track="extra", says="1 of 1 notes judged")
    def test_note_balance_a_bar_off_where_every_bar_is_the_same(self):
        for bar1, bar in ((-2, 1), (2, 16)):
            with self.subTest(bar1=bar1): self.shifted("turns", "bars", bar1, status=1, says=f"\nsilent: the first in bar {bar} beat 1\n")
            with self.subTest(bar1=bar1, bars=bar): self.shifted("turns", "bars", bar1, "--bars", bar, says="Check --bpm")
    def test_note_balance_no_note_sounds_where_it_is_written(self): self.shifted("rare", "rare", -5, says="plays nothing where")
    def test_note_balance_a_note_is_silent_though_the_next_one_sounds(self):
        """The next note of the same pitch begins where the silent one ends, or soon after it"""
        self.notes(0, "pairs", "--bars", 1, original="pairs", track="pairs", says="2 of 2 notes judged"); self.shifted("pairs", "pairs", -2, "--bars", 1, says="plays nothing where")
        for bpm, status, says in ((120, 0, "3 of 3 notes judged"), (128, 2, "plays nothing where")):
            with self.subTest(bpm=bpm): self.expect(status, "note_balance.py", *[self.d / "eighths.wav"] * 2, "--part", self.d / "eighths.wav", "--midi", self.d / "song.mid", "--track", "eighths", "--bpm", bpm, "--bars", "5-9", says=says)
    def test_note_balance_a_sound_that_begins_late_is_there(self): self.notes(0, "swells", original="swells", track="steps", says="8 of 8 notes judged")
    def test_note_balance_keys_that_only_switch_the_instrument(self):
        self.notes(1, "song", original="faint-original", track="switches", says=("63 of 192 notes judged, 128 silent, 1 faint", "\nsilent: the first in bar 1 beat 1\n", "\n0 notes to play louder"))
    def test_note_balance_another_tempo_with_loud_and_soft_passages(self):
        for name, track, bpm, status, says in (("softer", "lead", 128, 2, "Check --bpm"), *((name, "steps", *more) for name in ("rising", "falling") for more in ((112, 1, "silent: the first in bar 15 beat 1"), (128, 2, "Check --bpm")))):
            with self.subTest(name, bpm=bpm): self.expect(status, "note_balance.py", self.d / f"{name}.wav", self.d / f"{name}.wav", "--part", self.d / f"{name}-part.wav", "--midi", self.d / "song.mid", "--track", track, "--bpm", bpm, says=says)
    def test_note_balance_the_part_is_not_in_the_mix(self): self.expect(2, "note_balance.py", self.d / "song.wav", self.d / "song.wav", "--part", self.d / "bells-part.wav", "--midi", self.d / "song.mid", "--track", "bells", "--bpm", 120, says="is not in")
    def test_note_balance_a_note_that_is_sung_is_not_judged(self): self.assertEqual(self.listed(self.notes(1, "one", "--voice", "sung", says="4 sung")), ["bar 3 beat 3"])
    def test_note_balance_a_note_that_is_faint_in_the_original(self): self.notes(0, "song", original="faint-original", says="63 of 64 notes judged, 1 faint")
    def test_note_balance_another_part_plays_the_same_louder(self): self.notes(0, "under", "--louder", 0, original="under-original", says="56 of 64 notes judged, 8 covered")
    def test_note_balance_too_loud_together_but_the_part_is_too_soft(self): self.notes(0, "doubled", "--louder", 0, original="doubled-original", says="56 of 64 notes judged, 8 contradictory")
    def test_note_balance_a_move_that_is_too_small_is_left_out(self): self.notes(0, "nearly", "--louder", 0, original="nearly-original", says=("64 of 64 notes judged", "0 notes to play louder or softer"))
    def test_note_balance_too_high(self): self.notes(0, "bells", original="bells", track="bells", says=("8 of 16 notes judged, 8 too high",))
    def test_note_balance_many_notes(self):
        text = self.notes(1, "many", original="many-original", track="many", says="... the 40 largest of 64; --notes lists all"); self.assertEqual(len(self.listed(text)), 40)
        text = self.notes(1, "many", "--notes", original="many-original", track="many", never="largest"); self.assertEqual(len(self.listed(text)), 64); self.assertEqual(self.listed(text)[:2], ["bar 1 beat 1.5", "bar 1 beat 2.5"])
    def test_note_balance_the_file_ends_early(self): self.notes(2, "short", says="ends")
    def test_note_balance_an_unknown_track(self): self.notes(2, "song", track="flute", says="no notes in flute")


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
