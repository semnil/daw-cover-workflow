"""Scripts that compare the notes of a MIDI file with a sound, or measure notes in it"""
import made
from made import BASS, CHORD, HAT, KICK, LEAD, SNARE, SONG, again, midi, noise, play, strike, tone, write

BOOM, SNAP, TICK = tone(33, .3, 1, 60), noise(.15, 200, .3, 2), noise(.05, 600, -.7, 3)      # three made-up drums: a low tone, a noise, a bright click


class Melody(made.Case):
    """check_notes, note_times, note_ends, note_levels, note_sides, lost_notes, whole_chords, pitch_table"""
    @classmethod
    def make(cls):
        d = cls.d; midi(d / "song.mid", SONG); third = [k for k in range(64) if k % 16 == 3]
        write(d / "lead.wav", play(LEAD)); write(d / "lead-hole.wav", play(LEAD, without=third)); write(d / "lead-short.wav", play(LEAD, longer=-.3)); write(d / "lead-again.wav", play(LEAD, .1))
        write(d / "lead-late.wav", play(LEAD), lead=.03); write(d / "lead-one-hole.wav", play(LEAD, without=[20])); write(d / "lead-sways.wav", play(LEAD, change={k: -6 for k in range(16, 32)}))
        write(d / "lead-left.wav", play(LEAD, .3, .1)); write(d / "lead-right.wav", play(LEAD, .1, .3))
        write(d / "chord.wav", play(CHORD, .1)); write(d / "chord-two.wav", play([n for n in CHORD if n[2] not in (52, 57)], .1)); write(d / "short.wav", play(LEAD[:4]), seconds=2)

    def notes(self, status, sound, **more): return self.expect(status, "check_notes.py", self.d / "song.mid", self.d / sound, "--bpm", 120, "--repeat", "1-16/4", "--tracks", "lead", **more)
    def test_check_notes_all_there(self): self.notes(0, "lead.wav")
    def test_check_notes_a_missing_note(self): self.notes(1, "lead-hole.wav", says=("bar 1 4-1", "silent"))

    def test_thinning_both_notes_and_audio_can_hide_lost_attacks(self):
        kept = [note for i, note in enumerate(LEAD) if i % 16 != 3]
        score = midi(self.d / "thinned.mid", {"lead": kept})
        self.expect(0, "check_notes.py", score, self.d / "lead-hole.wav", "--bpm", 120,
                    "--repeat", "1-16/4", "--tracks", "lead", says="60 of 60 notes checked, 0 in trouble")
        self.notes(1, "lead-hole.wav", says=("64 of 64 notes checked", "4 silent"))

    def test_missing_key_and_local_accent_are_independent(self):
        silent_key = [i for i, (_, _, pitch) in enumerate(LEAD) if pitch == 72]
        self.assertEqual(len(silent_key), 4)
        for name, missing in (("unmapped.wav", silent_key), ("restored.wav", [])):
            write(self.d / name, play(LEAD, without=missing, change={10: 6}))
            self.notes(1 if missing else 0, name, says="4 silent" if missing else "0 in trouble")
            self.levels(1, name, says="6.0 dB")

    def test_check_notes_no_such_track(self): self.expect(2, "check_notes.py", self.d / "song.mid", self.d / "lead.wav", "--bpm", 120, "--repeat", "1-16/4", "--tracks", "guide")

    def times(self, status, sound, **more): return self.expect(status, "note_times.py", self.d / "lead.wav", self.d / sound, "--midi", self.d / "song.mid", "--track", "lead", "--bpm", 120, **more)
    def test_note_times_equal(self): self.times(0, "lead-again.wav")
    def test_note_times_too_short(self): self.times(1, "lead-short.wav")
    def test_note_times_too_late(self): self.times(1, "lead-late.wav")
    def test_note_times_no_such_file(self): self.times(2, "none.wav")

    def test_utf8_guide_name_selects_the_intended_track(self):
        guide = "\u30ac\u30a4\u30c9\u30e1\u30ed\u30c7\u30a3\u30fc"
        path = midi(self.d / "named.mid", {guide: LEAD, "backing": BASS})
        self.expect(1, "note_times.py", self.d / "lead.wav", self.d / "lead-late.wav",
                    "--midi", path, "--track", guide, "--bpm", 120, says="later")

    def ends(self, status, sound, **more): return self.expect(status, "note_ends.py", self.d / "song.mid", self.d / sound, "--track", "lead", "--bpm", 120, "--original", self.d / "lead.wav", "none", "--original", self.d / "lead-again.wav", "none", **more)
    def test_note_ends_equal(self): self.ends(0, "lead.wav", says="0 off")
    def test_note_ends_too_short(self): self.ends(1, "lead-short.wav", says="short")
    def test_note_ends_no_such_file(self): self.ends(2, "none.wav")

    def levels(self, status, sound, **more): return self.expect(status, "note_levels.py", self.d / "song.mid", self.d / sound, "--track", "lead", "--bpm", 120, **more)
    def test_note_levels_even(self): self.levels(0, "lead.wav")
    def test_note_levels_swaying(self): self.levels(1, "lead-sways.wav")
    def test_note_levels_no_such_file(self): self.levels(2, "none.wav")

    def sides(self, status, sound, **more): return self.expect(status, "note_sides.py", self.d / "song.mid", self.d / "lead-left.wav", self.d / sound, "--track", "lead", "--with", "none", "--bpm", 120, **more)
    def test_note_sides_equal(self): self.sides(0, "lead-left.wav", says="0 off")
    def test_note_sides_other_side(self): self.sides(1, "lead-right.wav", says="other side")
    def test_note_sides_no_such_file(self): self.sides(2, "none.wav")

    def lost(self, status, sound, **more): return self.expect(status, "lost_notes.py", self.d / sound, self.d / "lead.wav", "--midi", self.d / "song.mid", "--track", "lead", "--bpm", 120, **more)
    def test_lost_notes_none(self): self.lost(0, "lead-again.wav")
    def test_lost_notes_one(self): self.lost(1, "lead-one-hole.wav", says="missing")
    def test_lost_notes_no_such_file(self): self.lost(2, "none.wav")

    def chords(self, status, sound, **more): return self.expect(status, "whole_chords.py", self.d / sound, "--midi", self.d / "song.mid", "--track", "chord", "--bpm", 120, **more)
    def test_whole_chords_all_notes(self): self.chords(0, "chord.wav")
    def test_whole_chords_one_note_is_never_played(self): self.chords(1, "chord-two.wav")
    def test_whole_chords_no_such_file(self): self.chords(2, "none.wav")

    def test_pitch_table(self): self.expect(0, "pitch_table.py", self.d / "lead.wav", "--bpm", 120, "--repeat", "1-16/4", says=("C4", "G4"))

    def test_pitch_table_a_replayed_chord_can_look_like_a_delay(self):
        notes = [(bar * 4 + beat, .28, pitch) for bar in range(8) for beat in (0, 2) for pitch in (65, 69, 72)]
        first = play(notes, .08, overtones=1)
        delay = [(t + .75 * made.BEAT, wave, left / 2, right / 2) for t, wave, left, right in first]
        replay = play([(beat + .75, length, pitch) for beat, length, pitch in notes], .04, overtones=1)
        reports = []
        for name, events in (("delay.wav", delay), ("replay.wav", replay)):
            write(self.d / name, first + events, seconds=16)
            reports.append(self.expect(0, "pitch_table.py", self.d / name, "--bpm", 120,
                                       "--repeat", "1-8/1", "--range", "F4-C5",
                                       says=("3 sixteenths later", "candidates", "fresh strike")))
        self.assertEqual((self.d / "delay.wav").read_bytes(), (self.d / "replay.wav").read_bytes())
        self.assertEqual(reports[0], reports[1])

    def test_pitch_table_file_too_short(self): self.expect(2, "pitch_table.py", self.d / "short.wav", "--bpm", 120, "--repeat", "1-16/4")


