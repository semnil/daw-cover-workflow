---
name: daw-cover-workflow
description: >-
  Recreate a backing track and guide melody using generic DAW operations. Check the DAW-specific guide for tested steps.
  Use the included scripts to check local audio and MIDI files for missing or extra notes, pitch errors, gaps in separated stems,
  clashes with the key and leaks from the original recording. Measure level, stereo width, tone and note length. Check the final files.
  Use before: splitting a song into stems, turning audio into MIDI, transcribing melody, drums, chords, bass, guitar or effects by ear,
  making or changing a sound, setting level and pan, changing the key, a listening comparison, operating or changing a DAW,
  exporting, handing files over, clearing work files. Triggers: cover song, backing track, guide melody, stem, audio to MIDI, missing note,
  wrong pitch, dissonant, too loud, sounds different, too long, clipping, transpose, template, next step.
  Read it even if nobody says "skill". Not for: lyrics, videos, cleaning a recorded voice, legal research.
---

# Rebuild a reference song in a DAW

The user listens and decides. You prepare, measure and operate. The user may know nothing about music, so do not wait until they notice a missing check or an easier way: offer it first. Explain a music term in a few words when you use it for the first time.

The order of steps, the limits and the defaults in this skill can all be changed by the user. When the user's words and a step disagree, follow the user, and correct the notes of the project. Do not widen what the user said: a remark about the level is not a rule about note length.

Background on terms, sound design, mixing and listening is in the [documents of this repository](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md). "Not verified" marks steps not tested on screen for this project.

