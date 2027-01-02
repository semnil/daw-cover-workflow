# Match the sound

Read this before you make the settings of an instrument. To choose or change the instrument itself, read [Choose another instrument](#choose-another-instrument) first. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts). Some steps touch the screen: read [Screen](screen.md) before the first click.

Contents: [Order](#order-of-the-work) · [Length](#match-the-length) · [Accepted settings](#keep-the-settings-of-an-accepted-sound) · [Synth after a trial](#rebuild-a-trial-with-a-synth) · [Another instrument](#choose-another-instrument) · [New sound first](#measure-a-new-sound-first) · [First moment of a drum](#compare-the-first-moment-of-a-drum) · [Drum stays too long](#does-a-drum-stay-too-long) · [Guide](#choose-the-sound-of-a-guide) · [Patches](#change-a-patch-only-where-needed) · [Short sounds](#short-sounds-in-a-sampler)

## Order of the work

Use the sections for the problem at hand. Separate a required correction from a proposed improvement. For the latter, agree which difference matters and how to judge it in the whole backing before trying settings.

Before adjusting a single accent, [verify the surrounding notes in the instrument output](export.md#check-every-midi-note-against-audio). Restore missing sounds first. Compare the corrected passage with the original and stem, then adjust the note's level and tone only if the difference remains.

Before you make anything:

1. Choose the bars of the original to compare with, if possible without drums and voice.
2. Choose the bands and places that reveal the problem. Use `--limit` to flag candidate differences. Check the threshold on comparable material before relying on it.

Then:

3. Write the value of every knob that you set into a note, and save the setting under a name of its own ([how](#keep-the-settings-of-an-accepted-sound)). A list of numbers can be made again, a turned knob cannot.
4. For a single wave, switch the others off. Moving a balance between waves to one end can leave some of the others in: see in the window that they are off.
5. Measure overtones, decay **and** bands from the first export on, at all places that will be heard. `--louder` takes what was made softer on purpose.

   ```bash
   python3 scripts/tone_compare.py original.wav@0.05 trial.wav --midi song.mid --track bass --bpm 120 --louder 8
   python3 scripts/band_levels.py original.wav@0.05 trial.wav --seconds 8 --at 48,64,80 --louder 8
   ```

6. Treat `*` as a reason to inspect the sound. Check unmarked outliers too. Compare against the original at the same position before editing. Keep applicable commands in one [check list](export.md#write-a-check-list).
7. When a band differs at some places only, measure the song before the split there. Stems lose treble in places. If the song has it, leave the sound.
8. Compare repeated notes at several positions. Preserve intentional accents and changes in level.

   ```bash
   python3 scripts/note_levels.py song.mid bass.wav --track bass --bpm 120
   ```

   Two waves in one bass sway; one wave does it less. Very soft notes behind a loud one are hidden by its tail and not measured; the first line tells how many.
9. Export only the changed part for comparison. Check it in context before accepting it. A value inside the limit cannot settle a listening decision. For level alone see [how far to go](mix.md#how-far-to-go), and after the user wants known differences corrected, [the order for that](tune.md#order).

## Match the length

Do this for every part after its notes are written and before the user listens. The checks for pitch and place do not notice wrong lengths, and wrong lengths change the feel of the song. If one sound carries several parts, [separate extra attacks from lingering tails](chords.md#check-extra-notes-in-a-mixed-stem) before shortening notes or changing the release for the whole track.

Before changing a part, check the relevant findings together, including missing notes, length, decay, echoes and stereo position where applicable. Group related corrections. After approval, apply only changes the user requested or agreed to. Recheck what they affect.

**When the user names one part, measure the same point in all parts.** Where reverb and width are set per track, correcting one leaves the others as they were, and the same remark can come back for the next part. When you find the same difference in a part that was not named, ask whether to change that part too, without saying what you measured. Tell where and how much [after the answer](../SKILL.md#the-request-and-the-answer).

**Compare a note that grows or fades at its loudest moment too**, not only over the passage. The level of the passage can fit while the peak of the swell is far too soft. List the level of that pitch every quarter beat in both, and draw the curve with a controller.

**For drums, compare the [first moment](#compare-the-first-moment-of-a-drum) before you match decay and brightness.** When it is another kind of sound, suggest another sound instead of matching the tail.

**Split "too long" and "too short" into four.** Otherwise you change notes and it still does not fit.

| What | Meaning | Measure | Correct |
|---|---|---|---|
| Length of the note | how long the key is down | `note_times.py` for one note at a time, `note_ends.py` for chords | the MIDI note |
| Release | what sounds after the key is up | `step_levels.py`, level between the notes | the instrument |
| Decay | how fast it gets softer while the key is down | `tone_compare.py`, `+60` to `+240` (`.`: the note has ended) | the instrument; note by note see item 6 |
| Echo | a delayed copy of the source | [echoes](effects.md#measure-echoes-left-and-right) | adjust the delay or the offset copy. Add a MIDI note only for a [fresh attack in the original](chords.md#trace-a-chord-across-stems) |

1. **When two separations are available, first measure how far they differ.** Do not aim finer than that. `note_ends.py` measures it by itself and passes 20 ms or this difference, whichever is larger. For `note_times.py` give it two stems ([Bass](bass.md), item 4).
2. Use comparable repeats where available. Verify candidate endings against a second observation such as the unsplit recording. Without reliable repeats or an independent comparison, listen to individual events and record uncertainty rather than forcing a correction.

   ```bash
   python3 scripts/note_times.py stem-a.wav@0.05 bass.wav --midi song.mid --track bass --bpm 120
   python3 scripts/note_ends.py song.mid chord.wav --track chord --bpm 120 --original stem-a.wav@0.05 pad,lead --original stem-b.wav@0.05 pad,lead
   ```

   - `--original` takes a file and the names of the other tracks in it. A name that you forget makes the script measure the end of another sound.
   - **Rows are candidates.** Some point the wrong way.
   - 2 means that no note could be decided, which happens where many sounds overlap.
   - A part whose length changes inside the song is measured section by section with `--bars`.
   - When one of the two sounds only decays faster, `long` or `short` appears although the length fits. Compare further down too, at 12 dB below the start (`note_times.py` does this for single notes; there is no script for chords yet). If it fits there, correct the decay of the instrument and leave the note.
3. **Look at the song before the split too**, because stems lose the end of a note. Run `note_ends.py` again with one stem and the song, and name every sounding track except the drums for the song. A bass that goes on all the time covers all pitches with its overtones; then add `--dull 60`, which counts only ten overtones of notes below middle C. A bright bass has more, so the result can be wrong. When 2 still comes back, higher numbers may not help either: keep the rows of the stems as candidates and decide by ear.
4. **When a note seems long, suspect these before you change it:** a short note with an echo; a slow release; the same note played twice; a pitch that slides; two slightly detuned waves that get louder and softer in turns. A high, soft note that seems short just before a chord may be covered by the treble of that chord: measure its lowest pitch alone. Be careful when the new length would reach over the next note.
   - **Look for pitch bend on the track first.** Measured at a fixed pitch, the beginning of a slide looks like the end of the note. `note_ends.py` leaves such notes out (`slide away from their written pitch`). Give `--bend` when a full bend is not 12 semitones. A slide that only the original has is not noticed, nor is one in the last tenth of a second. Then the time at which the slide begins is wrong, not the length: move the pitch bend and leave the note. Find the beginning by laying a straight line of falling pitch over the sound, in stem and song, and use places where both agree within 10 ms.
5. Write each correction as one line into a file: track, bar, place, pitch, length, reason. Let a program apply it to the MIDI. **A line that fits no note is an error**, so that a wrong bar number does not stay hidden. Compare the result with the old MIDI (`same_midi.py`): only the lengths may differ. Write down too what you measured and left as it is, or it will be "corrected" the next day.
6. Where decay changes the perceived length, test the instrument's available decay control. Use a controller only when its assignment has been confirmed.
7. Samples can play to their end although the note is shorter, and one key can hold a long and a short stroke. When two decay times appear, split them.
8. **Afterwards let the user hear the feel of the rhythm with everything playing.** No number tells it. First the corrected places, then the whole song as often as [agreed](mix.md#how-much-does-it-change-the-song).
9. Put the length into the check list: `note_times.py` as `must`, `note_ends.py` as `hint`. If slides prevent measurement, record the gap and check the note endings separately. Follow the [coverage rules](export.md#write-a-check-list).

   ```text
   must bass-length: note_times.py ../stem-a.wav@0.05 ../parts/bass.wav --midi ../song.mid --track bass --bpm 120
   hint chord-length: note_ends.py ../song.mid ../parts/chord.wav --track chord --bpm 120 --original ../stem-a.wav@0.05 pad,lead --original ../stem-b.wav@0.05 pad,lead
   ```

## Keep the settings of an accepted sound

A knob that is turned later changes the project and not the setting that you saved. The next time the setting is loaded, the accepted sound is gone. This skill has no script that reads or writes settings.

1. **Save.** When a sound has passed, [save the setting](daw.md#save-a-setting) of the instrument under a new name. Do the same for each effect that belongs to the sound. Do not write over the old one. Then save the project.
2. **Correct.** When a knob is turned after that and the new sound passes, save the setting once more under another name, and write into the notes which name is the accepted one. If you write values down, read them from the open window at the end, not from notes made on the way.
3. **Compare.** The window may not tell whether the knobs still are those of the setting. To see it, bounce the part as the project plays it, load the setting (see that it really loads, item 4), bounce again, and compare the two:

   ```bash
   python3 scripts/same_as_trial.py accepted.wav loaded.wav --midi song.mid --track bass --bpm 120
   ```

   On 1, the sound that the user accepted counts, whichever of the two it is.
4. **Load.** See in the window that the knobs moved. A DAW can take a setting that is selected already for loaded and do nothing. Then load another one first, and the wanted one after it.

## Rebuild a trial with a synth

Read this when a sound that you calculated has passed and a synth is to play it.

A simple model of the wave, filter and decay can help narrow the search when the controls are understood. If the model does not predict what you hear, use direct comparisons. Stop optional trials at the agreed limit.

1. Bounce three or four settings and fit the model to what you measure.
2. Search with the model for the setting closest to the trial.
3. Bounce and measure that one.
4. Compare how the level of each band moves during the first 0.1 s, not only the average.
5. When a band is missing, do not force the filter: put an [equalizer](daw.md#add-an-effect) behind it.
6. When two tracks contribute to one sound, check their sum. The gain depends on how the waveforms combine.
7. Check the individual part with `same_as_trial.py` and the whole with `band_levels.py` where applicable. Repeat the onset check. These comparisons cannot by themselves establish that the same tone was preserved. Let the user [compare before and after](../SKILL.md#the-request-and-the-answer) before an accepted sound is replaced.

## Choose another instrument

In [stage 4](../SKILL.md#stages-of-a-song), choose among the sounds that come with the DAW. Others are tried in stage 5, for the parts that [the user decided on](../SKILL.md#decide-on-stage-5).

**Start from the accepted sound and change one part at a time.** When you are told to change everything, change one part first, let the user hear it with the whole song, and agree on how to go on. A sound chosen by similar averages can pass every check and still fit badly: space, echo and width that were built around the old sound are gone.

There are two ways to get closer: the first belongs to stage 4, the second to stage 5. When the first is enough, say whether you tried the second.

1. Add the reverb, echo and width of the original to the present sound.
2. Compare other instruments only for [selected parts](../SKILL.md#decide-on-stage-5). Offer candidates that fit the requested improvement, availability and terms. Agree on the scope and respect an explicit request to try all permitted choices. Explain exclusions before proceeding.

An effect or a cymbal that grows and fades like the original can wait. Ask before you leave it for good.

1. [List what is there](start.md#available-tools). Measure one part before you load many instruments: recordings of a real instrument are not always closer than a synth. Recorded instruments can sound later than the note. Find the best shift and correct the second of bar 1 before you compare starts.
2. **Read the terms of use before a program plays an instrument.** They are on the page of the maker or in a PDF of the program (`pdftotext`). Look for four things:
   - may music made with it be published
   - is it limited to personal use
   - does it forbid taking out sound by automatic means
   - does it forbid use with AI
3. When automatic means are forbidden, do not play it from a program. When you cannot decide from the text, show the sentence to the user. **Never drop the instrument silently:** ask whether to try it by hand or to leave it out. Write what you found into the notes of the project. When a program may play it:
   - Some instruments are silent for many seconds after opening. Silence does not mean "unusable".
   - Play single notes first and find the range that sounds.
   - End the program without cleaning up (`_exit(0)`): some instruments crash while closing and bring up a window.
4. For chords, first test whether a candidate plays all notes of the chord. Settings that play one note at a time can look close.

   ```bash
   python3 scripts/whole_chords.py trial.wav@-32 --midi song.mid --track chord --bpm 120 --bars 17-20
   ```

   Give the part alone, and bars with the largest chord. A note that sounds in another octave counts as played. `cannot tell` counts notes covered by overtones. A long tail of the chord before can hide a missing note.
5. Use similarity to help select candidates within the agreed scope. Compare in wide bands, and do not let the lowest band decide for chords, because the bass leaks into the stem. Similarity knows nothing about space, echo and movement: never take the first of the list unheard.
6. **Test candidates that are sound files by calculation, before you put them into the DAW.** This suits single drum hits: sort them by similarity, place the best at the notes, and add all parts.
   - For bass sounds (below 100 Hz) measure over much more than one period. One period of 40 Hz takes 25 ms; with 10 ms pieces even the right sound seems wrong.
   - For hi-hats compare only above 1 kHz. Below that, other instruments leak in.
   - Look at the [first moment of the original](#compare-the-first-moment-of-a-drum) first and take candidates of the same kind.
   - In the song, measure [how long it stays](#does-a-drum-stay-too-long), its level (`hit_balance.py`), and its width hit by hit:

     ```bash
     python3 scripts/hit_width.py song.mid original-drums.wav@0.05 hat.wav --track hat --pitch 42 --with kick,snare --bpm 120
     ```

   - Read the terms again: do they allow loading the file into another sampler? If not, place the finished sound on an audio track and mute the old track.
7. Have the user compare the current and proposed sounds inside the backing at matched levels in the same passages. Ask whether the change improves the intended result. Check every affected section and dependent sound, such as an echo, before adopting a change. If there is no improvement, keep the accepted version ([listening comparison](../SKILL.md#prepare-a-listening-comparison)).
8. **When it is unclear whether a part belongs to "all", ask once before you begin**, with your suggestion. Unclear are sounds that are not in the finished work (guide, click), parts that passed and have no reason to change, and recordings.
9. **Keep the old track.** Copy the notes to a new track and mute the old one. Make [one copy of the project](daw.md#save-and-go-back) first. **To put everything back, use that copy** instead of switching every mute back one by one: close the project, set it aside under another name, put the copy in its place, open it, and compare the settings. When the DAW offers an auto-saved version, take your own save. [Copy tracks](daw.md#copy-a-track) one at a time, and count them afterwards.
10. Then measure as in the next section, a guide also with [Sound of a guide](#choose-the-sound-of-a-guide).

## Measure a new sound first

**Before you touch a fader, measure whether the new sound plays the notes as the old one did.** A bass two octaves too low, or one that is gone after half a second, does not show in a table of bands.

1. Reuse the verified [solo render](../SKILL.md#turn-one-track-into-sound) for this revision and range, or capture it once if missing.
2. Compare it with the old sound, or with the stem if there is none. Many parts fit into one run. Not for drums.

   ```bash
   python3 scripts/new_sound.py song.mid bass=old/bass.wav,new/bass.wav chord=old/chord.wav,new/chord.wav --bpm 120
   ```

   | Word | Meaning | Value to change ([how](#change-a-patch-only-where-needed)) |
   |---|---|---|
   | `octave` | sounds in another octave than written, which is common for patches | the pitch in semitones; the number is printed |
   | `held` | a long note dies early, even if it is only one | the level that a held note falls to (sustain), if needed the same for the envelope of the filter |
   | `soft` | weak notes are too loud or too soft; some patches ignore velocity | how much the velocity moves the level |
   | `slide` | the range of a slide differs, or the sound is gone before it slides | the range of the pitch bend, up and down; the sustain as above |

3. Compare how it grows and fades, always for effects and cymbals. Works for drums too.

   ```bash
   python3 scripts/sound_shape.py fx-rise=old/fx-rise.wav,new/fx-rise.wav crash=old/crash.wav,new/crash.wav --bpm 120
   ```

   It names bars in which the two are more than 10 dB apart for 0.4 s or longer. Listen to those with the whole song. Space and echo more than 30 dB below the sound are not noticed.
4. Use `note_levels.py` to compare repeats against the original dynamics. For unintended variation, test a fixed start phase on a copy only if the instrument supports it. Check width and mono level for cancellation.
5. Group independent corrections for the same revision. Reuse matching solo, sum and full-mix renders across checks. Repeat only affected measurements, keeping tests that isolate causes separate. Then check [bands, fader and width](mix.md).

**A bass with too little at the bottom may play in the wrong octave.** Look at `octave` before you choose another patch. When the patch sounds an octave lower than written, the written pitch is only an overtone, and the lowest notes lose their base. After the pitch is moved, the base is there.

Other checks can point here: rows of `missing always` exactly 12 or 24 semitones from the written notes mean another octave.

Loading a patch can change more than the instrument. Look at the channel for a send and a pan that you did not set, and take out what is not wanted.

## Compare the first moment of a drum

Before you choose a drum sound, and when drums sound rough, sharp or loose, **compare the shape of the first moment before length and level.** When that differs, it stays another sound however well the rest fits. A snare, for example, can begin as one tone that falls within 0.03 s with noise on top. Noise alone does not replace it.

1. **Lay all hits of the same drum on top of each other by their waves, and take the mean.** Take them from the song before the split, where no other drum plays. Shift each hit by up to 2 ms to where it fits the mean of the others best. For drums that play the same wave every time, other instruments cancel out after a hundred hits or so. This repository has no script for it.
   - It works when, in the band of the drum, the mean keeps the level of the single hits. When it falls as much as the mean of places without the drum, the drum changes with every hit, and this way is not usable.
   - Bass and chords that always come together with the drum stay in. Do not look there.
   - **The result is sound of the original: only for measuring, and deleted afterwards.**
2. Compare this mean with one hit of yours for the first 0.03 s.

   ```bash
   python3 scripts/attack_shape.py original-hit.wav@0.03 my-snare.wav
   ```

   - `@` is the second at which the sound begins in the file. Your hit is a sample, or the mean of your own part made in the same way.
   - `--low 1500` for hi-hats leaves out bass and chords that stayed. `--low 40` for kicks; a low pitch needs time to be measured, so 2 (`not judged`) can come back.
   - At 14 moments the script names the strongest pitch and says whether it is one tone or noise. When more than a third differ, 1 comes back.
   - 0 means "the same kind", not "alike". Two noises always give 0: look at the numbers below and at `hit_decay.py`. Claps and dull noises can give 1 by mistake.
   - `almost silent until`: your file begins with silence. Add it to `@`.
   - End and width are printed as numbers and not judged.

   **For a requested diagnosis, report before correcting.** Combine the [tail](#does-a-drum-stay-too-long), attack and item 6 in the same report. Identify any unresolved cause.
3. Search your own sounds for the same recording, at several pitches. The likeness of the waves is far higher for the same recording than for others. Compare more than 0.02 s: shorter pieces look alike by chance. Smooth low kicks always look alike, so this does not decide for them. Read the terms before you use what you found.
4. If there is none, calculate a sound from the measured numbers. Use the numbers only, never sound of the original.
   - For random noise, compare trials until the attack, tone and tail meet the agreed criteria in context or further changes stop helping. Report remaining differences.
   - Measure the tail only where the next hit is far away.
5. Measure strength and small hits ([Drums](drums.md), item 9).
6. **Measure the treble of other parts that play at the same moment.** It is heard as part of the drum. Compare hits with and without such a part.
7. Put the new sound into the song and measure the [tail](#does-a-drum-stay-too-long), `hit_balance.py`, `hit_width.py`, and the original in it. The same recording and calculated sounds can give `FOUND` without holding the original ([how to find out](export.md#what-goes-into-the-list)). A comparison on this computer may still use it: say so when you hand over.
8. Before listening, reuse the independent check of the attack, in-song level and measuring method for this version and question. For missing evidence, changed results or unresolved causes, verify those points by a second method. Inspect individual hits too.

## Does a drum stay too long?

**0 does not mean "alike".** The first moment is not looked at here: [compare it first](#compare-the-first-moment-of-a-drum).

One number for the likeness of two hits hides a tail that is too long. Measure after every change of a drum sound, before the user listens. The files are those of [`hit_balance.py`](mix.md#strength-of-one-drum-hit).

```bash
python3 scripts/hit_decay.py no-voice.wav@0.05 mix.wav --part snare.wav@-16=-1.5 --midi song.mid --track snare --bpm 120 --bars 9-40
```

- Give files made from the original [the same `@` seconds as `song.wav`](mix.md#make-the-original-without-its-voice). Your own export needs a negative value if it begins after bar 1, and no `@` if it begins at bar 1. A wrong value gives a similar table and no error: run `check_export.py` with the same value first.
- Bar 1 has to be right within 1 ms. Measure it for the original with `find_bar1.py`. For your own export, calculate it from the bar where the export begins.
- `--louder` takes what the mix was made softer on purpose.
- Where your song has a spoken voice, give the original with the voice: the separation takes the speech out with the singing.
- When a track holds two sounds, such as an open and a closed hi-hat, measure them one by one with `--pitch`.

The table holds five times after the hit and bands of a third of an octave. `start` is the difference in the first 0.02 s; the later times are compared with it. Set the fader with `hit_balance.py` first, and do not decide from a few bars. 1 comes back when, after 0.02 s, two neighbouring bands are 5 dB or more above `start` on average, or one band is 8 dB or more above it. The 5 dB lie between the measured values of two snares of one song, and the 8 dB were chosen without a sound that anybody heard: neither is the point where an ear begins to notice. Numbers in brackets do not count: another part is louder there, or it is too soft to hear.

Read these by eye, because 0 does not cover them:

- negative numbers: it stops too early
- `note, too loud from the start`: another level of the band from the beginning on. An EQ or another sound, not the length
- `note, right in the hit, too loud just after it`: the decay is too slow. Shorten it, do not lower it with an EQ
- `note, too weak in the hit, too loud just after it`: it begins late or grows slowly. Compare the first moment
- below 99 Hz: nothing is said about the first 0.02 s. The same number at all times means too loud, a growing one too long
- `N of 81 numbers … could be counted`: with a small N, or `nothing could be counted at`, 0 means "unknown"
- anything later than 0.2 s is not measured

1. **Measure two places or more: a long section, and one with few other sounds.** The last line names bars with few other notes. Where other sounds overlap, a long tail hides. **When one place gives 1, do not pass it until you know why.**
2. **To isolate a part, remove it from a copy of `mix.wav` and remeasure.** Keep `--part` fixed. Two parts can add up. Use the change in the measured value for diagnosis even on exit 1. On exit 2 resolve the gap before comparing.
3. For a requested measurement, independently verify the suspected cause including the attack. Reuse a matching independent result or check the unresolved points by another method. **Report once before correcting** and separate observations from suspected causes.
4. Shorten the sound in that band. When the band is also `too loud from the start`, lower it with an EQ first. A fader would lower the hit too. When the instrument has no knob for it, take another sound, or change the level of each band over time: measure one hit of the original in time and pitch, and cut or raise yours to that table, using only the numbers. Widen the sound before you do this, take the table where no other hit follows soon, set a limit for raising, and measure everything again.

## Choose the sound of a guide

**Do not change a guide that has passed when the backing changes.** This section is for the first guide, and for a guide that somebody calls hard to hear, distorted or rough.

Check whether the starting sound is clear enough. If it sounds rough, check for clipping along the signal path as well as strong overtones.

A guide is there to learn pitch and length from. A sound that is good in the backing can be a bad guide: wide and wavering sounds change level or pitch from note to note.

1. Choose plain sounds, such as a flute or a single wave. When two guides are hard to tell apart, give them different sounds.
2. Bounce each candidate and measure it, first with `new_sound.py`, then:

   ```bash
   python3 scripts/guide_sound.py song.mid guide=try/flute.wav guide=try/square.wav --bpm 120
   ```

   `*` marks a number over the limit.

   | Word | Meaning | Correct |
   |---|---|---|
   | `keys` | high and low notes differ in level | switch off what changes level or brightness with the pitch |
   | `same` | the same note has different levels | let every wave start at the same point (start phase) |
   | `start` | begins too late to hear where a sound starts | shorten the attack, also the one for strong notes when the instrument has two |
   | `long` | long notes get softer | raise the sustain; also stop a filter that closes |
   | `dips` | the low part of long notes comes and goes | set detuned voices and moving pitch to 0 |
   | `pitch` | all notes a little high or low | the fine pitch by the same number of cents in the other direction |
   | `slide` | the pitch slides at the start | switch off what moves filter or pitch at the start, and the glide between notes |
   | `wide` | gets weaker when left and right are added, as on a phone | switch off what plays different waves left and right |
   | `again` | how deep the gap between two equal notes is; no limit | shorten the end if it is shallower than before |

3. Set the level over the original without the voice. The script prints by how much to **move** the fader so that the guide stands out as much as the old one did.

   ```bash
   python3 scripts/guide_sound.py song.mid guide=old/guide.wav,new/guide.wav=-4 --bpm 120 --over no-voice.wav@0.05
   ```

   - **Old guide, new guide and song must have gone through the same faders.** `=` takes the dB that a file still lacks: a bounced track that does not hold the level of the output lacks it (`=-4` when the output stands at −4 dB). If you forget it, no error appears.
   - Equal averages are not enough. A sound with few overtones disappears in the song. More overtones (a drive or distortion inside the synth) make the needed level more even.
   - When `now` is far above `before` under `over the song`, one pitch sticks out and the others disappear. Make the sound brighter instead of louder.
4. Bounce again and repeat step 3: the number should be near 0. After an export with the backing, compare the exported files too; then no `=` is needed.
5. Let the user hear it ([Guides](../SKILL.md#guides)).

When the backing alone changes, check whether the same guide remains easy to hear. Compare it over both backings before adjusting its level. Preserve the approved tone.

```bash
python3 scripts/guide_sound.py song.mid guide=guide.wav,guide.wav --bpm 120 --over old-backing.wav,new-backing.wav
```

### Level of the harmony guide

**Can the intended singer follow their line?** For separate practice guides, start the harmony near the melody's level. For guides heard together, check each assignment in context. Record an intentional balance for this use. Skip this comparison when there is no harmony guide.

1. Settle the pan first. A sound moved to one side is softer at the same fader.
2. Bounce harmony and melody and compare. Both sounds have to [hold fader and pan](../SKILL.md#turn-one-track-into-sound); the script cannot see that they do not. Do not compare the numbers of the faders. The first name is the harmony; any number of melodies can follow.

   ```bash
   python3 scripts/harmony_level.py song.mid HARMONY=trial/harmony.wav MELODY=trial/melody.wav --bpm 120
   ```

3. The script reports the median difference on simultaneous notes. The default `--limit` is 2 dB. A single difference over 6 dB can also trigger a finding. Check audibility before moving a fader and measure again after a change. Where the guides never overlap, compare them by listening instead.

## Change a patch only where needed

Take a patch that came with the DAW, change only the values that do not fit, and save the result as a setting of your own.

1. Select the track, load the patch, [open the window of its instrument](daw.md#change-an-instrument) and change the value. One value at a time, so that you know what helped.
2. Save it under a new name ([how](#keep-the-settings-of-an-accepted-sound)) and put the change into the name (`my-bass-up24`).
3. When a higher sustain does not lengthen the sound, the filter closes first: raise the sustain of the envelope of the filter too.
4. Bounce and [measure](#measure-a-new-sound-first) before you use it.
5. When you cannot find the value in the window, that is no reason to drop the sound: ask the user.

## Short sounds in a sampler

A sampler plays single hits by MIDI notes. Drums that came into the project as audio as long as the song can be replaced like this: each hit can then be moved and changed, and the project gets smaller. Keep the accepted audio as FLAC to compare with. How the DAW does it is in [Play short sounds from keys](daw.md#play-short-sounds-from-keys).

1. See that the sound may be used in a sampler ([instruments](#choose-another-instrument), items 2 and 6).
2. Make an instrument: one sound per key, played to its end whatever the length of the note. Do not move the sounds afterwards.
   - **Take the notes from the list with which the accepted audio was placed** (time, key, strength), not from the first MIDI of the song. Give the same list to `--midi` below.
3. **Save a changed instrument under a new name.** The DAW may remember what it loaded, and the old contents can come back. Whether the new version plays is measured in item 5.
4. Make an empty track for the notes, without effects, for example as a [copy](daw.md#copy-a-track) of a sampler track without its notes, and [put the notes in](daw.md#put-notes-or-sound-in).
5. **Bounce each track and compare every hit with the accepted audio.** Give the accepted one first. Begin with the part that has the widest range of strength.

   ```bash
   python3 scripts/same_hits.py parts/hat.flac trial/hat-2.wav --midi song.mid --track hat --bpm 120
   ```

   | Result | Look at |
   |---|---|
   | the same dB off at every strength | the fader, or the level of the short sound. If it fitted before: item 8 |
   | soft hits too loud | item 6 |
   | `ends too soon` | the setting that stops the sound with the note |
   | `another sound`, `no such sound` | key number and sound, place of the notes, the second behind `@` |
   | `dB on the left above 2 kHz` and the like | one of two sounds that play together differs or is silent |
   | `one file has 44100 samples a second` (exit 2) | export with the same rate |

   Do not pick single hits: strong ones can all fit while soft ones are several dB off.
6. Compare the instrument's response at several input strengths with the intended dynamics. If the response differs, test a reversible adjustment using the [instrument controls](daw.md#play-short-sounds-from-keys) available. Preserve intentional accents.
7. When every part gives 0, mute the old audio track and save. Ask before you delete the audio and [remove it from the project](daw.md#remove-unused-sound). The tracks of the old sound are another matter: they stay. After renaming tracks, correct scripts that look for names.
8. **Check the level before listening and each export.** Verify the current routing, instrument and volume state. Reuse a matching measurement only while that state and the input remain verified.
   - Compare the same hits at the same signal point with the accepted sound. If a difference exceeds the repeat variation of the approved material, check all affected strengths with item 5.
   - Separate a constant offset from a change in dynamics. Trace input messages, automation, instrument settings, routing and gain. An unchanged fader alone cannot identify the cause.
   - Preserve deliberate changes. Restore only a verified prior value after confirming the cause and affected channels. If either is unclear, send no volume change. Recheck the affected audio and neighboring channels after a correction.