class Drums(made.Case):
    """check_hits, long_rings"""
    @classmethod
    def make(cls):
        d = cls.d; midi(d / "drums.mid", {"kick": KICK, "snare": SNARE, "hat": HAT}); midi(d / "more.mid", {"kick": KICK + again([(1.5, .2, 36)], 16, 4), "snare": SNARE, "hat": HAT})
        hiss = (0., noise(32, 0, 0, 5), .001, .001)      # no separated sound is quite silent
        cls.beat = [hiss] + strike(KICK, BOOM) + strike(SNARE, SNAP) + strike(HAT, TICK); write(d / "drums.wav", cls.beat)
        crash = noise(3.8, 7, -.7, 4); write(d / "crash.wav", cls.beat + [(16., crash, .2, .2)]); write(d / "none.wav", [], seconds=2)

    def hits(self, status, notes, sound="drums.wav", **more): return self.expect(status, "check_hits.py", self.d / notes, self.d / sound, "--bpm", 120, "--repeat", "1-16/1", "--export", **more)
    def test_check_hits_all_there(self): self.hits(0, "drums.mid")
    def test_check_hits_a_hit_that_does_not_sound(self): self.hits(1, "more.mid", says="kick")
    def test_check_hits_no_such_file(self): self.hits(2, "drums.mid", "nothing.wav")

    def rings(self, status, sound, **more): return self.expect(status, "long_rings.py", self.d / sound, "--bpm", 120, "--at", "9:1-1", "--repeat", "1-16/1", **more)
    def test_long_rings_a_cymbal(self): self.rings(0, "crash.wav")
    def test_long_rings_no_cymbal(self): self.rings(1, "drums.wav")
    def test_long_rings_file_too_short(self): self.rings(2, "none.wav")


