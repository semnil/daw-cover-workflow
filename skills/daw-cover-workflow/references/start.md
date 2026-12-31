# Begin a song

Read this for the project, the tempo, the sections and the first separation. How the DAW does it is in [What the DAW has to do](daw.md). Some steps touch the screen: read [Screen](screen.md) before the first click.

## Set up

1. Use a local file confirmed for this purpose, for example a purchased recording. Check [stage 1](../SKILL.md#stages-of-a-song) first. If the material or the user's confirmation is missing, pause dependent work. Do not record a streaming service.
2. Start with [timing and sections](#tempo-and-sections). Use the local files directly where possible. If analysis needs a DAW, use a permitted one in a separate working copy. Keep the results for the [production choice](#choose-the-production-daw) without committing to that DAW.
3. Distinguish the source key from the singer's target key. Mark any temporary choice in the notes. Do not share a project containing the original or separated audio.

## Tempo and sections

1. Check metre and tempo across the song, including transitions. For a steady passage use widely spaced beats (`BPM = 60 × number of beats ÷ seconds between them`). Check that the result still fits elsewhere. Outside 4/4 with a constant tempo, mark beat-based checks unavailable. You can still check elapsed times, listen to boundaries and compare files independently of the beat grid. State the limits of that coverage.
2. Measure and record where bar 1 starts in each file. In a DAW, apply the timing and [shift the start](daw.md#shift-the-start) of each reference to the bar line. Leave the guide and your own parts in place. Check alignment again after every import or split.
3. List the sections with their first and last bar. Look for the bars in which drums, bass, voice or chords begin or stop. Where the level tells nothing, look for the bar in which the melody changes and for the length after which the bass repeats.
4. Let the user hear the borders with context on each side. Check the entrances and the pulse against the metronome through the end, including passages without drums. Revisit timing if the click drifts. Do not claim full coverage from a short trial.

## Choose the production DAW

After analysis, summarize what the project needs. If the request ends with analysis, stop there. **Before setting up production or making even a short guide or backing trial**, settle the choice for this project. Apply this step when starting partway through as well.

1. Check the user's instructions and project notes for an explicit choice. An open app, an installed skill or a tool used for analysis alone does not settle it.
2. Check the selected DAW first. If the choice is open, compare [available, permitted tools](#available-tools). Match the needs found in analysis to the relevant operations, such as timing changes, editing, included sounds and the required exports. Check the [DAW skill or manual](daw.md) for support and limitations.
3. Keep a choice that still works without asking again. Otherwise explain the differences that matter, recommend a fit and let the user choose. With one suitable option, ask whether to use it. With none, explain what is missing. Hold production until the choice is settled.
4. Record the chosen DAW and version in the project notes. For an existing production project, check the saved version before continuing. For a [change during production](../SKILL.md#change-the-daw), protect the existing work first.
5. For a new project, [set it up](daw.md#set-up-a-project) with the agreed sample rate and audio devices or use a [template](daw.md#make-a-template). Save it under its own name. If needed, [import the reference](daw.md#put-notes-or-sound-in) for local comparison only. Apply the recorded timing and check alignment through the end before the trial.

## Split a song

1. Choose the parts you need to hear separately. Use [local separation](daw.md#split-a-song) only after confirming that the audio stays on this computer. If this cannot be established, leave that tool unused. Compare with the unsplit original where possible and record any remaining gaps. Mute reference tracks outside comparisons.
2. Record the start of each stem and check it against the original as in [Tempo and sections](#tempo-and-sections).
3. Split drums further only if separate kit pieces help and the tool supports it. Check alignment again.
4. If using a separated voice, [check for gaps](melody.md#measure-gaps-in-the-separated-voice) before trusting it.

## Available tools

Before suggesting a different tool, identify the missing capability and check what the user can and wants to use. Limit the search to relevant tools. Use the platform's own inventory where available. The commands below are examples for a Mac only.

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