**The pages name what the DAW has to do, not where it is in the menus.** Every such name is explained in [What the DAW has to do](references/daw.md). Before the first step, find the [skill for the user's DAW](references/daw.md#skills-for-single-daws).

1. Form its name from `daw-cover-workflow-for-` and the DAW name in lower case with hyphens. Match the whole name in the available skills. For a listing like `plugin:skill`, which an installed plugin has, compare the part after the colon and check that the plugin has the same name. Use the full listed name to load it.
2. Read the matching skill once per DAW and look up each operation there. Use each skill's own listed folder for its references and scripts. If you started in the other skill, continue there without loading this one again.
3. If there is no match, [fill in the list](references/daw.md) from the manual of the DAW.

As a whole, the steps were tried in one DAW only. For another, its skill says what was tried there. Everything else is not verified.

## What the project has to provide

This skill holds no value of any song. Before the first step, look for these in the notes of the user's project. Write down what is missing as soon as it is measured or answered. Never take a value from an example here.

| What | Where it is used |
|---|---|
| Name and place of the original recording, of the original without the voice, and of every stem, each with the second at which bar 1 begins | almost every script (`file@BAR1`, `--bar1`) |
| Tempo, metre, key, and whether one of them changes inside the song | all scripts, clashes |
| List of the sections with their first and last bar, and the groups of bars that repeat | `--repeat`, `--bars`, listening places |
| Who sings which line, the names of the guide tracks, who sings the harmony | guides |
| Rule for counting the sounds of the lyrics, and the number per line (numbers only) | [melody](references/melody.md#compare-with-the-number-of-sounds-in-the-lyrics) |
| Names of the tracks in the DAW and in the MIDI file | all scripts |
| The DAW, its version and the language of its screen; audio input and output device | [the DAW](references/daw.md), [screen](references/screen.md) |
| For a DAW without a skill of its own: where each operation is, and what it does with fader, pan and output | [the DAW](references/daw.md) |
| The display on which the user wants the windows, and whether small windows may stay elsewhere | [screen](references/screen.md) |
| Software and sounds that the user owns and allows, with the terms of use that were read | [sound](references/tone.md#choose-another-instrument) |
| What may be left out, what is different on purpose, and every answer of the user with its reason | the check list, the next song |
| The check list, with the reasons for accepted differences | [export](references/export.md) |
| Level of the output bus, version number of the files, what was handed to whom | [finish](references/finish.md) |
| Where backups go | clearing work files |

## Fixed points

- **The sound of the original recording never gets into the finished work.** Sound separated from it is the same thing, and so is one drum hit cut out of it and played by a sampler. For measuring and comparing it may be used on this computer.
- Do not send the original, or anything separated from it, to an outside service. Before you use a new separation function, make sure that it works on this computer only.
- Do not write the lyrics into notes, files or commands. Keep only counts and single words.
- Stay close to the original. A new arrangement, a translation or other words can need the permission of the authors.
- Keep every part except the drums as MIDI notes, so that the key can still be changed.
- Before you publish, find out who manages the rights of the composition where the user lives. That is outside this skill.

## Stages of a song

Look here when a song begins and when a stage ends. How far the song is belongs in the notes of the project.

| No. | Stage | It ends when | Ask the user | Go back when |
|---|---|---|---|---|
| 1 | Find out who manages the rights | the manager is known for every author | whether to go on | an arrangement, translation or new lyrics are wanted |
| 2 | Tempo and sections | the original and the metronome stay together to the end, and the sections are listed with bar numbers | to listen to the [section borders](references/start.md#tempo-and-sections) and to a trial of a few bars | notes drift later in the song: measure the tempo again |
| 3 | Guide melody | it fits the original, and every difference between notes and sounds of the lyrics is explained line by line | who sings what; whether it passes; after that, who sings, who plays and which key, as far as it is still open | a line cannot be explained |
| 4 | Drums, bass, chords and effects with the sounds that come with the DAW, matched to the original in rhythm, melody, note length, left and right, and space | the song works without the original, and the user hears the whole backing and either says that a voice may be recorded over it or names parts to improve | after each part, whether it passes; which sounds may be left out; at the end, [whether to do stage 5](#decide-on-stage-5) and whether to [tidy the project](references/daw.md#tidy-the-project) | a check after an export finds missing or extra sounds |
| 5 | Only when the user decided on it: compare the parts that the user named with another instrument, or with another way to make the sound | only better sounds were taken over, and the user hears the whole backing and says that a voice may be recorded over it | whether the new sound is better than the present one; after how many parts to hear the whole song; at the end, whether to [tidy the project](references/daw.md#tidy-the-project) | a new sound is not better than the old one: put the old one back |
| 6 | Package for the singer | everything to hand over is there | whether to ask the singer now | a [new version](references/finish.md#when-there-is-a-new-version-after-the-handover) is made |
| 7 | Singer, conditions, key | the singer agrees, and key and harmony are settled | who asks the singer | the key changes: follow [the key](references/key.md), then export again. Parts waited for the key: do stage 5 for them in that key, before stage 8 |
| 8 | Record, clean, tune the voice | not verified | not verified | not verified |
| 9 | Mix, then master | not verified | not verified | not verified |
| 10 | Publish | not verified | whether it may be published | not verified |

- Before you do a whole song, take eight bars in which everything plays through stages 2 to 4. Trouble shows up while it is still cheap to correct.
- **Stage 4 uses only the sounds that come with the DAW, and finishes everything that needs no other instrument:** rhythm, melody, [note length](references/tone.md#match-the-length), stereo width ([chords](references/chords.md)), and the reverb and echo that a part has in the original. Whatever is left for stage 5 stays undone in a song that skips it. Sounds that the maker of the DAW offers free of charge count as part of the DAW. When nothing in it suits a part, use the nearest sound and name the part at the end. [Voices that are not sung](references/voice.md) are outside this rule.
- **Before the first step of a new song, ask three things at once: who sings, who plays an instrument, and which key.** Offer with each of them "I do not know yet; decide when the guide melody is finished". A key that changes later means exporting the whole backing again. When the guide has passed, ask again what stayed open, and show the lowest note, the highest note and the notes that are held long for each singer. If the key is still open, go on in the key of the original. Do not ask about metre and tempo: measure them.
- A [template](references/daw.md#make-a-template) that holds only the frame of tracks saves the setup of the next song.

### Decide on stage 5

Ask once, at the end of stage 4. The user decides. Ask again only when the voice is in and a part does not fit.

1. Let the user hear the whole backing and name the parts to improve. Add the parts that still measure differently, and say what differs.
2. List what could be tried for each of them:
   - instruments that the user owns ([how to list them](references/voice.md#before-you-suggest-tools-look-at-what-is-there)), with their [terms of use](references/tone.md#choose-another-instrument)
   - for short sounds such as a single drum hit, a calculated sound ([compare it](references/tone.md#compare-the-first-moment-of-a-drum), [play it from notes](references/tone.md#short-sounds-in-a-sampler))
3. Suggest what the table says, with the reason. Say that stage 4 used only the sounds of the DAW, and name the instruments that were not tried.

| Situation | Suggest |
|---|---|
| No part to improve | skip stage 5 |
| A part to improve, and an instrument that may be used for it | do it for that part only |
| No other instrument, but the part is a short sound | try a calculated sound only |
| No other instrument and no other way | skip it, and keep the difference in the notes of the project |
| Worth doing, but the key is still open | wait for the key: a sound can stop fitting in another key. Write down the parts that wait, and do stage 5 for them when the key is settled, before the voice is recorded. Go on at once if the user prefers it, and with drums, which [do not move with the key](references/key.md) |

Without stage 5, go on with the sounds of stage 4. When the voice is in, a part does not fit, and the user decides on it, do stage 5 for that part. If a sound changes after the handover, make a [new version](references/finish.md#when-there-is-a-new-version-after-the-handover).

## Find what to read

Find the row, then read the linked section before you act. The steps of each part are in `references/`.

| What comes next | Read first |
|---|---|
| Any operation of the DAW | [What the DAW has to do](references/daw.md), then the same name in the [skill of the DAW](references/daw.md#skills-for-single-daws) |
| Begin a song | [Set up](references/start.md#set-up) |
| Tempo, bar 1, sections | [Tempo and sections](references/start.md#tempo-and-sections) |
| Split the original | [Split a song](references/start.md#split-a-song), then [measure gaps](references/melody.md#measure-gaps-in-the-separated-voice) |
| Turn sound into notes | [Start with the converter of the DAW](#start-with-the-converter-of-the-daw) |
| Call the melody finished | [Compare with the lyrics](references/melody.md#compare-with-the-number-of-sounds-in-the-lyrics), [quiet places](references/melody.md#decide-quiet-places-by-chord-and-repeat) |
| Notes were made or corrected; something sounds dissonant | [Look for clashes before anybody listens](#look-for-clashes-before-anybody-listens) |
| Drums, chords, bass | [Drums](references/drums.md), [chords](references/chords.md), [bass](references/bass.md) |
| Effects, short beeps, guitar, echoes | [Effects and guitar](references/effects.md) |
| A voice that is not in the lyrics; an idea to buy software or samples | [Voices that are not sung](references/voice.md) |
| Make or correct a sound | [Match the sound](references/tone.md) |
| A note is too long, too short, cut off, or stays | [Match the length](references/tone.md#match-the-length) |
| Choose or change an instrument | [Choose another instrument](references/tone.md#choose-another-instrument), then [measure the new sound first](references/tone.md#measure-a-new-sound-first) |
| Drums sound rough, sharp or loose | [First moment of a hit](references/tone.md#compare-the-first-moment-of-a-drum), then [how long it stays](references/tone.md#does-a-drum-stay-too-long) |
| Sound and level of a guide | [Sound of a guide](references/tone.md#choose-the-sound-of-a-guide), [level of the harmony guide](references/tone.md#level-of-the-harmony-guide) |
| Which part to correct first; whether to add an echo or reverb | [How much does it change the song?](references/mix.md#how-much-does-it-change-the-song) |
| Level, pan and width | [Level and width](references/mix.md) |
| Change the key | [Change the key](references/key.md) |
| Let the user listen | [Prepare a listening comparison](#prepare-a-listening-comparison) |
| Start another DAW | [Change the DAW](#change-the-daw) |
| Operate the screen, or ask the user to | [Screen](references/screen.md) in full, then what the [skill of the DAW](references/daw.md#skills-for-single-daws) says about its screen |
| Remove unused sound or old tracks; tidy the project | [Remove unused sound](references/daw.md#remove-unused-sound), [tidy the project](references/daw.md#tidy-the-project) |
| Fade at the end of the song | [Fade the whole song](references/daw.md#fade-the-whole-song) |
| Export, or end a step | [Before and after an export](#before-and-after-an-export) |
| Backing, guides, stems and MIDI to hand over; one more part later | [Finished files](references/finish.md) |
| The backing passed: what is left to do | [Steps up to publishing](references/finish.md#show-the-steps-up-to-publishing) |
| Keep or clear work files | [Keep the work folder small](#keep-the-work-folder-small) |

## Use the scripts

All commands start in the folder of this skill. The scripts need Python 3 and FFmpeg, and send nothing anywhere. `--help` prints the usage. Exceptions: `heard_words.py` needs `whisper-cli`; `check_original.py`, `rebuild_blind.py` and `check_space.py` need macOS; `run_checks.py` cannot run on Windows. The scripts were run on macOS only. Scripts that use beats are for 4/4 with a constant tempo.

**Where something is decided by measuring, use the script.** Do not write a new program on the spot, and do not judge a table by eye. The limits and the measured lengths are fixed inside, so the same file gives the same answer.

- **Exit code:** 0 passed, 1 something looks wrong, 2 could not be measured. Never count 2 as passed. Read it with `echo $?` directly after the command: behind `| head` or `| tail` you get the 0 of that program. To shorten the output, write it to a file.
- **On your own export,** 1 means: correct it before you go on. Three exceptions. Rows of `note_ends.py` and `hit_decay.py` are candidates: find the cause first. Differences of level follow [how far to go](references/mix.md#how-far-to-go). Synths change their width by 3 to 6 dB from one export to the next: when a value is only just over the limit, export again and see whether the same place comes up.
- **On stems of the original,** every row is a candidate. Other instruments leak into a stem and quiet sounds get lost. Measure the same place in the stem of another app and in the song before the split.
- **BAR1:** a file does not always begin at bar 1. Give the second with `--bar1` or `file@seconds`. Measure it, do not remember it. A wrong value gives no error, only slightly wrong numbers.

  ```bash
  python3 scripts/find_bar1.py original.wav@0.05 stem.wav no-voice.wav
  ```

- An export that begins later gets a negative value (from bar 9 at 120 BPM: `@-16`). `check_notes.py` does not notice when the value is wrong by one repeat, so run `check_export.py` first with the same value.
- `cannot tell` marks what sound alone cannot decide. `--all` prints the places. It is not a pass.
- `N of M notes checked`: when N is smaller, the rest was not measured. Bars that never repeat have to be checked by ear.
- Do not pass a whole part after measuring some of its tracks or bars.
- Two checks or more go into one [check list](references/export.md#write-a-check-list) and run side by side.
- **A file that is there already is not written over.** The script stops with 2. `mix_parts.py` and `two_pictures.py` do it when you add `--replace`: only for a file that you may lose, such as a sum that is made anew for every check.
- Most limits come from the accepted sound of one song; `--help` tells where one does not. On a new song, run a script on the first part that the user accepted, and see it pass, before you trust it.

When you have to write a measurement of your own:

- **Measure a sound of your own first, whose answer you know.** When the number does not fit, stop until you know why. The same holds when you corrected something and the number did not move. A second method has to work in another way than the first: two methods that both look at one fixed pitch both miss a note that slides.
- Join left and right with `one_channel` of `sound.py`, not with `aformat=channel_layouts=mono`: FFmpeg makes a WAV with decimal numbers 3 dB louder there than one with whole numbers. To make two channels from one, use `pan=stereo|c0=c0|c1=c0`; `-ac 2` and `aformat` lose 3 dB.
- Two `highpass` and two `lowpass` filters do not separate neighbouring bands well enough: a strong neighbour can hide 6 dB of difference. Cut out the time first, then calculate the pitch, as `hit_decay.py` does.
- Do not put a filter that needs the time after `amix`. With FFmpeg 9.1, sound after the end of a shorter input sometimes has no time stamp: a fade is then skipped, or the command never ends. Fade every input first and make all equally long with `apad=whole_dur=SECONDS`.

## Start with the converter of the DAW

Before you write a program that measures pitch or hits, try the converter that the DAW has. Look for one for each part, not only for the voice.

1. Find out whether this DAW turns sound into notes. What to look for is in [Turn sound into notes](references/daw.md#turn-sound-into-notes).
2. Convert one part, export it as MIDI, and compare the number of notes with the [sounds of the lyrics](references/melody.md#compare-with-the-number-of-sounds-in-the-lyrics).
3. When the numbers are close, use it as a draft and remove what is too much with [chord and repeat](references/melody.md#decide-quiet-places-by-chord-and-repeat). When they are far apart, measure other ways and compare.
4. Tell the user in numbers how far the converter came and how much is left to correct.

A converter for one note at a time (voice, bass) does not work for chords. A bad result in one DAW says nothing about another.

## Look for clashes before anybody listens

**After you made notes of any part, check that they fit the key of the song and what sounds at the same time.** Parts that were each measured correctly can still rub against each other, and nobody sees that in a single part. Do not correct a rubbing place at once. Look closely at the original there, and let the user compare. Songs that are dissonant on purpose are different.

1. Run the new notes together with the MIDI of the present backing. `--skip` takes what has no pitch and the old tracks that are not used, `--voices` the melodies that are sung together with the checked part. When the key changes, run once per key with `--bars`. When the key is unclear, run bass and chords against the 12 minor keys and take the one with the fewest `leave the key`; the major key with the same notes gives the same number.

   ```bash
   python3 scripts/clashes.py song.mid harmony.mid --check 'HARMONY*,GUIDE-A' --voices GUIDE-A --key Am --skip 'kick,snare,hat,perc*,fx-*' --all
   ```

2. Read the rows in this order. Places are `bar:sixteenth`.
   - `NOT in the key against …`: outside the key and rubbing. Examine every one, in every part.
   - `in the key against …`: two notes of the key that rub. Look at them for voice, harmony and lead. In the backing they appear wherever one chord is spread over several tracks.
   - `only leaves the key`: outside the key, but rubbing against nothing. Also appears where the chord changes for a moment.
3. Measure each place in the original in two ways, for a voice in two separations.
   - The original does not play that pitch: a mistake in the transcription. Use the pitch of the original.
   - The original plays it, and it is a `NOT in the key against` row, or you cannot tell: leave it and do step 4.
   - Other rows that agree with the original stay. Tell the user the bars and that the original has the same pitch. If the user hears them as dissonant, do step 4.
   - For parts the user has already approved, measure the overlap and report the notes and bars involved to the user before changing anything.
4. Give the user two rows in the DAW for the whole song: the pitch of the original, and the version with the pitch adjusted to reduce the clash. Nothing but the pitch may differ ([copy the track](references/daw.md#copy-a-track) without its notes and put the other pitches in). Bounce it and measure pitch and level before you hand over. Say which row is the original and which bars differ. **Do not hand over the corrected version alone.**
5. Write the chosen pitch into the MIDI file, keep the other row muted, and run step 1 again: only the places that were accepted may remain. Note them in the project and do not ask again.

This finds overlapping notes only. How much a clash stands out also depends on level and sound.

## Prepare a listening comparison

**Compare on tracks of the DAW.** Group the tracks, switch with solo, loop the place, then hand over. Nobody has to make a file, and everything the user hears is the real project. What a script adds later, such as a fade at the end, is put into the DAW before the user listens; that both have the same shape is yours to measure. Make sound files only for other people, or when the user wants a file.

For the whole song, the user plays the DAW from the beginning to the end. Before you hand over, see that no solo is left, loop and metronome are off, the original, the stems, the guides and unused tracks are muted, no part in use is muted, a sampler track still has [the level that passed](references/tone.md#short-sounds-in-a-sampler) (item 8), and a fade at the end is there if the song has one.

### Rows

How the DAW does it is in [Switch between rows](references/daw.md#switch-between-rows).

1. Take a screenshot of the present state and save: loop and its range, faders, solo, mute.
2. Three rows are the standard: `original`, `sound now`, `new sound`. Put them next to each other, and several tracks of one sound into a [folder](references/daw.md#group-tracks). Give the original a row of its own there, and leave its old row muted.
   - For a part alone, `original` is the stem. For a part inside the backing, it is the original without the voice. **Measure first whether the stem is good at that place:** compare stem with `sound now`, and original without voice with the whole backing, with `band_levels.py`. Where the whole agrees but the stem is far off, the separation is bad: take other bars, or compare inside the backing. When the stem holds other instruments too, put the same ones into both of your rows.
   - Name only the rows that you added. Exports and scripts find tracks by name. Tell the user "the row `bass` is the sound now".
3. Play the new sound with instruments and effects of the DAW if that is possible. Add audio only when it was made elsewhere, and only for the bars that are heard.
4. Make start and level equal. Bring bar 1 of the added original [to the bar line](references/daw.md#shift-the-start). Measure each row by bouncing it ([what a bounce holds](#turn-one-track-into-sound)), and move only the fader of the rows you added, for a folder the faders inside it by the same amount. **Do this before you set solo**, because undoing a bounce can change it. A sound turned to one side is softer at the same fader. For drums also compare [the single hits](references/mix.md#strength-of-one-drum-hit).
5. Measure whether the two sounds differ enough to be heard (`band_levels.py`, for drums `attack_shape.py`, for width `--side`). Candidates that are nearly the same become one. Candidates that differ in length, echo or reverb stay apart even when these numbers are small, because `band_levels.py` sees only averages.
6. [Loop](references/daw.md#loop-a-range) the place, [hide](references/daw.md#hide-rows) other rows, and make the waves visible. For several places, set the first and write down the bars of the others.
7. **Try it without sound:** mute the output, play, switch five times without a stop, stop, unmute. Take one screenshot and see that it shows which row plays. Then set solo on the first row only, and save.
8. Tell the user:
   - **What to press**, in the words of this DAW: how to start, which key or click changes to the other row in one step, how to stop.
   - **How to see it:** what on the screen shows the row that plays.
   - **What must not be pressed**, and whether hidden rows play when no solo is set. Hiding does not have to mean mute.
   - **What to listen for.** One thing only, with the words for the answer.
9. Do not touch the DAW until the answer is there. While you wait, prepare what is needed whatever the answer is and does not use the DAW: read terms of use, measure the original, list candidates, choose the values of a sound. No heavy calculation while the user listens.
10. **Then put everything back at once.** Without solo, old and new sound play together, and an original left in its row gets into the next export. Take off solo and loop, delete the row of the original that you added, and show the hidden rows.
    - Not chosen: delete the rows that you added and [their sound](references/daw.md#remove-unused-sound), and see that the present sound is not muted.
    - Chosen: unmute it, **mute the old track and keep it**: it is the way back. When the new sound covers only the bars that were heard, replace it by one for the whole song first. When the old folder also holds a part that did not change, mute only the replaced track in it, and delete the copy of the other part in the new folder, or it plays twice. Give the row a name that tells the part, and search scripts and check lists for the old name. Leave its fader as it was heard.

### Inside the backing

Good when the part is small in the whole. Set no solo: then everything that is not muted plays. Before you hand over, see that the original, the stems, the guides and unused tracks are muted and no used part is. Hand over with `new sound` and `original` muted. Write for the user:

- How to start the backing with `sound now`.
- To hear the new sound, mute `sound now` and unmute `new sound`; the other way round to go back.
- For the original, set solo on its row and take it off again. [Find out](references/daw.md#switch-between-rows) first what solo does to a muted row, and tell the user what happens to the mute. If the row stays silent, the user has to take off its mute too, and set it again afterwards.

Say beforehand that the difference is small, and offer "the same, or I cannot tell" as an answer.

### Guides

- Play the guide together with the original without the voice, never alone. When the DAW made a folder of stems, it serves as this: set solo on the folder, and mute the voice inside. Set solo on the guide too.
- Do not make song and guide equally loud. Leave the fader of the guide, and set the song to the level at which the guide was decided.
- Make it long enough that the guide of every singer appears.
- A part of the voice can have ended up in the stem "other" and is heard then. Tell the user at which times.
- See with the output muted that the meters of folder and guide move and that the row of the voice is still.
- **What to press is different here.** Tell the user to leave the solo of the folder on, and to switch only that of the guide, with the [click that leaves the other solos on](references/daw.md#switch-between-rows), to hear the song with and without it. If the muted guide stays silent with solo, take off its mute too.
- With a harmony, [look for clashes](#look-for-clashes-before-anybody-listens) first, make it [as loud as the melody guide](references/tone.md#level-of-the-harmony-guide), and write down both ways to listen: the harmony alone, and with the melody.
- Afterwards take off solo, restore the mute of the voice and the fader of the folder, and see that folder and guides are muted. Otherwise they get into the next export.

### When a sound file is wanted

1. Compare the level in bands, at every place that will be heard. A trial sounds too soft even at the same average, because its peaks are higher and its treble is weaker. `--louder` takes what was made softer on purpose.

   ```bash
   python3 scripts/band_levels.py original.wav trial.wav --seconds 8 --at 48,64,80
   ```

2. For one place without `--at` you also see `crest`, the distance from peak to average. When it is larger than in the original, lower the peaks with `alimiter`, then raise the whole. Do this in the listening file only, never in the project or in a finished file.
3. Put original and trial in turns of a few bars. Measure the joined file: silence and repeated segments are found.

   ```bash
   python3 scripts/check_joined.py check.wav --every 9 --length 8
   ```

4. When it is louder than the last one, tell the user to turn the volume down first.

### The request and the answer

Write what has to be heard to pass. For a new hearing of the whole song, list the sounds that changed and where they are heard. State differences that you know: what, why, and when they will be corrected. **Whether something may stay different is for the user to decide.**

Offer "the same, or I cannot tell" as an answer. Then keep corrections of missing notes and of length, leave the sound itself as it was, and do not ask to listen again. Also offer words, and accept a bar number alone:

| Word | Listen for |
|---|---|
| Level | too loud, too soft |
| Brightness | much treble, or dull |
| Start | sharp or soft |
| Length | cut early, or stays |
| Space | echo or reverb behind the sound |

When a part made in the DAW passes, bounce it once and [keep it as FLAC](#keep-the-work-folder-small). Do not export it again ([why](references/finish.md#use-the-accepted-sound-itself)).

When a trial made outside the DAW passes, keep that part alone, before it was mixed with anything. After you rebuilt it in the DAW, this tells note by note whether it is as loud as the trial, without another hearing. Bars that were changed on purpose later are left out with `--bars`; write the reason into the check list.

```bash
python3 scripts/same_as_trial.py trial.wav export.wav --midi song.mid --track echo-left,echo-right --bpm 120
```

When levels were accepted in a file, move them to the faders of the DAW at once: they exist only in the command that made the file. If the numbers are gone, calculate them. `against the first` is the level against the first part. If `left over` exceeds −10 dB, discard the displayed gain estimates. Check for missing or incorrect files, misaligned start times and processing applied to the mix.

```bash
python3 scripts/find_gains.py accepted.wav@-46 no-voice.wav GUIDE-A.wav GUIDE-B.wav
```

When you find something better after a part has passed, do not change it silently: compare before and after and ask. What the user has already told you to correct is corrected without asking again. Put a question that you announced before the next stage begins.

## Change the DAW

When an important step comes out badly, try the same step in another DAW that is installed before you go on correcting, and measure both. If it is better, offer to move the whole production, not only this step. Show the numbers, what can be moved as it is, and what has to be made again. The user decides.

1. [Save](references/daw.md#save-and-go-back), and quit the present DAW from its menu.
2. See that it has ended, on a Mac with `pgrep -lf "NAME.app/Contents/MacOS"`.
3. Read the [skill](references/daw.md#skills-for-single-daws) of the other one, or fill in [the list of operations](references/daw.md) for it. Start it, and [set](references/daw.md#set-up-a-project) the audio input and output that the project names.
4. Move its windows to the display that the user wants.

## Operate the screen

**Read [screen.md](references/screen.md) directly before the first click, key, drag or window:** [take over the screen](references/screen.md#take-over-the-screen), [before you type or press](references/screen.md#before-you-type-or-press). Then read what the [skill of the DAW](references/daw.md#skills-for-single-daws) says about its screen.

## Before and after an export

### Turn one track into sound

While you try sounds, [bounce one track](references/daw.md#bounce-one-track) at a time, and export nothing else. Look into the [skill of the DAW](references/daw.md#skills-for-single-daws) first: it can bring a script for this.

1. Save first. A muted track can give no sound: unmute it while you measure.
2. **Know what the sound already holds.** When it holds the fader of its track but not the level of the output, note the fader before you measure and add the result to it, and add the dB of the output before you compare it with a file from the whole project. If you forget it, no error appears. **When it lacks fader or pan,** add them with `mix_parts.py` before you compare; moving the fader would not change the number. For sound that you keep for the finished file, take the kind of [export](references/daw.md#export-the-parts) that holds them.
3. **Do not choose the file by its name alone.** When an older one is still there, the new one can get another name, and you measure the old sound again. Look at the time of the file.
4. When the sound took the place of the notes, copy it, then undo. Do not save before that. Then look at the knobs of the instrument, not only at the name of its setting, load the right [setting](references/tone.md#keep-the-settings-of-an-accepted-sound) again if needed, and save.
5. Delete what you have copied, every time.
6. For several tracks, do the first one step by step. Read which track it is before you confirm, and read the rows again after the undo. Then send the rest in one go.

### Before

1. Read the levels of sampler tracks [once more](references/tone.md#short-sounds-in-a-sampler) (item 8). Then [read solo and mute](references/screen.md#read-solo-and-mute-of-all-tracks) in a screenshot: no solo; original, stems and guides muted (except when you export guides); no used part muted; metronome off. Take all solo off first and read mute after that.
2. Read folder, file name and file type. After a restart the DAW can be back at its first values. An old version number overwrites a file.
3. Export only the parts that you corrected. **A part whose accepted sound is kept is not exported again.** Only while no part has passed yet, export all parts in one go at the end, so that no old version slips in.
4. Read how many tracks or regions are selected, and compare with the number of your parts.
5. Move the old files away. Start the script that waits before you press the button for the export.

   ```bash
   python3 scripts/wait_exports.py exports/parts bass chord kick snare
   ```

### Try a correction before you export

When only strength or level of notes changes, apply it to the exported file by calculation (`volume` of FFmpeg) and measure. Put it into the DAW when it fits. This does not work for changes of wave or filter.

### After

Write the checks into one list and run them side by side. Read [export.md](references/export.md) before you write the list, when parts are added, and when a row fails or cannot be measured.

```bash
python3 scripts/run_checks.py checks.txt
```

| No. | Question | Script |
|---|---|---|
| 1 | Is the original in it? | `check_original.py`; `rebuild_blind.py`, `same_sound.py` |
| 2 | Silent parts, extra sound, forgotten parts | `check_export.py` |
| 3 | Pitch and place of the notes | `check_notes.py`, for drums `check_hits.py` |
| 4 | Mistakes in the notes themselves | `only_one_sounds.py` |
| 5 | What the original plays and the notes do not have | `check_notes.py` with `--song` and `--mix` |
| 6 | Settings of instruments and effects | no script: [in their windows](references/tone.md#keep-the-settings-of-an-accepted-sound) |
| 7 | Same as the accepted trial | `same_as_trial.py`, `same_hits.py` |
| 8 | Level of the whole song in bands | `mix_parts.py`, then `band_levels.py` |
| 9 | Width | `band_levels.py --side --low`, `note_sides.py`, `hit_width.py` |
| 10 | Kick and snare: strength, first moment, decay | `hit_balance.py`, `attack_shape.py`, `hit_decay.py` |
| 11 | Length of the notes | `note_times.py`, `note_ends.py` |

Do not tell the user that the sound is good because no check failed. The checks count mistakes.

## Keep the work folder small

A folder for work grows by gigabytes when every export leaves copies. Nobody notices until the disk is full.

1. **Do not make more files.** No copies for measuring: the scripts read WAV and FLAC as they are. Export only the changed part, and delete the measured file in the same turn. No files for listening. One copy of the project before a large change. Before a small one the [earlier saves of the DAW](references/daw.md#save-and-go-back) are enough, if it keeps any.
2. Measure the space with every run of the check list. 1 comes back below 20 GB of free space or above 10 GB in a folder.

   ```text
   must space: check_space.py /path/to/work ../parts /path/to/temporary
   ```

3. **Keep one set of approved parts as FLAC.** The script compares the decoded WAV and FLAC samples at 24-bit precision. A match at that precision does not guarantee that all the detail of a higher-precision WAV survives. Keep the WAV if you need that precision.

   ```bash
   python3 scripts/to_flac.py parts/bass.wav parts/chord.wav
   ```

   After a successful conversion, move the WAV to a separate folder, change the names in the check list, and run it again: the results have to be the same. Delete a newly created WAV only if the checks still pass and you do not need the original precision. **Ask before you delete WAV files of parts that were there before.** When a corrected part replaces an old one, keep the old one in another folder until the user has heard the whole song and it has passed, then ask. Never leave a WAV and a FLAC of the same name side by side: nobody can tell later which one is the sound in use. A WAV that was calculated can be louder than FLAC can hold; then 1 comes back. Leave it as WAV, or lower it first and note by how much.
4. **Delete at once what you made for a trial and will not use.** Ask before you delete accepted versions, trials without an answer, finished files that the user got, exports of earlier versions, copies that are the way back, and anything that you did not make. When you need space, choose by `frees` in the output of `check_space.py`: a copy made with `cp -c` shares its contents and frees nothing. `link` means that only the link goes. Keep settings, scripts, measured values and the reason why something was not used. Before you delete, see that no document, script, check list or DAW project points to the file; sound inside a project is [taken out of its list first](references/daw.md#remove-unused-sound). Then tell what was deleted and how much space it gave.
5. **Offer to tidy the DAW project twice, before the user asks:** when the backing is complete (end of stage 4), and at the end of stage 5 if it was done. Show the list of what would be deleted, together with order, colours, icons, names and folders of the tracks. Delete nothing before the answer ([how](references/daw.md#tidy-the-project)).

## Keep the notes of the project up to date

When the user has to tell you something that you could have offered, when a step had to be repeated, or when a way turned out faster, write it into the notes of the project: what to do, when, why, and how to check it. Correct every place that still gives the old reason. The next song starts from there.