class Voices(made.Case):
    """compare_stems, glide_end"""
    @classmethod
    def make(cls):
        d = cls.d; words = again([(0, .9, 60), (1, .4, 62), (1.5, .4, 64), (2, 1.6, 65)], 8, 8)
        write(d / "whole.wav", play(words)); write(d / "dropped.wav", play(words, without=[9])); write(d / "other.wav", play(words, .1))
        def slide(late=0.): return [n for b in range(4) for n in ((b * 4, 1, 59), (b * 4 + 1 + (late if b % 2 else 0), 2 - (late if b % 2 else 0), 57))]
        write(d / "slide.wav", play(slide()), seconds=9); write(d / "loose.wav", play(slide(.3)), seconds=9)

    def stems(self, status, one, two, **more): return self.expect(status, "compare_stems.py", "--bpm", 120, "--at", "1,3,5,7", f"one={self.d / one}", f"two={self.d / two}", **more)
    def test_compare_stems_whole(self):
        self.stems(0, "whole.wav", "other.wav", says=("one: 0 possible gaps", "two: 0 possible gaps"), never="best:")

    def test_compare_stems_a_dropped_word(self):
        self.stems(1, "whole.wav", "dropped.wav", says=("one: 0 possible gaps", "two: 2 possible gaps"), never="best:")

    def test_compare_stems_a_consistently_missing_phrase_cannot_win(self):
        write(self.d / "partial.wav", play(again([(0, .9, 60)], 8, 8)))
        self.expect(1, "compare_stems.py", "--bpm", 120, "--repeat", "1-2=5",
                    f"one={self.d / 'dropped.wav'}", f"two={self.d / 'partial.wav'}",
                    says=("one 2 of 15", "two 0 of 4", "unsplit original"), never="best:")

    def test_compare_stems_shared_gaps_need_the_original(self):
        self.stems(0, "dropped.wav", "dropped.wav", says=("quiet in every voice at bar 5", "shared quiet positions: 2",
                                                         "one: 0 possible gaps", "unsplit original"), never="best:")

    def test_compare_stems_no_such_file(self): self.stems(2, "whole.wav", "none.wav")

    def glide(self, status, sound, **more): return self.expect(status, "glide_end.py", self.d / sound, "--bpm", 120, "--to", "A3", "--at", "1:2-1,2:2-1,3:2-1,4:2-1", **more)
    def test_glide_end_the_same_everywhere(self): self.glide(0, "slide.wav")
    def test_glide_end_places_that_disagree(self): self.glide(1, "loose.wav")
    def test_glide_end_no_such_file(self): self.glide(2, "none.wav")
