# Begin a song

Read this for the project, the tempo, the sections and the first separation. How the DAW does it is in [What the DAW has to do](daw.md). Some steps touch the screen: read [Screen](screen.md) before the first click.

## Choose the project folder

**Before work starts, ask the user where to keep this project and wait for their choice.** Reuse an explicit choice for this project only after checking it again. A launch folder, the source file's location, a DAW default or a recent folder is not consent. This comes before analysis, notes, trials, templates and opening or creating a DAW project.

1. Show the full proposed folder, including any name the DAW will append. Use a persistent location the user can reopen. Reject temporary or automatically cleared storage, even for the first trial. Never fall back to a temporary folder when access fails.
2. Check the user's choice from the common skill folder. Use absolute paths. Only the last folder may be new. The check resolves links and tests access without creating the project. It rejects known temporary locations such as `/tmp`, `/var/tmp` and the folders named by `TMPDIR`, `TMP` and `TEMP`. It cannot detect every cleanup policy or grant the DAW access.

   ```bash
   python3 scripts/check_project_folder.py "/path/to/chosen project"
   ```

3. Continue only on exit 0 and a confirmed persistent location. If a link points somewhere unexpected, show the resolved path and ask again. Record the resolved path. Keep analysis files, trials, the session and the work needed to resume under the chosen folder. If the DAW creates the session folder itself, agree on its full path inside the project and check that path separately. Scripts may use temporary storage internally for disposable data.
4. Before confirming a create or save dialog, compare the full destination with the agreed path. After saving, read the actual project folder independently from the DAW or the saved project on disk. Compare it with the recorded resolved path **before importing or editing**. Do the same on resuming, changing DAWs or saving a copy to work in. Check a new destination with the user first.

   ```bash
   python3 scripts/check_project_folder.py "/path/to/recorded project" --actual "/path/read/from/disk"
   ```

5. If either check fails or the actual path is unknown, stop project work. Show the user what was expected and what was found. For existing work in a temporary location, keep it open and intact. Ask for a permanent destination and permission to save a complete copy with its media. Verify the copy's path and references before continuing. Leave the original in place.

## Set up

