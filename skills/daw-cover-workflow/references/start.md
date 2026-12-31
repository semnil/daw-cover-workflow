# Begin a song

Read this for the project, the tempo, the sections and the first separation. How the DAW does it is in [What the DAW has to do](daw.md). Some steps touch the screen: read [Screen](screen.md) before the first click.

## Set up

1. Use a local file confirmed for this purpose, for example a purchased recording. Check [stage 1](../SKILL.md#stages-of-a-song) first. If the material or the user's confirmation is missing, pause dependent work. Do not record a streaming service.
2. [Set up a project](daw.md#set-up-a-project) with the sample rate and the audio devices from the notes of the project, or begin with a [template](daw.md#make-a-template). Save it under its name at once.
3. [Put the original in](daw.md#put-notes-or-sound-in). Distinguish its key from the singer's target key. Mark any temporary choice in the notes.

The project now holds the original. Do not give the project to anybody.

## Tempo and sections

1. Check metre and tempo across the song, including transitions. For a steady passage use widely spaced beats (`BPM = 60 × number of beats ÷ seconds between them`). Check that the result still fits elsewhere. Set the project's timing. Outside 4/4 with a constant tempo, mark beat-based checks unavailable. You can still check elapsed times, listen to boundaries and compare files independently of the beat grid. State the limits of that coverage.
2. Bring bar 1 of the original to the bar line. Measure the empty time before the first strong beat, and [shift the start](daw.md#shift-the-start) of the original and its stems by that time.
3. Do not shift the guide and the parts of your own.
4. Do it again whenever you import or split the original again. If you forget it, your parts play early by that time.
5. List the sections with their first and last bar. Look for the bars in which drums, bass, voice or chords begin or stop. Where the level tells nothing, look for the bar in which the melody changes and for the length after which the bass repeats.
6. Let the user hear the borders with context on each side. Check the entrances and the pulse against the metronome through the end, including passages without drums. Revisit timing if the click drifts. Do not claim full coverage from a short trial.

## Split a song

1. Choose the parts you need to hear separately. Use [local separation](daw.md#split-a-song) only after confirming that the audio stays on this computer. If this cannot be established, leave that tool unused. Compare with the unsplit original where possible and record any remaining gaps. Mute reference tracks outside comparisons.
2. Shift the start of the stems like that of the original.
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
