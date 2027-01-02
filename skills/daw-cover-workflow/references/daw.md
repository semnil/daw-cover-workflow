# What the DAW has to do

Read this before operating a DAW for analysis or production. If production is requested, [choose the production DAW](start.md#choose-the-production-daw) after analysis. The other pages name an operation and do not say where it is in the menus, because every DAW puts it elsewhere.

- **The DAW has a skill of its own** ([its name](#skills-for-single-daws)): read it before using that DAW and look up each operation by the same name.
- **It has none:** before using an operation, look it up in the DAW manual in the user's language. Record where to find it, the answers to "Find out" and any fallback. If necessary, try the operation on disposable material and measure. Flag unknown behavior before relying on it.

Contents: Begin: [Set up](#set-up-a-project) · [Shift the start](#shift-the-start) · [Split](#split-a-song) · [Turn sound into notes](#turn-sound-into-notes) · [Put notes or sound in](#put-notes-or-sound-in) · [Save and go back](#save-and-go-back) · Listen: [Copy a track](#copy-a-track) · [Group tracks](#group-tracks) · [Switch between rows](#switch-between-rows) · [Mark passages for listening](#mark-passages-for-listening) · [Loop a range](#loop-a-range) · [Hide rows](#hide-rows) · Sound out: [Bounce one track](#bounce-one-track) · [Export the parts](#export-the-parts) · [Export the whole song](#export-the-whole-song) · [Export the notes](#export-the-notes) · Level: [Fader and pan](#set-fader-and-pan) · [Fade](#fade-the-whole-song) · [Transpose](#transpose-the-notes) · Clean up: [Remove unused sound](#remove-unused-sound) · [Tidy](#tidy-the-project) · [Template](#make-a-template) · Sounds: [Change an instrument](#change-an-instrument) · [Save a setting](#save-a-setting) · [Library](#load-a-sound-library) · [Short sounds](#play-short-sounds-from-keys) · [Effects](#add-an-effect) · [Delay](#delay-left-and-right) · [What is there](#list-the-sounds-there-are)

| Word | Meaning here | Other names for it |
|---|---|---|
| region | a block of notes or sound on a track | clip, event, part, item |
| row | a track, or a folder of tracks, as one line of the track list | |
| folder | several tracks shown as one row | group, stack |
| output | the last fader, through which the whole song goes | master, main |
| bounce | make sound out of a track inside the DAW | render, freeze |
| setting | the values of all knobs of an instrument or effect, saved under a name | preset |
| patch | a setting that came with the DAW or an instrument | preset |

## Begin

### Set up a project

- **Before creating or opening a project:** [confirm the project folder](start.md#choose-the-project-folder). Find out whether the DAW adds a folder of its own and where to read the saved location.
- **For:** the grid of bars on which everything is compared.
- **Find out:** where tempo, metre, key, sample rate, audio input and output are set. Where can you verify the [agreed sample rate](start.md#choose-the-project-sample-rate) before import? Can the DAW analyse the tempo of a recording, beat by beat, and where do the metre and the place of each beat appear ([why](start.md#measure-the-tempo-in-two-ways))? Does applying the result move bar 1? If conversion was selected, find the [built-in operation](start.md#use-the-daw-for-conversion) and where the DAW writes the [file to verify](start.md#verify-the-working-file). Stop if a conversion prompt conflicts with the choice.

### Shift the start

- **For:** lining up the original, stems, guides and generated parts at the shared origin. Preserve the pickup and verify the downbeat separately.
- **Find out:** is there a delay for each track or region, and in which unit? Does an export hold it?
- **Without it:** move the region with snapping off or trim verified silence on a copy. If the origin is before the file, place its first sample later on the timeline. Keep the original file and the signed offset for each version.

### Split a song

- **For:** a draft of each part, and something to compare with. Follow the [separation plan](start.md#split-a-song) once and reuse verified results.
- **Find out:** which parts can be had? Can the drums be split into kit pieces in the same pass as the other parts, or only in a second one? Does the undivided drum stem stay? **Does it work on this computer only?** The original must not be sent away.
- **Without it:** consider another permitted local tool. If none is available, work from the unsplit recording and flag checks that need separate tracks.

### Turn sound into notes

- **For:** a first draft of the notes ([when to use it](../SKILL.md#start-with-the-converter-of-the-daw)). For production, [continue through instrument assignment and saving](../SKILL.md#from-stems-to-a-playable-draft).
- **Find out:** is there one for a single line (voice, bass), one for drums, and one for chords (names only, or notes)? Where do the notes go?
- **Without it:** check [available alternatives](start.md#available-tools) or work by ear. Use `pitch_table.py` or `check_hits.py` only where their repeat and timing requirements hold.

### Put notes or sound in

- **For:** notes that were corrected in a MIDI file, candidates for a sound, the original.
- **Find out:** where does a dropped file land? Does the DAW ask about the tempo of the file (keep that of the project)? On which instrument do the notes end up? Is a sound copied into the project, or only linked? How many bits has the copy, also for a compressed file ([keep 24](start.md#keep-24-bits))?
- **Check:** preserve the silence before the first note. Read where regions begin and compare the exported notes with the input (`same_midi.py`). If the DAW drops leading silence, a silent event at bar 1 on each track (controller 3, value 0) is one workaround. Use it only after checking that the instrument ignores it and the round trip preserves timing.

### Save and go back

- **For:** a way back before every larger change.
- **Find out:** is the project a file or a folder, and are its sounds inside? How do you see that it was saved? Does the DAW keep earlier saves, and with the sounds? What is missing in the undo list? A fader may be.
- **Without it:** a copy of the whole project, sounds included, before every larger change.

## Listen

### Copy a track

- **For:** another sound for the same notes, next to the old one. For [short and sustained parts](chords.md#check-extra-notes-in-a-mixed-stem), verify independent instruments and outputs before changing settings. Check that copied notes do not play twice.
- **Find out:** with its notes and without them. Does the copy hold instrument, effects, fader and pan? How is the new name confirmed?

### Group tracks

- **For:** keeping the separated stems together in the [draft](../SKILL.md#set-up-the-draft-for-listening), apart from the visible full mix and generated performance, or switching several tracks together in a comparison.
- **Find out:** does a folder change where its tracks send their sound? Take the kind that does not: a fader or an effect of the folder would change the sound without anything to see on the track. If there is only the other kind, leave its fader at 0 without effects, and measure once that the sound stays the same. Can a folder be taken apart without losing the tracks? For a [mix](master.md#use-one-project-for-the-voice-and-the-backing) the other kind is needed, which sends its tracks through one bus: does the DAW have it, and can one lie inside another? How is a track switched off so that its instrument uses no computing?
- **Without it:** keep references and generated tracks in separate, clearly labelled blocks. Keep each guide editable and independently switchable. A bounce can stand in for a group during a comparison only.

### Switch between rows

- **For the [draft](../SKILL.md#set-up-the-draft-for-listening):** as for candidate rows and a guide alone, test the switch before listening with monitoring silenced safely. Include the [loudness and peak checks](mix.md#match-playback-loudness) at normal output level. Silence only the monitoring path downstream of the measurement or measure equivalent local renders. Record the playback position, loop, levels and guide state. Confirm that the same passage lines up in both versions. Inspect [mute and solo](screen.md#read-solo-and-mute-of-all-tracks) on the individual tracks and their parents, including hidden rows. Check region mutes, linked controls, sends and returns that can bypass solo. Preserve solo behavior. Restore monitoring, solos and levels with playback stopped.
- **Verify three states at the same position:** generated backing and guide with the reference silent, original full mix alone with the entire performance silent, then backing and guide again with the original track muted and no solos. When the guide starts muted, it must stay silent and return muted. Play the same passage in each state. Check the signal reaching the output before the monitoring mute, including effects. Let tails clear and check for leakage in both directions. The stems must stay silent throughout.
- **If solo leaks or changes the wrong tracks:** stop, clear solos and mute the outgoing version before enabling the other. Check both directions at the same position with the actual controls. Use only a verified switch. If either version leaks, stays silent or fails to restore, keep the reference muted, fix the cause and retest. If unresolved, mark the draft incomplete.
- **For:** every [listening comparison](../SKILL.md#prepare-a-listening-comparison): the user changes between the original, the present sound and the new sound while the song plays.
- **Find out:** which key or click sets solo on one row and takes it off all others, and which one leaves the others as they are? Both are needed: the first to change between rows, the second for a guide over the song. How does the user see which row plays? Does a muted row play when it gets solo, and is it muted again afterwards? Do hidden rows play?
- **Try it yourself** with monitoring silenced in a way that preserves solo states. Play, switch in turns and stop before you hand over.
- **Without it:** one row at a time with mute.

### Mark passages for listening

- **For:** jumping directly to every [remaining candidate](../SKILL.md#identify-passages-to-revisit) in the provisional draft. Keep the review markers separate from existing markers. First record the current marker names, positions and lengths, playback position, loop state and ranges for playback and export.
- **Find out:** how to create, name and revisit markers without moving existing material or changing those ranges. Identify the review group by draft. Reuse a matching group and fill only gaps. If any entries conflict or are obsolete, leave that group intact and use a new one for the current list. Place markers with playback stopped and check the actual positions for snapping or rounding.
- **After saving:** use the same presentation save as the draft. With playback stopped, match the saved review group to the current list in both directions. Check names, positions and every jump, then verify the original markers and ranges and restore the playback position. Use the DAW's saved version and, when safe and permitted, reopen it to check persistence. Report which checks ran. Explain how to find both groups.
- **Without it:** use another verified way to jump directly to each location. If navigation, preservation or saved state cannot be verified, keep the exact positions in the report and mark the draft incomplete. Never replace a user's marker to make room.

### Loop a range

- **For:** hearing the same bars again and again.
- **Find out:** how the first and the last bar are set, and how to see that the loop is on.

### Hide rows

- **For:** keeping muted stems out of the way in the [draft](../SKILL.md#set-up-the-draft-for-listening) while the original full mix stays visible, or showing just the rows of a comparison.
- **Find out:** how to bring all of them back. Does hiding mute?
- **Without it:** collapse the muted stem group or move it below the working tracks. Keep the full mix and guide controls in view.

## Sound out

### Bounce one track

- **For:** measuring your own sound, and keeping the sound of a part that passed. [Plan the capture](finish.md#use-the-accepted-sound-itself) before listening and reuse the approved file.
- **Find out:** **are fader, pan and effects in it? Is the level of the output in it? Is the sound of a send in it, such as a reverb on a bus?** Reuse verified settings for the same route. For unknown controls only, test separately on a copy: bounce, change only the fader of the track by −6 dB, bounce again, and compare the levels (`max_volume` of `volumedetect` in FFmpeg). Then the same with the pan, an effect, and the fader of the output. Does the file begin at bar 1, or where the notes begin (then it needs `@`)? Is the end of an echo cut off? Where does the file go, and what is it called when one of that name is there already? Does the sound take the place of the notes, so that you have to undo?
- **Without it:** put solo on the track and [export the whole song](#export-the-whole-song). Then level, effects and fade of the output are in it: leave out `--gain` and `--fade` when you add such parts.

### Export the parts

- **For:** all parts as single files: for the checks, and as stems.
- **Find out:** two kinds are common. An export of regions begins where the region begins and may lack fader and pan. An export of tracks may hold them, and begins where you set the start: choose bar 1. Which one is it? Is the level of the output in it? What are the files called (`wait_exports.py` needs the names)? Is the end of an echo cut off? Is the level changed (normalize: switch it off)?
- **Without it:** bounce the tracks one by one.

### Export the whole song

- **For:** comparing the DAW with the calculated sum.
- **Find out:** file type, bits, sample rate, start and end, normalize. Which of them come back to another value by themselves?
- **Choose:** a lossless format at the required precision (for example 24-bit WAV), the rate of the project, normalize off, from the shared origin at project bar 1 to a bar after the last sound has died away, the same for all files.

### Export the notes

- **For:** checking what is really in the project, and handing over the MIDI.
- **Find out:** are muted tracks in it? Are the names of the tracks in it? Does it hold a [transposition](#transpose-the-notes)?

## Level

### Set fader and pan

- **For:** the level and the side of each part.
- **Find out:** where does the fader end? How does pan affect each side? The numeric knob input of `mix_parts.py` assumes −64 to 63 and a specific curve that lowers only the opposite side. Use it only when the behavior matches.
- **With another kind of pan** (not verified in any DAW): take a recorded sound, no synth, in a file that holds the pan, once in the middle and once turned. `mix_parts.py middle.wav --like turned.wav --out try.wav` prints the dB of both sides; write them as `=LEFT/RIGHT`. Exit status 1 with a rest at many places: the knob moves sound from one side to the other, and no such pair of numbers fits. Then use only sound that already holds its pan.

### Fade the whole song

- **For:** a song that gets softer at its end. The user has to hear it in the DAW.
- **Find out:** can the fader of the output follow a line? Is the fade in an export of the whole song? It is not in parts that do not pass the output.
- **Always:** write its shape down first: the dB at the start, at the end and at three or four places between. Never apply it twice, in the DAW and by calculation.
- **Without it:** the calculated fade, played as a sound on a row of its own.

### Transpose the notes

- **For:** another [key](key.md).
- **Find out:** how to move all regions except the drums at once, and how to see by how much they were moved.
- **Without it:** change the numbers of the notes in the MIDI file and put it in again.

## Clean up

### Remove unused sound

- **For:** space. In many DAWs, a deleted track leaves its sound in the project.
- **Find out:** where does the DAW list the sounds of the project, and does it show which are used?
- **Order:** verify one complete backup and check for shared files before the first removal. Remove approved regions and tracks once. Save and inspect unused entries before removing any. Confirm the saved project no longer needs the files. Delete from disk only with explicit permission and verified paths.

### Tidy the project

- **For:** a project in which others, and you in a month, find their way.
- **When:** follow [the cleanup decision](../SKILL.md#keep-the-work-folder-small). Keep unused tracks muted until the user agrees to the list of changes.
- **How:** save and verify one backup before removal. Reuse it for the same cleanup. Write the list of tracks to keep first: those in the export, the guides, the original for comparisons. Mute alone does not decide. Delete only the approved items, put the same kind of instrument together, then set colours, folders, icons and hidden rows. Check routing and playback state. For verified name-only changes reuse the matching audio. Compare new exports of tracks with changed or uncertain sound paths against the accepted sound (`same_as_trial.py`). Search scripts, check lists and notes for old names.

### Make a template

- **For:** names, order, folders, colours and icons for the next song. Do it when the user asks.
- **How:** work on a copy, never on the song. Nothing of the old song may stay in it: notes, sounds, instruments, effects, levels, undo history, the folder for recordings.
- **Without it:** begin with an empty project and the list of the track names.

## Sounds

### Change an instrument

- **For:** a [sound that fits](tone.md).
- **Find out for each instrument:** how single waves are switched off; where the level of a held note (sustain), the end after the key is up (release), the speed of the start (attack), the filter with its own envelope, the effect of velocity, the range of the pitch bend, the start point of the waves, and detuning are.
- **After loading a patch,** look at the channel for sends and a pan that you did not set, and at the name of the track. Before any export by name, map each role to its actual track, channel and exported name. Check for ambiguous or changed names. [Verify all affected notes in the actual output](export.md#check-every-midi-note-against-audio), including the extremes of the range.

### Save a setting

- **For:** the way back to an accepted sound ([how to use it](tone.md#keep-the-settings-of-an-accepted-sound)).
- **Find out:** which command saves under a new name, and which writes over the old one? Does loading the same name again really load it?
- **Without it:** write down the value of every knob.

### Load a sound library

- **For:** recorded instruments of other makers.
- **Find out:** which keys only switch the way of playing? Which effects are on at first? How do you see that loading has ended?
- **Always:** read the [terms of use](tone.md#choose-another-instrument) first. Do not bounce before loading has ended.

### Play short sounds from keys

- **For:** drums and other single sounds ([steps](tone.md#short-sounds-in-a-sampler)).
- **Find out:** can a sound play to its end although the note is short? How far does the instrument lower soft notes? How can external volume changes be traced and their scope verified?
- **Without it:** put the sounds on an audio track.

### Add an effect

- **For:** an equalizer; an effect that widens only one band; one that inverts one side; for the [finish](master.md) a compressor and a limiter.
- **Find out:** is the effect in each kind of export? Does the ceiling of the limiter only cut the peaks, or does it move the whole sound too? Is a cut of the equalizer as wide as [calculated](tune.md#equalizer)?

### Delay left and right

- **For:** an [echo](effects.md#measure-echoes-left-and-right) that answers left and right in turns.
- **Find out:** can each side have its own input, and can the answer of one side go to the other? Does the knob for the amount make the source softer?
- **Without it:** for a [confirmed delayed copy](chords.md#trace-a-chord-across-stems), use separate returns or offset copies of the rendered source. Keep the original attack once and verify timing, side and level. Do not trigger new notes for the reflections.

### List the sounds there are

- **For:** knowing what is there [before you suggest buying anything](voice.md#before-you-suggest-tools-look-at-what-is-there).
- **Find out:** in which folders the DAW keeps its sounds and patches.

## Skills for single DAWs

What is true of one DAW only stands in a skill of its own: `daw-cover-workflow-for-` and the name of the DAW in small letters, with hyphens. Follow the [lookup steps](../SKILL.md#rebuild-a-reference-song-in-a-daw) when you change DAWs too. It works together with this one and does not replace it. This skill names no DAW, so that no page seems to be made for one of them.

To write such a skill:

- **Headings.** Take the names of this list as `##` headings, all of them, in the same order. They may be spread over several pages. A page may begin with a section of its own, such as a table of the menus. Where the DAW lacks an operation, keep the heading and say what to do instead.
- **Contents.** Write only what this skill cannot know: where the operation is, what the DAW calls it, the answers to "Find out", and what goes wrong without a message. Link here for the purpose and the measuring. Give its screen a page of its own.
- **Plugin.** Make it a plugin that names `daw-cover-workflow` as a dependency. Claude Code installs the two together. For Codex and Grok, give separate install commands for both and check for the common skill at startup.
- **Tried or not.** Name the version, the system and the language of the screen on which it was done, and mark every other step "not verified".
- **Scripts.** Bring one only for what the scripts here cannot do, such as looking into the folder of a project. Read no format that the maker of the DAW does not document. A command that calls a script from here takes the folder of this skill from a variable that it sets itself, not from `..`: the two are installed apart from each other.