Check the [project folder](#choose-the-project-folder) first.

1. Use a local file confirmed for this purpose, for example a purchased recording. Check [stage 1](../SKILL.md#stages-of-a-song) first. If the material or the user's confirmation is missing, pause dependent work. Do not record a streaming service.
2. [Choose the project sample rate](#choose-the-project-sample-rate) before any project creation, conversion, import or separation. This includes a DAW session used only for analysis.
3. Start with [timing and sections](#tempo-and-sections). Use the local files directly where possible. If analysis needs a DAW, use a compatible session already prepared for this project when available. Create a working session in the chosen folder only when needed. Protect existing work. Leave the [production choice](#choose-the-production-daw) open.
4. Distinguish the source key from the singer's target key. Mark any temporary choice in the notes. Do not share a project containing the original or separated audio.

## Choose the project sample rate

Use 48 kHz (48,000 samples per second) by default for a new project. First measure the selected local source, keeping the original unchanged.

```bash
ffprobe -v error -select_streams a -show_entries stream=sample_rate -of csv=p=0 "/path/to/source"
```

- If the rate is missing or ambiguous, identify the correct audio stream and verify its rate before proceeding. Do not infer it from a project, an audio device or a file name.
- At 48 kHz, use the source without resampling and set the project to 48 kHz.
- At any other rate, report the measured value and ask the user to choose **before creating a project, converting, importing or separating any audio**. Wait for the answer unless the user already chose for this source.
  - **Use 48 kHz.** Keep the original and [convert a separate copy](#use-the-daw-for-conversion) in the chosen folder.
  - **Keep the source rate.** Set the project to the measured rate and use the original without resampling.

Record the source rate and the decision. Before creating a session, check that the DAW and audio device support the chosen rate. Verify the actual project rate before import, including when using a template. Never change the rate of existing work without approval.

### Use the DAW for conversion

Only convert after the user chooses a converted copy. First look for a verified copy made from this exact source with the agreed settings. Reuse it if it still matches. **Use the DAW's built-in conversion when it can do the job.** Check the [DAW skill or manual](daw.md#set-up-a-project) first. If conversion requires a session, use an existing compatible session for this project when possible. Use the agreed rate and [verify the saved location](#choose-the-project-folder) before import. Keep the session available for analysis and possible production. A DAW used for this step does not decide the [production choice](#choose-the-production-daw).

When importing creates a distinct converted file and leaves the original intact, use that file directly. Otherwise protect the original by converting a separate copy. If support is uncertain, check it before proceeding. Use an external converter only when the built-in function cannot meet these conditions. Explain the limitation first.

### Keep 24 bits

**Work with 24-bit sound inside the project, even when the source has 16 bits.** Resampling and level changes make fractions that 16 bits cannot hold. Some DAWs write a 16-bit copy when they import a compressed file, without a message, and a project set to 24 bits does not have to prevent it. So import a 24-bit WAV copy instead of the compressed file.

1. Make the copy in the chosen folder. The original stays as it is.

   ```bash
   ffmpeg -i source.flac -map 0:a:0 -c:a pcm_s24le working-24bit.wav
   ```

2. Compare both. The two sums have to be equal.

   ```bash
   ffmpeg -v error -i source.flac -map 0:a:0 -c:a pcm_s24le -f md5 -
   ffmpeg -v error -i working-24bit.wav -map 0:a:0 -c:a pcm_s24le -f md5 -
   ```

   A source with more than 24 bits is cut to 24 on both sides, so equal sums say nothing about the rest. Keep such a source.
3. Import the copy. At a question about the rate, take the [agreed one](#choose-the-project-sample-rate).
4. [Measure the file that the project really uses](#verify-the-working-file). Delete the copy only when the sound is inside the project and passed.

Do the same for accepted parts and recorded voices that are kept in a compressed form.

### Verify the working file

Before analysis or separation, identify the actual file in use. One verification covers both steps while that same file and its settings remain unchanged. For a converted copy, run the same `ffprobe` check on that file and confirm the original is intact. A project setting or a conversion prompt alone cannot establish the file's rate. For unchanged audio, use the measurement of the same source. Record the working path, measured rate, bits and conversion method if used.

```bash
ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate,bits_per_sample,bits_per_raw_sample,duration -of default=noprint_wrappers=1 "/path/to/file/in/the/project"
```

It has to show the agreed rate, at least 24 bits and the duration of the source. For FLAC, `bits_per_sample` shows 0: read `bits_per_raw_sample`. A file with 16 bits goes back to [Keep 24 bits](#keep-24-bits).

For later analysis and separation, references to the original mean this verified working file. Keep the untouched source separately. Stop if the rate cannot be verified or differs from the decision. Recheck the working file when it changes or when resuming.

## Tempo and sections

1. Check metre and tempo across the song, including transitions. [Measure in two ways and compare](#measure-the-tempo-in-two-ways). Outside 4/4 with a constant tempo, mark beat-based checks unavailable. You can still check elapsed times, listen to boundaries and compare files independently of the beat grid. State the limits of that coverage.
2. Record the earliest intended sound (including a pickup before the first downbeat) and the musical downbeat separately. Choose a shared origin at or before that sound. Allow enough whole bars of lead-in to put the downbeat on the grid. Record its bar, the origin time in each file and the offset between them. Project bar 1 is this origin. [Shift the start](daw.md#shift-the-start) of the references accordingly. Trim only verified silence on a copy. When there is no room, add lead-in to all parts together. Check the first sound, downbeat and end of the original, stems, MIDI and exports after import or separation.
3. List the sections with their first and last bar. Look for the bars in which drums, bass, voice or chords begin or stop. Where the level tells nothing, look for the bar in which the melody changes and for the length after which the bass repeats.
4. Let the user hear the borders with context on each side. Check the entrances and the pulse against the metronome through the end, including passages without drums. Revisit timing if the click drifts. Do not claim full coverage from a short trial. Then deal with [beats that stay undecided](#when-a-beat-stays-undecided).

### Measure the tempo in two ways

**Let the DAW analyse the tempo, measure it from the file as well, and compare the two.** Either can be wrong without a message. In one song the analysis of the DAW was half a beat off in the last three bars.

A DAW used for this analysis does not settle the [production choice](#choose-the-production-daw). Measure from the file alone only if no DAW at hand has such an analysis, its screen may not be used, or the user wants no DAW opened before the choice. Say so, write it into the notes, and compare as soon as a DAW with an analysis is in use, before the first trial.

1. Let the [DAW analyse](daw.md#set-up-a-project) the [working file](#verify-the-working-file) on a saved copy of the project. Read the metre too. Write down the second of each beat.
2. Measure from the file **without looking at that result,** or the same mistake is made twice.
   - Find the attacks across the whole song. For a steady passage use widely spaced beats (`BPM = 60 × number of beats ÷ seconds between them`). Places where the attacks leave that tempo are candidates for a change.
   - Where the tempo changes, fit every single beat to an attack.
   - Keep a table with bar, beat and second for each beat.
   - **Try the program on a sound of your own first,** whose tempo and metre you know, with a passage that slows down.
3. Compare every beat, and each group of about eight bars. Look at beats that differ by more than 20 ms. Treat more than 50 ms as wrong in one of the two. These starting limits come from one song. **Do not trust the average:** nearly all beats can agree while the end has drifted. Compare bar 1 by itself too, since a shift of the whole does not show in the differences between beats.
4. Take the position that is nearer to the attack. A beat without a clear sound gets its place from its neighbours: mark it as such. Before you leave it undecided, measure the attacks in the low, middle and high range separately. One of them can have a clear start.
5. Correct the project where it is wrong. Give each steady passage one tempo, because an analysis by beats moves a little at every beat. Compare again after that.

With another metre than 4/4 or with a changing tempo, scripts with `--bpm` do not apply as they are, and a wrong bar gives no error. Search for missing notes [in another way](export.md#search-passages-that-do-not-repeat).

### Measure what hides the voice in another metre

[`part_levels.py` and `voice_overlap.py`](mix.md#check-that-no-part-hides-the-voice) need bars of one length in seconds, not four beats. So do [`note_balance.py`](tune.md#strength-note-by-note) and [`got_worse.py`](tune.md#places-that-got-worse): steps 1 and 2 are for them too. This way was tried with one song in 3/4 that slows down six times.

1. Take the length in seconds of a bar in the steady passages. `--bpm` is 240 divided by it: 133.3333 for a bar of 1.8 seconds.
2. Write a second MIDI file for `part_levels.py`. Put each note at its second, counted from bar 1, divided by a quarter of that length, and do the same with its duration. Write one tempo and no other changes. Never import this file into the project.
3. Run `voice_overlap.py` once, with one `--bars` for each section with a voice, such as `--bars 37-44@0.95`. After the `@` of a section write by how many seconds it begins later than in a steady tempo: the second at which it begins counted from bar 1, minus (number of its first bar - 1) times the length of a bar. The printed numbers are then those of the song. Without it, later sections were off by a whole bar. Divide a section in which the tempo changes much.
4. Do not give each section a run of its own. Each run brings your mix to the loudness of the original, so a section that is too loud as a whole is no longer found. One section was raised by 6 dB: in one run for all sections seven of its eight bars were listed, in its own run none.
5. Test it with known answers. With the original without its voice in place of your mix, `voice_overlap.py` shows no difference at all. With one part raised by 6 dB, in the mix and in its own file, `part_levels.py` lists that part only.

### When a beat stays undecided

This is a beat at which the two results differ and no attack decides.

1. Choose one more local tool that could place this beat. Check that it is installed and whether it needs the screen. If there is none, say so in step 3 and go on with step 5.
2. Let the user hear the original with the metronome from beginning to end. Do not say that beats are undecided ([why](../SKILL.md#the-request-and-the-answer)).
3. **Right after the answer, even if it is "fine", tell which bars and beats are undecided, how far the two results are apart and why measuring did not decide. Ask whether to check with another tool.** Name the tool, whether it needs the screen and how long it takes, or that the time is unknown. Say what happens with each answer.
4. **Yes:** measure the 24-bit copy with that tool. The sound does not leave this computer. When two of the three results agree within 20 ms, take that place. Otherwise say that it stayed undecided and go on as with "no".
5. **No:** use the place from the table measured from the file.
6. Correct only these beats, compare once more, and write down how each was decided.

## Choose the production DAW

After analysis, summarize what the project needs. If the request ends with analysis, stop there. **Before setting up production or making even a short guide or backing trial**, settle the choice for this project. Apply this step when starting partway through as well.

1. Check the user's instructions and project notes for an explicit choice. An open app, an installed skill or a tool used for analysis alone does not settle it.
2. Check the selected DAW first. If the choice is open, compare [available, permitted tools](#available-tools). Match the needs found in analysis to the relevant operations, such as timing changes, editing, included sounds and the required exports. Check the [DAW skill or manual](daw.md) for support and limitations.
3. Keep a choice that still works without asking again. Otherwise explain the differences that matter, recommend a fit and let the user choose. With one suitable option, ask whether to use it. With none, explain what is missing. Hold production until the choice is settled.
4. Record the chosen DAW and version in the project notes. For an existing production project, check the saved version before continuing. For a [change during production](../SKILL.md#change-the-daw), protect the existing work first.
5. When the chosen DAW and session match, continue in the verified session. Keep existing imports, timing and section markers. Otherwise [set up a project](daw.md#set-up-a-project) with the agreed sample rate and devices or use a [template](daw.md#make-a-template). Save and [verify the actual folder](#choose-the-project-folder). Carry over compatible files and analysis results. A change of DAW alone does not require fresh analysis.
6. [Import the reference](daw.md#put-notes-or-sound-in) only if needed and missing. Use the recorded timing and check alignment through the end after any transfer or change. Before the trial, resolve gaps that affect it.

If the stems are ready and production is in scope, [continue to a playable draft](../SKILL.md#from-stems-to-a-playable-draft) in this session. Reuse the existing separation.

## Split a song

Confirm the [project sample rate](#choose-the-project-sample-rate) and [verify the working file](#verify-the-working-file) first.

1. Identify all the parts needed for the planned checks. Reuse matching stems with verified coverage. Record what is missing or lost in separation. For missing material only, group compatible requests in one pass where possible. Use [local separation](daw.md#split-a-song) only after confirming that the audio stays on this computer. If this cannot be established, leave that tool unused. Compare with the unsplit original where possible and record any remaining gaps. Mute reference tracks outside comparisons. If a tool returns a fixed set, use that single pass for all relevant parts.
2. For new stems, record each start and check alignment as in [Tempo and sections](#tempo-and-sections). If a sound crosses stems or an attack is missing, [compare the stems and their sum](chords.md#trace-a-chord-across-stems) with the same passage of the original before choosing another separation.
3. **Split the drums into kit pieces in this first pass too** (kick, snare, hi-hat and so on) when the tool can. This saves a second split and its alignment. Find out [whether the undivided drum stem stays](daw.md#split-a-song). If it does not, play the pieces together into one file and use that as the drum stem in the checks. Compare it with the original, because a hit can get lost in every split. If the tool cannot do it in the same pass, split the drum stem once more, only for detail that the checks need. Check alignment again.
4. If using a separated voice, [check for gaps](melody.md#measure-gaps-in-the-separated-voice) before trusting it.

For production, [continue from stems to a playable draft](../SKILL.md#from-stems-to-a-playable-draft) without waiting for another instruction. If separation was part of analysis, finish the analysis and [settle the production DAW](#choose-the-production-daw) first. Stop at the requested output for separation-only or analysis-only work.

## Available tools

Before suggesting a different tool, identify the missing capability and check what the user can and wants to use. Limit the search to relevant tools. Use the project's current inventory or the platform's own list where available. Repeat the search only for missing or outdated details. The commands below are examples for a Mac only.

1. Read the list of equipment and software that the user keeps, if there is one. A program can be installed without a licence, so the lists below do not decide.
2. List what is installed, and the [sounds of the DAW](daw.md#list-the-sounds-there-are). For example, on a Mac:

   ```bash
   ls /Applications /Library/Audio/Plug-Ins/Components /Library/Audio/Plug-Ins/VST3 /Volumes
   ```

3. List the instruments without opening them. On a Mac, for those in the Audio Units format (a DAW that loads only VST3 shows its own list):

   ```bash
   auval -l 2>/dev/null | grep '^aumu'
   ```

   Do not use `auval -a` or `auval -s aumu`: they open each instrument, take long, and can bring up error windows of software that the user does not even use.
4. On a Mac with iCloud, check for files stored only in the cloud before reading large files. Name and size are visible, but reading starts a download of gigabytes.

   ```bash
   find ~/Documents -flags +dataless -size +100M
   ```

5. Compare with the need for this part. Show the user what does not fit too, with the reason.
6. Order the ideas: what is there, what is free, what costs money. Give the terms of use and what is not checked yet for each. Read the terms before you use anything ([instruments](tone.md#choose-another-instrument), item 2).
