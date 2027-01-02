---
name: daw-cover-workflow
description: >-
  Recreate a backing track and guide melody using generic DAW operations. Check the DAW-specific guide for tested steps.
  Use the included scripts to check local audio and MIDI files for missing or extra notes, pitch errors, gaps in separated stems,
  clashes with the key and leaks from the original recording. Measure level, stereo width, tone and note length. Check the final files.
  Use before: splitting a song into stems, turning audio into MIDI, transcribing melody, drums, chords, bass, guitar or effects by ear,
  making or changing a sound, setting level and pan, changing the key, a listening comparison, mixing, mastering, operating or changing a DAW,
  exporting, handing files over, clearing work files. Triggers: cover song, backing track, guide melody, stem, audio to MIDI, missing note,
  wrong pitch, dissonant, too loud, sounds different, too long, clipping, transpose, template, next step.
  Read it even if nobody says "skill". Not for: lyrics, videos, cleaning a recorded voice, legal research.
---

# Rebuild a reference song in a DAW

The user listens and decides. You prepare, measure and operate. The user may know nothing about music, so do not wait until they notice a missing check or an easier way: offer it first. Explain a music term in a few words when you use it for the first time.

Use the [stages](#stages-of-a-song) as the usual order. The user can change the order, scope and preferences. Keep the [fixed points](#fixed-points), the conditions a method needs and the decisions that later work depends on. Apply an answer only to the question it settled. A remark about level says nothing about note length.

Background on terms, sound design, mixing and listening is in the [documents of this repository](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md). "Not verified" marks steps not tested on screen for this project.

**The pages name what the DAW has to do, not where it is in the menus.** Every such name is explained in [What the DAW has to do](references/daw.md). Before the first operation in each DAW, find [its skill](references/daw.md#skills-for-single-daws). Keep analysis separate from the [production choice](references/start.md#choose-the-production-daw).

1. Form its name from `daw-cover-workflow-for-` and the DAW name in lower case with hyphens. Match the whole name in the available skills. For a listing like `plugin:skill`, which an installed plugin has, compare the part after the colon and check that the plugin has the same name. Use the full listed name to load it.
2. Read the matching skill once per DAW and look up each operation there. Use each skill's own listed folder for its references and scripts. If a DAW skill sent you here, return to it only for operations in that DAW. Do not load this skill twice.
3. If there is no match, use [the list of operations](references/daw.md) to look up each needed step in the manual before using it.

As a whole, the steps were tried in one DAW only. For another, its skill says what was tried there. Everything else is not verified.

## What the project has to provide

**Before starting or resuming a song, [confirm the project folder](references/start.md#choose-the-project-folder).** The user chooses it before analysis, trials or any DAW session. Never start in a temporary location.

**Start with the intended use.** Read the project's own notes first. Who needs what, how close should it be, what must stay unchanged, and who decides? Check dates or revision limits if agreed. Ask only for missing answers that affect the next work. Measure what you can. The table is a lookup list, not a questionnaire. Examples supply no values for a song.

Keep decisions with the part or file version they cover. Distinguish a working assumption, a decision, an open question and something that does not apply. For an open question, note what waits for it and what can go ahead. On resuming, match the saved project, files and check list to the last decision before picking up the next step. Recheck only decisions affected by a change.

| What | Where it is used |
|---|---|
| Name and place of the original recording, of any version without the voice and of the stems in use, each with the signed offset for project bar 1 and the first musical downbeat | almost every script (`file@BAR1`, `--bar1`) |
| Source file and measured sample rate, agreed project rate and working file | [Project sample rate](references/start.md#choose-the-project-sample-rate), setup, separation and export |
| Tempo, metre, key, and whether one of them changes inside the song | checks that use beats or the key |
| List of the sections with their first and last bar, and the groups of bars that repeat | `--repeat`, `--bars`, listening places |
| Who sings which line, the names of the guide tracks, who sings the harmony | guides |
| Where available, the rule for counting the sounds of the lyrics, and the number per line (numbers only) | [melody](references/melody.md#compare-with-the-number-of-sounds-in-the-lyrics) |
| Names of the tracks in the DAW and in the MIDI file | track selection and comparison |
| The chosen production DAW and version, the screen language and the audio devices. Record tools used only for analysis separately. | [the DAW](references/daw.md), [screen](references/screen.md) |
| For a DAW without a skill of its own: where each operation is, and what it does with fader, pan and output | [the DAW](references/daw.md) |
| If there is a choice, the display on which the user wants the windows, and whether small windows may stay elsewhere | [screen](references/screen.md) |
| Software and sounds that the user owns and allows, with the terms of use that were read | [available tools](references/start.md#available-tools) |
| Use, decision maker, what must stay, agreed omissions and differences, scope and reason for each decision | planning, the check list and resuming work |
| The check list, with coverage, gaps and reasons for accepted differences | [export](references/export.md) |
| Level of the output bus, version number of the files, what was handed to whom | [finish](references/finish.md) |
| User-chosen project folder, its resolved path and where backups go | setup, saving, resuming and cleanup |

## Avoid repeating work

Before starting a costly step, check the project notes and the actual files. What is the next decision, what evidence already answers it and what would have to change if the answer changed? Use the existing notes and check list. Keep the file version, relevant settings and coverage with each result.

- Reuse work only when the inputs, method, settings and required coverage still match. A matching file name or an accepted warning alone cannot establish that. Resolve an uncertain match before relying on it.
- Collect compatible corrections before editing or exporting. Separate changes when the user needs to hear their effects individually. Postpone work that depends on an open decision when it would have to be redone.
- Follow the effects of a change through the workflow. A level edit can affect a shared effect, the mix and delivered files without changing the source analysis. A different start time affects timing comparisons even if the notes are unchanged.
- Check live state when it matters. Always verify the actual destination and selection before writing, recheck alignment after import, and [check the final version](references/export.md#scope-of-a-check-run). Keep listening decisions, required corrections and permissions distinct.

## Fixed points

- **The sound of the original recording never gets into the finished work.** Sound separated from it is the same thing, and so is one drum hit cut out of it and played by a sampler. For measuring and comparing it may be used on this computer.
- Do not send the original, or anything separated from it, to an outside service. Before you use a new separation function, make sure that it works on this computer only.
- Do not put lyrics in notes, files or commands. Keep only counts. Leave any arrangement for the singer to obtain lyrics to the people involved.
- Stay close to the original. A new arrangement, a translation or other words can need the permission of the authors.
- Keep every part except the drums as MIDI notes, so that the key can still be changed.
- Before you publish, find out who manages the rights of the composition where the user lives. That is outside this skill.

## Stages of a song

Read this when starting or resuming a song and when a stage ends. Mark progress in the project notes. If starting partway through, check which earlier decisions and results still hold. Do not repeat a question the user has already answered for this version.

| No. | Stage | It ends when | Ask the user | Go back when |
|---|---|---|---|---|
| Before work | [Choose the project folder](references/start.md#choose-the-project-folder) | the user has selected a persistent location and `check_project_folder.py` passes | where to keep the project if no valid choice is recorded | a path is temporary, uncertain, inaccessible or different from the agreed location |
| 1 | Rights and material | the user has confirmed the manager for every author and the material that may be used | whether to go on | the use changes or an arrangement, translation or new words are wanted |
| After 1 | [Choose the project sample rate](references/start.md#choose-the-project-sample-rate) | the source is unchanged and the measured working file rate matches the agreed project rate | for a source other than 48 kHz, whether to use a converted copy at 48 kHz or keep the source rate | the source changes, its rate is unknown or the agreed rate is unavailable |
| 2 | Tempo and sections | timing [measured in two ways](references/start.md#measure-the-tempo-in-two-ways) holds to the end, the sections are listed and the limits of the checks are known | to listen to the [section borders](references/start.md#tempo-and-sections), then whether to check [undecided beats](references/start.md#when-a-beat-stays-undecided) with another tool | timing drifts or the source changes |
| 2a | [Choose the production DAW](references/start.md#choose-the-production-daw) | the user's choice and usable version are recorded for this project | which DAW to use if still open | the choice becomes unavailable or a required operation cannot be done |
| 3 | Guide melody | each assigned line has been checked for pitch, timing, length, missing and extra notes, and the user accepts the guide | who sings what, whether it passes, then any open questions about players and key | an unexplained difference or gap remains, including a [count difference](references/melody.md#compare-with-the-number-of-sounds-in-the-lyrics) where counts apply |
| 4 | Finish the backing with the sounds of the DAW | it works without the original, no part [hides the voice more than in the original](references/mix.md#check-that-no-part-hides-the-voice) or the rest is listed, required corrections are done, the user has heard the whole and either agreed to record over it or named improvements, and has decided [which known differences to correct](#ask-whether-to-correct-known-differences) | which parts pass, agreed omissions, [whether to correct known differences](#ask-whether-to-correct-known-differences) and after that [whether to compare other sounds](#decide-on-stage-5) | a check or listening reveals a missing, extra or wrong sound |
| 5 | Compare only the selected parts | the user has chosen what to keep for each part due now and heard the result in the whole backing | whether each change is better and whether this version is ready for recording | a change fails to improve the sound, so restore the previous one |
| 6 | Prepare the [files for their intended use](references/finish.md#agree-on-what-to-hand-over) | the requested set is checked and identified by version and purpose | what to give to whom and when | a [delivered file changes](references/finish.md#when-there-is-a-new-version-after-the-handover) |
| 7 | Singer, conditions and key | the singer agrees, key and harmony are settled and the [recording conditions](#before-recording) below hold | who contacts the singer if needed, and any outstanding decisions | the key changes or a selected comparison was waiting for it |
| 8 | Record, clean, tune the voice | not verified | not verified | not verified |
| 9 | [Mix, then master](references/master.md) | every file to deliver passes the measurements, came out the same in two exports, and the user has accepted it in full. Not verified with a recorded voice | [how to go on](references/master.md#settle-before-you-begin), which groups to hear, whether a second finish is wanted | a part or the voice changes |
| 10 | Publish | not verified | whether it may be published | not verified |

A backing for others can go through stage 9 without 7 and 8, before any voice is recorded.

- **Prepare the [playable draft](#from-stems-to-a-playable-draft) across the requested stems without waiting between steps.** Test costly uncertainties on a representative passage as you work. Let the user hear the draft before investing in detailed work across the whole song. Eight bars with the important parts together often suffice. Use separate passages when they never play together, or the whole of a short piece. Include difficult transitions. Extend a successful trial in place when possible. A trial covers only what was heard and checked.
- **Stage 4 uses only the sounds that come with the DAW, and finishes everything that needs no other instrument:** rhythm, melody, [note length](references/tone.md#match-the-length), stereo width ([chords](references/chords.md)), [left-right movement](references/mix.md#check-left-right-movement), and the reverb and echo that a part has in the original. Whatever is left for stage 5 stays undone in a song that skips it. Sounds that the maker of the DAW offers free of charge count as part of the DAW. When nothing in it suits a part, use the nearest sound and name the part at the end. [Voices that are not sung](references/voice.md) are outside this rule.
- Ask together about any unknown singers, players and key. Allow "decide after the guide". Check availability and range early when someone else is involved. After the guide passes, show each singer's range and long notes and revisit only open decisions. Work in the original key provisionally if needed. Use the timing verified in stage 2 when available.
- Agree how often to listen to the whole. Keep decisions by part even when reviewing several together. [Offer to tidy](#keep-the-work-folder-small) when there is something new to clear.
- A [template](references/daw.md#make-a-template) that holds only the frame of tracks saves the setup of the next song.

### Decide on stage 5

Ask once at the end of stage 4. Only the user selects parts. If the recorded voice later reveals a new problem, reopen the choice only for that part. A required correction stays due even if the user skips optional comparisons.

1. Use the whole-backing listen at the end of stage 4 to identify parts to improve. If the user already heard this version, ask only for missing decisions. After that show the other measured differences and [ask whether to correct them](#ask-whether-to-correct-known-differences). Begin with stage 5 when that is answered and the chosen corrections are done. For each proposed trial write into the project notes what should improve, how to tell, and when to stop. [Tell it after the comparison](#the-request-and-the-answer). Respect any agreed time or attempt limit. If the user hears no improvement, keep the present sound.
2. List what could be tried for each of them:
   - instruments that the user owns ([how to list them](references/start.md#available-tools)), with their [terms of use](references/tone.md#choose-another-instrument)
   - for short sounds such as a single drum hit, a calculated sound ([compare it](references/tone.md#compare-the-first-moment-of-a-drum), [play it from notes](references/tone.md#short-sounds-in-a-sampler))
3. Suggest what the table says, with the reason. Say that stage 4 used only the sounds of the DAW, and name the instruments that were not tried.

| Situation | Suggest |
|---|---|
| No part to improve | skip stage 5 |
| A part to improve, and an instrument that may be used for it | do it for that part only |
| No other instrument, but the part is a short sound | try a calculated sound only |
| No other instrument and no other way | skip it, and keep the difference in the notes of the project |
| Worth doing, but the key is open | wait for the key if it could affect the choice. Compare unaffected parts now, including drums, and others now if the user prefers. Record which selected parts wait. |

Keep the stage 4 sound for every skipped or waiting part. Proceed to stage 6 with the current version for practice or discussion. Name any provisional choices.

### Before recording

At stage 7 use the following questions in order. More than one can apply.

| Question | Action |
|---|---|
| Is the key still open? | Continue only work independent of the final key. Hold the request for final vocals. |
| Did the settled key change? | Only then make and check a [new version in that key](references/key.md#when-the-key-really-changes). |
| Did any selected parts wait? | Once the key is settled, do stage 5 for those parts even if the key stayed the same. Do not ask whether to compare them again. |
| Did delivered sound change? | Check the [effect on the handover](references/finish.md#when-there-is-a-new-version-after-the-handover). Replace only what the user chooses. |
| May the singer record over this version? | Confirm timing, guide, key, harmony, recording arrangements and the version the singer will use. Resolve required corrections and outstanding checks. Use the user's answer for this version or ask if missing. |

**A practice copy, a list of improvements or a skipped comparison does not grant permission to record.** If the answer is no, return to the affected work. Keep the accepted version until the replacement passes. Permission to publish is a separate decision.

## Find what to read

Find the row, then read the linked section before you act. The steps of each part are in `references/`.

| What comes next | Read first |
|---|---|
| Any operation of the DAW | [What the DAW has to do](references/daw.md), then the same name in the [skill of the DAW](references/daw.md#skills-for-single-daws) |
| Begin or resume a song | [Choose the project folder](references/start.md#choose-the-project-folder), then [set up](references/start.md#set-up) |
| Start production, including a short trial or a backing without a guide | [Choose the production DAW](references/start.md#choose-the-production-daw) |
| Create a project, convert or separate a source | [Choose the project sample rate](references/start.md#choose-the-project-sample-rate), [use the DAW for conversion](references/start.md#use-the-daw-for-conversion) if needed, [keep 24 bits](references/start.md#keep-24-bits) and [verify the working file](references/start.md#verify-the-working-file) before analysis |
| Tempo, bar 1, sections | [Tempo and sections](references/start.md#tempo-and-sections) |
| Split the original | [Split a song](references/start.md#split-a-song), for a separated voice [measure gaps](references/melody.md#measure-gaps-in-the-separated-voice) |
| Work from new or existing stems, turn sound into notes or assign instruments | [From stems to a playable draft](#from-stems-to-a-playable-draft), [start with the converter of the DAW](#start-with-the-converter-of-the-daw) |
| Check a guide | [Whole song](references/melody.md#check-the-guide-across-the-whole-song), [gaps and counts where available](references/melody.md), [repeated sections](references/melody.md#compare-repeated-sections-of-the-guide), [quiet places](references/melody.md#decide-quiet-places-by-chord-and-repeat) |
| Notes were made or corrected; something sounds dissonant | [Look for clashes before anybody listens](#look-for-clashes-before-anybody-listens) |
| Drums, chords, bass | [Drums](references/drums.md), [chords](references/chords.md), [bass](references/bass.md) |
| A mixed stem sounds too busy or fills the rests | [Check extra notes in a mixed stem](references/chords.md#check-extra-notes-in-a-mixed-stem) |
| Effects, short beeps, guitar, echoes | [Effects and guitar](references/effects.md) |
| Spoken sounds | [Voices that are not sung](references/voice.md) |
| Choose a tool or suggest a purchase | [Available tools](references/start.md#available-tools) |
| Make or correct a sound | [Match the sound](references/tone.md) |
| A note is too long, too short, cut off, or stays | [Match the length](references/tone.md#match-the-length) |
| Choose or change an instrument | [Choose another instrument](references/tone.md#choose-another-instrument), then [measure the new sound first](references/tone.md#measure-a-new-sound-first) |
| Drums sound rough, sharp or loose | [First moment of a hit](references/tone.md#compare-the-first-moment-of-a-drum), in the whole mix [its very start](references/mix.md#compare-the-very-start-of-a-hit), then [how long it stays](references/tone.md#does-a-drum-stay-too-long) |
| Sound and level of a guide | [Sound of a guide](references/tone.md#choose-the-sound-of-a-guide), [level of the harmony guide](references/tone.md#level-of-the-harmony-guide) |
| Which part to correct first; whether to add an echo or reverb | [How much does it change the song?](references/mix.md#how-much-does-it-change-the-song) |
| Level, pan and width | [Level and width](references/mix.md) |
| The user has said that known differences are to be corrected | [Correct known differences](references/tune.md) |
| Compare with an original that has a voice | [Make the original without its voice](references/mix.md#make-the-original-without-its-voice) |
| The end of stage 4, or sounds were replaced | [Check that no part hides the voice](references/mix.md#check-that-no-part-hides-the-voice) |
| Mix, master, compressor, equalizer, limiter, the level of a backing for others | [Mix and master in the DAW](references/master.md) |
| Change the key | [Change the key](references/key.md) |
| Let the user listen | [Prepare a listening comparison](#prepare-a-listening-comparison) |
| Change DAWs during production | [Change the DAW](#change-the-daw) |
| Operate the screen, or ask the user to | [Screen](references/screen.md) in full, then what the [skill of the DAW](references/daw.md#skills-for-single-daws) says about its screen |
| Remove unused sound or old tracks; tidy the project | [Remove unused sound](references/daw.md#remove-unused-sound), [tidy the project](references/daw.md#tidy-the-project) |
| Fade at the end of the song | [Fade the whole song](references/daw.md#fade-the-whole-song) |
| Export, or end a step | [Before and after an export](#before-and-after-an-export) |
| Backing, guides, stems and MIDI to hand over; one more part later | [Finished files](references/finish.md) |
| The backing passed: what is left to do | [Steps up to publishing](references/finish.md#show-the-steps-up-to-publishing) |
| Keep or clear work files | [Keep the work folder small](#keep-the-work-folder-small) |

## Use the scripts

Run the commands below from the skill folder. Substitute full paths in the [chosen project folder](references/start.md#choose-the-project-folder) for example inputs and outputs. Keep project data out of the skill folder. The scripts need Python 3 and FFmpeg, and send nothing anywhere. `--help` prints the usage. Exceptions: `heard_words.py` needs a local `whisper-cli` and model on macOS; `check_original.py`, `rebuild_blind.py` and `check_space.py` need macOS; `run_checks.py` cannot run on Windows. Automated tests run on macOS and Linux. That does not verify the DAW steps on both. Checks using beats assume constant tempo and 4/4. Check [timing](references/start.md#tempo-and-sections) before using them.

**Choose checks by what is present and what each one can measure.** Use the supplied script where it fits. Read its `--help` for inputs and limits. Do not invent a measurement on the spot or judge a table by eye. For gaps use an independent comparison, including listening where appropriate. Record the scope and result separately. Leave anything still in doubt open.

- **Exit code:** 0 passed, 1 something looks wrong, 2 could not be measured. Never count 2 as passed. Read it with `echo $?` directly after the command: behind `| head` or `| tail` you get the 0 of that program. To shorten the output, write it to a file.
- **On your own export,** investigate 1 before proceeding. Use the [check list](references/export.md#write-a-check-list) to distinguish errors from clues. Confirm a suspected change in synth width on a separate trial where needed. Keep the approved file intact.
- **On stems of the original,** every finding is a candidate. Other instruments can leak in and quiet sounds can disappear. Check the same place before separation and, if available, in another local separation. Agreement between repeats only helps where the performance is the same.
- **BAR1:** use the shared origin at project bar 1, including any lead-in. A file can begin before or after it. Do not trim to a later downbeat. Give the second with `--bar1` or `file@seconds`. Measure it, do not remember it. A wrong value gives no error, only slightly wrong numbers.

  ```bash
  python3 scripts/find_bar1.py original.wav@0.05 stem.wav no-voice.wav
  ```

- An export that begins later gets a negative value (from bar 9 at 120 BPM: `@-16`). `check_notes.py` does not notice when the value is wrong by one repeat, so run `check_export.py` first with the same value.
- `cannot tell` marks what sound alone cannot decide. `--all` prints the places. It is not a pass.
- `N of M notes checked`: when N is smaller, the rest was not measured. Bars that never repeat have to be checked by ear.
- Do not pass a whole part after measuring some of its tracks or bars.
- Two checks or more go into one [check list](references/export.md#write-a-check-list) and run side by side.
- Use a fresh path for audio. Use `--replace` with `mix_parts.py` and `two_pictures.py` only for disposable results. Check reports are refreshed on each run. An explicit `--accept NAME --review ID` without rerunning commands can replace the [saved review](references/export.md#write-a-check-list) for that check.
- Separate **requirements** (such as no original audio), **measurement limits** (such as the number of repeats) and **clues** (such as a level difference). Most thresholds come from one song. Before relying on a clue for a different part or use, check it against a comparable part approved by ear and, where available, a known error. If it misses the error or flags the approved part, investigate the cause. Use only documented options and record the reason for any change. Never loosen a limit just to pass.

When developing a new measurement outside the song workflow, check the following points.

- **Measure a sound of your own first, whose answer you know.** When the number does not fit, stop until you know why. The same holds when you corrected something and the number did not move. A second method has to work in another way than the first: two methods that both look at one fixed pitch both miss a note that slides.
- Join left and right with `one_channel` of `sound.py`, not with `aformat=channel_layouts=mono`: FFmpeg makes a WAV with decimal numbers 3 dB louder there than one with whole numbers. To make two channels from one, use `pan=stereo|c0=c0|c1=c0`; `-ac 2` and `aformat` lose 3 dB.
- Two `highpass` and two `lowpass` filters do not separate neighbouring bands well enough: a strong neighbour can hide 6 dB of difference. Cut out the time first, then calculate the pitch, as `hit_decay.py` does.
- Do not put a filter that needs the time after `amix`. With FFmpeg 9.1, sound after the end of a shorter input sometimes has no time stamp: a fade is then skipped, or the command never ends. Fade every input first and make all equally long with `apad=whole_dur=SECONDS`.

## From stems to a playable draft

**For production, continue from separation through MIDI, instrument assignment, corrections, setup and saving without asking to proceed between steps or stems.** Start here too if the stems already exist. A progress update or a short technical test does not require a reply. Respect an explicit stop, a requested checkpoint or a narrower task such as analysis or separation alone.

Keep the [setup checks](references/start.md#set-up), [production DAW choice](references/start.md#choose-the-production-daw) and [screen permissions](references/screen.md#take-over-the-screen). When asking for input access, describe the operations through saving and checking, and their expected duration. Stay within the permission granted. Stop screen input if permission ends, the target is uncertain or the user is listening. Never infer permission from silence.

1. **Account for each requested stem.** Check alignment, identify its parts and [reuse verified work](#avoid-repeating-work). Resume at the first missing step for each part. Keep reference audio muted except for the isolated full mix switch test and requested comparisons.
2. **Make editable MIDI.** [Check the converter](#start-with-the-converter-of-the-daw) on a representative passage, then continue across the requested range. Use the part references to resolve gaps. Check note or hit timing, pitch or drum mapping, and missing or extra events. Chord names alone do not supply notes. For shared pitches or repeated chords, [trace the attacks across stems](references/chords.md#trace-a-chord-across-stems) before splitting parts or choosing different sounds. Mark uncertain passages. For silence or material without a MIDI part, record why and continue.
3. **[Assign an instrument](references/daw.md#change-an-instrument)** to each MIDI part. Keep a suitable existing assignment or use a provisional sound included with the DAW. Use a guide sound for sung lines. Immediately map each role to its track and channel names before the first export by name. Name each sung guide in the user's language (for example **Guide Melody**), distinguish multiple lines and label the reference vocal separately. Resolve missing, garbled or duplicate names and verify the notes selected by each exported name. With reference audio muted, [check every MIDI note against audio](references/export.md#check-every-midi-note-against-audio) across the song. Trace missing sounds to their cause, correct them and verify fresh output before judging accents.
4. **[Check note timing and overlaps](#check-note-timing-and-overlaps)** against the reference and across parts. Check individual hits and accents, correct errors and recheck the result. [Identify passages to revisit](#identify-passages-to-revisit) on this version. Getting a signal from each instrument is only a routing check.
5. **[Set up the draft for listening](#set-up-the-draft-for-listening)**, [mark passages for listening](references/daw.md#mark-passages-for-listening) and [save and verify](references/daw.md#save-and-go-back) in the chosen project folder. Combine these settings in one presentation save. Preserve accepted versions. Confirm the saved version, tracks, MIDI, assignments and playback state, then verify each jump with playback stopped as part of the saved marker check. Keep pre-edit backups separate. Record coverage and checks by part. If a part is blocked, keep it pending with the reason and finish the independent work still permitted. A stop for the whole task takes priority.

**Stop before listening.** Report the saved version as a provisional draft, the corrections, the guide controls and how to jump to each remaining candidate. If required work or verification is missing, report an incomplete draft and the affected passages. Only the user can accept the guide or the backing. Wait for the user to resume before starting a [listening comparison](#prepare-a-listening-comparison) or further production.

### Check note timing and overlaps

- Compare actual note starts and releases with the aligned original throughout the requested range. Use the stems to isolate parts and check uncertain attacks against the full recording. Compare MIDI positions with the sound the assigned instrument produces. Check a shared offset, tempo drift and instrument attack before moving individual notes. Preserve timing heard in the original, including deliberate departures from the grid.
- For a single line, [compare the two sounds](references/bass.md) with `note_times.py` where applicable. It measures starts after gaps and reports medians. Inspect individual outliers, connected notes, [chords](references/chords.md) and [drums](references/drums.md) separately. A matching average cannot clear a passage.
- For each sung guide, [check the whole song](references/melody.md#check-the-guide-across-the-whole-song) and [compare repeated sections](references/melody.md#compare-repeated-sections-of-the-guide) before saving the draft, even when note counts agree or no word counts are available. Check the actual guide against the voice in each occurrence. Keep supported variations. Report pitch errors and silence separately, including echoes first.
- [Check the assigned sounds together](references/chords.md#trace-a-chord-across-stems) for a chord scattered across instruments, doubled notes or a delayed copy played as a new attack. Before applying a rewrite across the song, [test a clear occurrence and a separate passage](references/chords.md#test-a-rewrite-before-extending-it).
- When several instruments in a stem share one sustained sound, [check for extra notes and filled gaps](references/chords.md#check-extra-notes-in-a-mixed-stem) even if every MIDI note plays. Test thinning separately from any split supported by the original. [Compare revisions at the same positions](references/chords.md#compare-revisions-at-the-same-positions), including omitted notes and passages left untouched. Report any worse attacks, levels or tails separately.
- [Check overlaps](#look-for-clashes-before-anybody-listens) in the current guide, harmony and backing together. Inspect wrong pitches, extra notes and releases that run into the next chord. Check overlaps within one track and audible tails separately. Correct confirmed transcription or playback errors. Preserve dissonance present in the original. Record ambiguous bars for comparison after the user resumes. Protect accepted parts.
- [Recheck affected passages and interacting parts](references/export.md#scope-of-a-check-run) on the corrected version, including the sound after any instrument change. Keep unresolved timing and pitch differences visible in the report.

### Identify passages to revisit

- Check [missing or extra hits](references/drums.md) by instrument against the drum stem and the aligned original. Check whether the assigned instrument actually sounds at each hit. A weak hit lost in separation or a note sent to the wrong drum can look like a counting error.
- **When one note or hit stands out**, restore missing neighbouring notes first and verify the new output. If neighbours remain unverified, keep the accent decision pending. Compare the event and its neighbours in the aligned original, the stem and the assigned instrument's actual output. [Measure the individual event](references/mix.md#strength-of-one-drum-hit) in matching windows. Check the part alone and in the backing for doubled notes, overlapping tails or processing. Match level and [timbre](references/tone.md#order-of-the-work), including the attack, overtones and decay. Preserve original accents. Velocity alone cannot establish loudness. Re-export and recheck the affected notes and their neighbours after changes.
- From the corrected draft, list remaining clashes, missing or extra hits, silent or extra notes, lingering tails and isolated level or tone differences that need listening. Separate **confirmed** observations from **suspected** causes. Record the evidence and any missing or unreliable comparison. A measured peak can be real while its cause remains unknown. Do not mark an accepted difference again unless the relevant sound changed.
- Give each candidate its exact project position. Convert source times and grid locations using the current alignment and tempo map. Use the expected onset for a missing hit. Label each marker with the instrument or parts, kind of doubt and status in the user's language. At the same position use one jump for all affected parts and issues. If space is tight, use a short label keyed to the full entries in the project notes. When nothing remains, report that for the checked material, identify any older review group as historical and skip marker creation.

### Set up the draft for listening

1. Check the existing role mapping, including **Guide Melody** when present. A name change alone requires updating the mapping and affected check lists. Reuse audio only with verified identity and routing. For a sound change alone, keep the MIDI. For changed notes or track targets, repeat the affected comparisons.
2. Keep **one visible track for the original full mix** next to the generated performance, independent of both the performance and the [stem group](references/daw.md#group-tracks). Reuse the aligned recording and label it clearly. Keep the guide visible and independently switchable. Preserve routing, levels and edits. If the full mix is unavailable, report the missing comparison and leave it unverified. Do not substitute a sum of stems.
3. Stop playback. Clear all solos, including hidden tracks and groups. Mute the original and all stems at track level and silence unused alternatives. With the original's track mute engaged, check the region mute separately. Clear only unintended mutes on the reference audio needed for playback. Verify silence before [hiding or collapsing the stem group](references/daw.md#hide-rows). Leave the full mix visible and track-muted. A separated voice that stands [next to the guide](#guides) stays muted too, and may stay visible.
4. Enable the generated backing and guide together when both are in scope. Silence monitoring safely. [Match playback loudness in LUFS](references/mix.md#match-playback-loudness) as part of the [switch to the full mix and back](references/daw.md#switch-between-rows) at the same position. Mute only the guide, verify that the backing continues and repeat the switch with the guide muted. Then restore the guide and verify both. Stop, clear solos and restore the playback position, loop and monitoring level before saving. For a narrower request, check just the requested parts.
5. Use the presentation save in step 5 of the draft. Confirm visibility, mutes, solos, the enabled performance and the comparison level after saving. Restore the position after the marker check. Give the exact full mix and guide track names, the tested control to switch to the original and back, and how to mute and restore the guide alone. Report the measured difference and peaks. A required switch or level match left unverified makes the draft incomplete. For a later backing-only export, [check the exclusions](#before) again.

## Start with the converter of the DAW

First find out whether [the DAW can make a draft](references/daw.md#turn-sound-into-notes) for this kind of sound. Try a representative passage if possible. Compare the result with the sound and report what was checked, where it disagreed and what remains uncertain.

| Sound | Check in the draft |
|---|---|
| Sung line | pitch, starts, lengths, [repeated sections](references/melody.md#compare-repeated-sections-of-the-guide) and, where available, [sounds per line](references/melody.md#compare-with-the-number-of-sounds-in-the-lyrics) |
| Single instrument line | starts, lengths and pitches, including octave errors |
| Several notes at once | which notes sound together and whether any drop out |
| Drums or other unpitched sounds | positions, missing and extra hits |

Use a draft only where it helps. Compare unclear passages independently. If there is no suitable converter, follow the applicable part reference. A close count alone cannot confirm pitch or timing.

A converter for one note at a time (voice, bass) does not work for chords. A bad result in one DAW says nothing about another.

## Look for clashes before anybody listens

**After you made notes of any part, check that they fit the key of the song and what sounds at the same time.** Parts that were each measured correctly can still rub against each other. Check the original before changing a note. For a [draft before listening](#from-stems-to-a-playable-draft), do steps 1–3 and recheck corrections now. Defer steps 4–5 and any listening decision until the user resumes.

1. Use `clashes.py` for major or natural minor in the supported metre. Run each key separately with `--bars`. Use `--skip` for unpitched or unused tracks and `--voices` for melodies sung together. Where the key is unclear or the scale does not fit, check the overlapping sounds in context. A count of out-of-key notes cannot settle the key or the intent.

   ```bash
   python3 scripts/clashes.py song.mid harmony.mid --check 'HARMONY*,GUIDE-A' --voices GUIDE-A --key Am --skip 'kick,snare,hat,perc*,fx-*' --all
   ```

2. Read the rows in this order. Places are `bar:sixteenth`.
   - `NOT in the key against …`: outside the key and rubbing. Examine every one, in every part.
   - `in the key against …`: two notes of the key that rub. Look at them for voice, harmony and lead. In the backing they appear wherever one chord is spread over several tracks.
   - `only leaves the key`: outside the key, but rubbing against nothing. Also appears where the chord changes for a moment.
3. Check each suspect place against the original, using a second source of evidence where possible. If the pitch remains uncertain, say so before comparing alternatives.
   - The original does not play that pitch: a mistake in the transcription. Use the pitch of the original.
   - The original plays it, and it is a `NOT in the key against` row, or you cannot tell: leave it and do step 4.
   - Other rows that agree with the original stay. Tell the user the bars and that the original has the same pitch. If the user hears them as dissonant, do step 4.
   - For parts the user has already approved, measure the overlap and report the notes and bars involved to the user before changing anything.
4. Give the user two rows in the DAW for the whole song: the pitch of the original, and the version with the pitch adjusted to reduce the clash. Nothing but the pitch may differ ([copy the track](references/daw.md#copy-a-track) without its notes and put the other pitches in). Bounce it and measure pitch and level before you hand over. Name them `before` and `after`, and give the bars to play. [After the answer](#the-request-and-the-answer) tell that `before` has the pitch of the original and which notes differ. **Do not hand over the corrected version alone.**
5. Write the chosen pitch into the MIDI file, keep the other row muted, and run step 1 again: only the places that were accepted may remain. Note them in the project and do not ask again.

`clashes.py` compares written notes on different tracks. Check the actual sound for bends, releases and level differences. Look for unintended overlaps within each track separately.

## Prepare a listening comparison

**Decide what the listener is judging.** Compare the same passages in the same context. Match levels unless level is the question. For a test of whether a difference is audible, hide the identities and vary the order where practical. For a choice, ask which works better in the backing. A measurement alone cannot answer either question.

For the full original versus the generated performance, reuse the [draft switch](#set-up-the-draft-for-listening) at the same position. Reuse the [matched playback levels](references/mix.md#match-playback-loudness) only for the checked passage, guide state and mix. After the user resumes, confirm by ear before judging the sound. Set up additional rows only for a different comparison. Use [listening files](#when-a-sound-file-is-wanted) on request or when switching is unavailable. Keep the original and its stems local. Include the final processing, such as a fade, in the version the user judges. Verify that the delivered sound preserves it.

For a whole backing, check the actual version from beginning to end. In the DAW verify playback routing, solo, mute, loop, click, sampler levels and any fade. Exclude reference tracks, guides and unused parts. When the mix depends on shared processing, [keep the whole render](references/finish.md#use-the-accepted-sound-itself) the user hears.

### Rows

How the DAW does it is in [Switch between rows](references/daw.md#switch-between-rows).

1. Record the present loop, faders, solo, mute and output state. Use the [screen procedure](references/screen.md#take-over-the-screen) for the access available throughout these steps.
2. Reuse verified comparison rows for this version and add only missing choices. A typical comparison uses `original`, `before`, `after`: the last two are the sound now and the changed one. Put nothing about the change into a name. Put them next to each other, and several tracks of one sound into a [folder](references/daw.md#group-tracks). Use a separate reference row only if the existing one cannot serve. Keep unused rows muted.
   - For a part alone, `original` is the stem. For a part inside the backing, it is the original without the voice. **Measure first whether the stem is good at that place:** compare stem with `before`, and original without voice with the whole backing, with `band_levels.py`. Where the whole agrees but the stem is far off, the separation is bad: take other bars, or compare inside the backing. When the stem holds other instruments too, put the same ones into both of your rows.
   - **For the whole song after changes in many tracks, add one row only.** Put the sum of the earlier exports into it, call it `before` and mute it. The tracks as they are now are `after`, so one press of solo on that row changes between the two. [Find out](references/daw.md#switch-between-rows) what solo does to a muted row. Add up with `mix_parts.py` and check with `band_levels.py` that the sum is as loud as that version was in the DAW, within 0.1 dB. The `amix` filter of ffmpeg makes the sound softer by default. After the answer remove the row and [its sound](references/daw.md#remove-unused-sound). One song was compared in this way, in one DAW.
   - Name only the rows that you added. Exports and scripts find tracks by name. Tell the user "the row `bass` is before the change".
3. Play the new sound with instruments and effects of the DAW if that is possible. Add audio only when it was made elsewhere, and only for the bars that are heard.
4. Align starts. Unless comparing levels, match loudness as follows. Align the added original [at the shared origin](references/daw.md#shift-the-start). Reuse verified measurements for the same state and range. For missing measurements, bounce only the affected rows ([what a bounce holds](#turn-one-track-into-sound)), and move only the fader of the rows you added, for a folder the faders inside it by the same amount. **Do this before you set solo**, because undoing a bounce can change it. A sound turned to one side is softer at the same fader. For drums also compare [the single hits](references/mix.md#strength-of-one-drum-hit).
5. Measure the likely differences (`band_levels.py`, for drums `attack_shape.py`, for width `--side`) and keep them for [after the answer](#the-request-and-the-answer). Before a made sound is heard against the original for the first time, also compare every part with its stem, over bars in which the stem holds that part: one part that is too dull and another that is too sharp cancel each other in the whole backing. Find the reason for a large difference and correct the [tone](references/tone.md#order-of-the-work) first. For a difference of level only, follow [how far to go](references/mix.md#how-far-to-go). Similar averages can hide differences in timing, length, echo or reverb.
6. [Loop](references/daw.md#loop-a-range) the place, [hide](references/daw.md#hide-rows) other rows, and make the waves visible. For several places, set the first and write down the bars of the others.
7. [Silence monitoring safely](references/daw.md#switch-between-rows) without changing solo behavior. Test both directions during playback. Verify that only the intended rows reach the output, that the user can identify them and that levels were measured at normal output. Stop, select the first choice, restore levels and monitoring, and save.
8. Tell the user:
   - **What to press**, in the words of this DAW: how to start, which key or click changes to the other row in one step, how to stop.
   - **How to see it:** what on the screen shows the row that plays.
   - **What must not be pressed**, and whether hidden rows play when no solo is set. Hiding does not have to mean mute.
   - **Which row is before the change and which is after, and the one question:** which of the two? Give the words for the answer. [Tell nothing else](#the-request-and-the-answer) before it.
9. Do not touch the DAW until the answer is there. While you wait, prepare what is needed whatever the answer is and does not use the DAW: read terms of use, measure the original, list candidates, choose the values of a sound. No heavy calculation while the user listens.
10. **Restore normal playback.** Mute reference and unused comparison rows, clear solo, restore loop and visibility, and verify which tracks play. Follow [the cleanup rules](#keep-the-work-folder-small) before removing any temporary rows or files.
    - Not chosen: leave the accepted part active and the rejected candidate muted.
    - Chosen: unmute it, **mute the old track and keep it**: it is the way back. When the new sound covers only the bars that were heard, first check it across all affected passages. When the old folder also holds a part that did not change, mute only the replaced track in it, and mute the duplicate of the other part in the new folder, or it plays twice. Give the row a name that tells the part, and search scripts and check lists for the old name. Leave its fader as it was heard.

### Inside the backing

Good when the part is small in the whole. Set no solo: then everything that is not muted plays. Before you hand over, see that the original, the stems, the guides and unused tracks are muted and no used part is. Hand over with `after` and `original` muted. Write for the user:

- How to start the backing with `before`.
- To hear the other one, mute `before` and unmute `after`; the other way round to go back.
- For the original, set solo on its row and take it off again. [Find out](references/daw.md#switch-between-rows) first what solo does to a muted row, and tell the user what happens to the mute. If the row stays silent, the user has to take off its mute too, and set it again afterwards.

Offer "the same, or I cannot tell" as an answer. Do not say beforehand that the difference is small.

### Guides

- The [saved draft](#set-up-the-draft-for-listening) uses the generated backing with the guide enabled. The comparison options below apply only when the user resumes for listening.
- **To check the notes, let the user switch between the original voice and the guide**, not between backing and guide. The right pitch and length are in the voice.
  1. Put the track of the separated voice next to the guide, outside the folder of the stems, and name it in the user's language, for example "original voice". Keep it muted. Best done right after the split.
  2. Make both equally loud with the fader of the voice only. Bounce the guide, compare it with the stem at several sung places (`band_levels.py`, the column `all`), and take the average. The marks in the single bands do not count: a voice and a guide are different sounds.
  3. With [monitoring silenced](references/daw.md#switch-between-rows) verify voice alone, guide alone and both.
  4. Hand over with the voice soloed. Explain the click that switches to the other row, and the one that plays both together.
  5. After the answer take both solos off. See that the voice is muted and that the guide is on or muted as it was before. Keep order, name and fader for the next time.
- **To judge the sound or the level of the guide**, or when the user asks for it, play it with the backing the singer will use. Early on, use the original without voice locally if available: solo the folder of the stems and the guide, and mute the voice if it is still inside. Do not make song and guide equally loud here. Leave the fader of the guide, and set the song to the level at which the guide was decided.
- Make it long enough that the guide of every singer appears.
- A part of the voice can have ended up in the stem "other". It is missing in the voice track and is heard with the song without the voice. Tell the user at which times.
- For a guide with a backing, [silence monitoring safely](references/daw.md#switch-between-rows) without disturbing solo. Verify the selected guide alone, then guide and accompaniment together, at the intended output. Check meters and confirm any isolated original voice stays silent. Stop and restore solos, levels and monitoring.
- With a soloed folder, keep it on and switch the guide with the [click that leaves other solos on](references/daw.md#switch-between-rows). Otherwise explain how to switch the guide without interrupting the backing.
- With a harmony, [look for clashes](#look-for-clashes-before-anybody-listens), [check audibility](references/tone.md#level-of-the-harmony-guide) and explain how to hear it alone and with the melody.
- Restore the comparison settings. Verify that reference and guide tracks cannot enter the next backing export.

### When a sound file is wanted

1. Compare the levels in each passage. Differences in peaks or treble can affect perceived loudness even when averages match. `--louder` accounts for a deliberate reduction.

   ```bash
   python3 scripts/band_levels.py original.wav trial.wav --seconds 8 --at 48,64,80
   ```

2. For a single passage without `--at`, `crest` gives the distance from peak to average. If matching loudness would require changing the very sound being judged, keep the original dynamics and [explain the difference after the answer](#the-request-and-the-answer).
3. For a local file with alternating excerpts, check the joins for silence and unintended repeats. Do not include the original or stems in files for others.

   ```bash
   python3 scripts/check_joined.py check.wav --every 9 --length 8
   ```

4. When it is louder than the last one, tell the user to turn the volume down first.

### The request and the answer

**Before the user listens, tell only which sound is before the change and which is after, and ask which of the two it should be.** Anything else shapes what is heard. Only the way to play them has to be told as well.

| Tell before | Keep for after the answer |
|---|---|
| which row or file is `before` and which is `after` | what was changed, why and with which values, and which instrument or plug-in made it |
| the words for the answer: "before", "after", "the same, or I cannot tell" | what was measured, known differences from the original, what you expect and what you would choose |
| how to start, switch and stop, what must not be pressed, when to turn the volume down first, and at which times a separated stem still holds the voice | whether the difference is small or large, where it is heard and what to listen for |
| the range: bar numbers, or the whole song | what has to be heard to pass, and that an earlier remark was corrected |

- The same holds for the names of rows and files, and for the choices of an answer. Mark none as your suggestion.
- **With nothing to compare,** such as the whole song, ask only whether it passes or whether something bothers the user. A bar number or a time alone is enough.
- A question that comes before a comparison, such as which part to try, does not say what difference to expect either.
- Answer what the user asks, also before listening.
- The report of a [provisional draft](#from-stems-to-a-playable-draft) still names the places to revisit, because the user jumps to them. There is no before and after in it yet.

**Right after the answer tell everything that was changed:** part or bars, before, after and the reason, in a table, and which instruments or plug-ins made this version. State the weak points and the differences from the original that you know: what and why. [Ask in the same message whether to correct them](#ask-whether-to-correct-known-differences). Do this before the next stage begins, and say that the answer can still be changed. **Whether something may stay different is for the user to decide.**

At "the same, or I cannot tell", keep corrections of missing notes and of length, leave the sound itself as it was, and do not ask to listen again. When something bothers the user and it is unclear what, offer these words. Do not show them before.

| Word | Listen for |
|---|---|
| Level | too loud, too soft |
| Brightness | much treble, or dull |
| Start | sharp or soft |
| Length | cut early, or stays |
| Space | echo or reverb behind the sound |

Before listening, choose a [capture path](references/finish.md#use-the-accepted-sound-itself) that preserves the processing, level, precision and tail. When a part passes, [keep the accepted audio](references/finish.md#use-the-accepted-sound-itself) for that version. Do not replace it with a fresh export. Preserve processing that can only be heard on the whole mix.

When a trial made outside the DAW passes, keep that part alone, before it was mixed with anything. After you rebuilt it in the DAW, this tells note by note whether it is as loud as the trial, without another hearing. Bars that were changed on purpose later are left out with `--bars`; write the reason into the check list.

```bash
python3 scripts/same_as_trial.py trial.wav export.wav --midi song.mid --track echo-left,echo-right --bpm 120
```

When levels were accepted in a file, move them to the faders of the DAW at once: they exist only in the command that made the file. If the numbers are gone, calculate them. `against the first` is the level against the first part. If `left over` exceeds −10 dB, discard the displayed gain estimates. Check for missing or incorrect files, misaligned start times and processing applied to the mix.

```bash
python3 scripts/find_gains.py accepted.wav@-46 no-voice.wav@0.05 GUIDE-A.wav GUIDE-B.wav
```

When you find something better after a part has passed, do not change it silently: [compare before and after](#the-request-and-the-answer) and ask. What the user has already told you to correct is corrected without asking again. Put a question that you announced before the next stage begins.

#### Ask whether to correct known differences

**Telling the user about a difference from the original is not enough. Ask whether to correct it,** at any stage and also after the sound was accepted. "Say so if you want something changed", followed by a question about something else, is no such question.

1. In a part that has not been accepted yet, correct what you know how to correct before the user listens. Ask about what is left after that, and about what you find later in an accepted part.
2. After the user has listened and answered, show everything that is left in one table: part, bars, difference, how it would be corrected, [how much the whole would change](references/mix.md#how-much-does-it-change-the-song), time. Write "not measured" where that is so. Keep a difference without a known correction in the table too: name the other method that could decide it, or say why it has to stay.
3. End that message with this question only: correct all of them, none, or the parts that the user names. Suggest all. "All" means every difference with a known correction. When every difference left has to stay, tell why and do not ask.
4. If differences are left that another method could decide, ask after that answer whether to check them that way. Say what happens without the check: what the step for it says, or else they stay as they are. With yes, also correct what the check decides. When the table holds no other differences, ask this question at once, as for [an undecided beat](references/start.md#when-a-beat-stays-undecided) or [a weak sound](references/export.md#search-passages-that-do-not-repeat). Ask whether to go on or to compare other sounds after these answers.
5. Correct what was chosen ([order, measuring and when to stop](references/tune.md)), then [let the user compare](#prepare-a-listening-comparison) before and after. Before you call it corrected, [measure every row of the table again](references/tune.md#when-to-stop) in the way in which it was found. Do not repeat the table in that request.
6. Write down what stays different, with the date of the answer. Do not ask about it again unless the sound and the difference have changed.

## Change the DAW

For the initial choice, see [Choose the production DAW](references/start.md#choose-the-production-daw). If production has started, identify the failed step and what a different method could improve. If another permitted DAW is available and a comparison would help, try the same passage and compare both results. Distinguish using one better operation from moving the whole project. Show what could transfer, what would have to be rebuilt and how to protect accepted work. If the user chooses to move production, update the recorded DAW and version and recheck the affected work. If switching is unnecessary or unavailable, stay in the current project and report remaining limits.

When switching requires closing the current DAW, use these steps.

1. [Save](references/daw.md#save-and-go-back), and quit the present DAW from its menu.
2. See that it has ended, on a Mac with `pgrep -lf "NAME.app/Contents/MacOS"`.
3. Read the [skill](references/daw.md#skills-for-single-daws) for the other DAW or look up the [operations needed](references/daw.md). Start it and [set](references/daw.md#set-up-a-project) the audio devices for this project.
4. Move windows only if a display was requested and is available.

## Operate the screen

**Read [screen.md](references/screen.md) directly before the first click, key, drag or window:** [take over the screen](references/screen.md#take-over-the-screen), [before you type or press](references/screen.md#before-you-type-or-press). Then read what the [skill of the DAW](references/daw.md#skills-for-single-daws) says about its screen.

## Before and after an export

### Turn one track into sound

When the sound can be isolated, [bounce one track](references/daw.md#bounce-one-track) at a time. See whether the DAW skill provides a script. For processing shared across tracks, also check the actual combined result.

1. Save first. A muted track can give no sound: unmute it while you measure.
2. **Know what the sound already holds.** When it holds the fader of its track but not the level of the output, note the fader before you measure and add the result to it, and add the dB of the output before you compare it with a file from the whole project. If you forget it, no error appears. **When it lacks fader or pan,** add them with `mix_parts.py` before you compare; moving the fader would not change the number. For sound that you keep for the finished file, take the kind of [export](references/daw.md#export-the-parts) that holds them.
3. **Do not choose the file by its name alone.** When an older one is still there, the new one can get another name, and you measure the old sound again. Look at the time of the file.
4. When the sound took the place of the notes, copy it, then undo. Do not save before that. Then look at the knobs of the instrument, not only at the name of its setting, load the right [setting](references/tone.md#keep-the-settings-of-an-accepted-sound) again if needed, and save.
5. Identify any temporary copy after restoring the track. Follow [the cleanup rules](#keep-the-work-folder-small).
6. For several tracks, verify the first one step by step. Check the target and result for each operation. Do not continue if the selection or focus changes unexpectedly.

### Before

1. If sampler tracks are in use, [verify their levels](references/tone.md#short-sounds-in-a-sampler) (item 8). Clear solo and then [verify mute states](references/screen.md#read-solo-and-mute-of-all-tracks) with the available screen access or the user. Exclude the original, stems, click and unused tracks. Include guides only when intended. Check every required part.
2. Read folder, file name and file type. After a restart the DAW can be back at its first values. An old version number overwrites a file.
3. Export only changed parts for routine corrections. Keep accepted files intact. For a [real key change](references/key.md#when-the-key-really-changes) export a complete new set under a new version. Check the selected version of every part before combining files.
4. Read how many tracks or regions are selected, and compare with the number of your parts.
5. Use a separate destination for the new version. If using the file watcher, start it before you press the export button.

   ```bash
   python3 scripts/wait_exports.py exports/parts bass chord kick snare
   ```

### Try a correction before you export

For a simple gain change, try `volume` in FFmpeg and measure before setting it in the DAW. An equalizer on a single track can be [tried in the same way](references/tune.md#equalizer). For velocity-dependent sounds, a filter inside an instrument, a compressor or a limiter, test the actual instrument or mix.

### After

Use this table to build the [check list](references/export.md#write-a-check-list). During corrections, [check affected results](references/export.md#scope-of-a-check-run). For a finished version include every applicable check, including those for earlier parts. Do not schedule drum checks for a song without drums. Keep gaps in required checks visible even when no script can run.

```bash
python3 scripts/run_checks.py /path/to/project/checks.txt
```

| No. | Question | Script |
|---|---|---|
| 1 | Is the original in it? | `check_original.py`; `rebuild_blind.py`, `same_sound.py` |
| 2 | Silent parts, extra sound, forgotten parts | `check_export.py` |
| 3 | [Does every expected note sound in the right place?](references/export.md#check-every-midi-note-against-audio) | `check_notes.py`, for drums `check_hits.py`, inspect uncovered notes separately |
| 4 | Mistakes in the notes themselves | `only_one_sounds.py`, with or without repeats; outside 4/4 or with a changing tempo [search in another way](references/export.md#search-passages-that-do-not-repeat) |
| 5 | What the original plays and the notes do not have | `check_notes.py` with `--song` and `--mix`; for bars that come fewer than three times, outside 4/4 or with a changing tempo, search in the other way of 4 |
| 6 | Settings of instruments and effects | no script: [in their windows](references/tone.md#keep-the-settings-of-an-accepted-sound) |
| 7 | Same as the accepted trial | `same_as_trial.py`, `same_hits.py` |
| 8 | Level of the whole song in bands, and each part at its own pitches | `mix_parts.py`, then `band_levels.py`; `part_levels.py`; note by note, only [after the user wants it corrected](references/tune.md), `note_balance.py`; after a correction `got_worse.py`, `eq_curve.py` |
| 9 | Width | `band_levels.py --side --low`, `note_sides.py`, `hit_width.py` |
| 10 | Kick and snare: strength, first moment, decay | `hit_balance.py`, `attack_shape.py`, `hit_start.py` in the whole mix, `hit_decay.py` |
| 11 | Length of the notes | `note_times.py`, `note_ends.py` |
| 12 | Is the voice hidden more than in the original? Is there room for one? | `voice_overlap.py`, `voice_room.py` |

Do not tell the user that the sound is good because no check failed. The checks count mistakes.

## Keep the work folder small

A folder for work grows by gigabytes when every export leaves copies. Nobody notices until the disk is full.

1. Measure WAV and FLAC directly. Avoid redundant copies. Protect a way back before changes. Keep files needed for listening, evidence or delivery until their purpose is served.
2. Check space for the planned exports and backups on each destination. On macOS, `check_space.py` warns below 20 GB free or above 10 GB per folder by default. Set `--min-free` and `--max-folder` in GB for this job. Elsewhere check available space locally. Resolve storage warnings before more writes. Keep storage separate from the audio checks.

   ```bash
   python3 scripts/check_space.py /path/to/project /path/to/backups --min-free 20 --max-folder 10
   ```

3. **Use FLAC for accepted parts when its precision is sufficient.** The script compares the decoded WAV and FLAC samples at 24-bit precision. A match at that precision does not guarantee that all the detail of a higher-precision WAV survives. Keep the WAV if you need that precision.

   ```bash
   python3 scripts/to_flac.py parts/bass.wav parts/chord.wav
   ```

   Keep the source WAV separately until the converted file and the updated check list have been verified. A path change can require a new [review](references/export.md#write-a-check-list). Mark which file is in use. If conversion fails or would sacrifice needed precision, keep the WAV. Never lower an approved file just to convert it. Keep the MIDI of an accepted part beside its sound: programs that write the MIDI change, and the sound alone does not bring those notes back.
4. **Identify disposable trials separately.** Ask before you delete accepted versions, trials without an answer, finished files that the user got, exports of earlier versions, copies that are the way back, and anything that you did not make. Where available, estimate space with `frees` in the output of `check_space.py`: a copy made with `cp -c` shares its contents and frees nothing. `link` means that only the link goes. Keep settings, scripts, measured values and the reason why something was not used. Before you delete, see that no document, script, check list or DAW project points to the file; sound inside a project is [taken out of its list first](references/daw.md#remove-unused-sound). Then tell what was deleted and how much space it gave.
5. **Offer to tidy after stage 4 or 5 if new unused material has accumulated.** Show the list of what would be deleted, together with order, colours, icons, names and folders of the tracks. Delete nothing before the answer ([how](references/daw.md#tidy-the-project)).

## Keep the notes of the project up to date

After a decision, correction or handover, update the current version, accepted differences, outstanding checks, dependencies and next action in the project notes. Correct stale instructions there. Keep a lesson for other songs only if you can explain when it applies, why it helps, how to check it and when it fails. Leave personal preferences, permissions, values and accepted exceptions with the song.
