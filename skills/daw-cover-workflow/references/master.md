# Mix and master in the DAW

Read this before you mix (fit level and sound of the parts to each other) or master (finish the whole song), for a song with a voice and for a backing that is given to others without one. Commands start in the folder of the skill. Exit codes and `@BAR1` are explained in [Use the scripts](../SKILL.md#use-the-scripts). Some steps touch the screen: read [Screen](screen.md) before the first click.

A backing without a recorded voice was finished this way in one DAW, with a guide and without. Steps with a recorded voice are not verified.

**Finish inside the DAW, so that a person can make the same sound again and change it later.** Keep the project together with the finished files. Scripts measure and check sums. Do not hand over sound that only a program could make again.

**First finish with the effects that come with the DAW, as far as a complete result.** After that the user can choose a [second finish](#second-finish-with-other-plug-ins) with other plug-ins. A song without a second finish, or a user without other plug-ins, still gets a finished file.

**Consider compressor, equalizer and limiter for each song anew.** Their values come from three things: the project (number and level of the parts, the groups, the forms to be delivered), the original (measured at matched level without its voice), and the answers of the user after listening. Every such value on this page only shows how a command is written. Do not carry one over to another song.

## Settle before you begin

Ask these one at a time, in this order. If the user leaves everything to you in the first, ask no other and follow [Leave everything to the assistant](#leave-everything-to-the-assistant).

| Question | Choices | Suggest |
|---|---|---|
| How to go on | decide along the way, or leave everything to the assistant once | along the way, because what a user picks by ear is often not what measurements suggest. Leave everything when there is no time to listen, or to hear a complete form first |
| Correct parts and mix in [one project or in two](#one-project-or-two) | one, two | one |
| Is there a version with a recorded voice, or will there be one | yes, no or not decided | nothing: this is a fact |
| If so, when to finish the backing for others | before the recording, or after the version with the voice was accepted | before, unless the recording is near |

A backing finished before the recording is ready early. If it is changed later to fit the voice, the one that was handed out differs a little. Ask at that time whether to replace it.

### Leave everything to the assistant

You decide every step without questions or comparisons on the way and hand over the result at the end. "Once" means that the user listens then and names what to change. This way is not verified.

Before you begin, ask in one message what must not be touched and what is wished for ("nothing" is an answer), and for the permissions that would stop the work, such as a place for the backup and the time in which the computer is left alone. The [notice before taking the screen](screen.md#take-over-the-screen) is still given each time.

| Question along the way | Decide instead |
|---|---|
| one project or two | one |
| where to keep the original for comparison | in a separate project |
| level of a backing for others | the loudest form whose line `+0` of [`voice_room.py`](#leave-room-in-a-backing-that-others-sing-to) never reaches 0 dB |
| which groups get a compressor | try drums and chords in the [usual order](#decide-the-processing-of-a-group-by-ear). Keep what stays inside the limits. None on the other groups or on the whole backing |
| a recorded voice | level as in the original relative to the backing. In single bars that are still hidden, raise the voice by 1 dB, then 2 dB. Leave the rest, tell it after the answer and [ask whether to correct it](../SKILL.md#ask-whether-to-correct-known-differences). No equalizer in the backing |
| whether a correction passes | all measurements pass. Leave what numbers cannot decide as it is, tell it after the answer and [ask](../SKILL.md#ask-whether-to-correct-known-differences) |
| a second finish | on a copy, with plug-ins that may be used and whose terms allow automated use. Replace the limiter and the processing of drums and chords only |

**Never decide alone:** whether the sound is accepted, publishing, replacing what was handed out, deleting what cannot be made again or was there before, buying, and taking the screen.

Hand over like this. If there are two finishes, let the user [compare](../SKILL.md#prepare-a-listening-comparison) them at matched loudness first. Then let the user hear the chosen one in full. **After the answer give a table of everything you decided:** what, with which values, why, what was left out, and how to take it off again. Build each step so that it can be switched off alone. [Ask whether to correct](../SKILL.md#ask-whether-to-correct-known-differences) the differences that are left. Correct only those that the user chooses and the places that the user names. If it is unclear which step causes one, compare with that step switched off.

The user can change to this way in the middle. Add "leave the rest to you" to the question about groups and to the one about a second finish. Keep what was decided until then.

### One project or two

- **One:** the files of the accepted parts play, and the tracks with notes and instruments stay beside them, switched off. Correcting a part needs no transfer, and no old sound gets in. Names have to tell playing tracks from tracks for correction.
- **Two:** the project for the mix holds only the files of the accepted parts. It is small, but every correction opens both projects.
- **Switched off is not muted.** A track that is switched off stops its instrument and uses no computing. [Find out](daw.md#group-tracks) how the DAW does it.
- Do not mix with instruments playing live. Each export then differs a little, and comparing two exports no longer finds gaps in the sound.
- Leave the original and everything separated from it out of this project. Keep the production project for comparisons.
- After adding tracks that are switched off, export and check that the sound is the same as before. To correct a part, switch on its track only, turn it into sound and exchange its file.

## Use one project for the voice and the backing

**Export the song with its voice and the backing without it from the same project.** Settle the balance of the backing while the recorded voice plays, and keep both apart with buses.

| Situation | Go on like this |
|---|---|
| A voice was recorded | mix there. When the song with the voice is accepted, mute the voice and export the backing |
| The backing is finished first | settle what can be settled without a voice and leave the bus for the voice empty. After the recording look again at the level of the backing and at [what hides the voice](#make-room-for-a-recorded-voice) |
| No voice is planned | build the same buses. Settle the level while the guide plays in place of the voice |
| A voice is planned after the backing was handed out | copy the project of that time first. What was handed out does not change |

| Bus | Holds | Watch out |
|---|---|---|
| `backing` | all parts | an equalizer that makes room for the voice stays in the backing that is exported later |
| `voice` | the recorded voice and its reverb, including the return of the reverb | a return that goes another way leaves the reverb of the voice in the backing when the voice is muted |
| `guide` | the guides | muted in the song with the voice |

- Make one group inside `backing` for each kind with two parts or more, such as drums, chords or guitars. Leave the faders of the groups at 0.0. Check row by row that each part is in exactly one group. A wrong group gives the same export, so measuring the whole does not find it.
- Write a table into the project notes: for each file to deliver, which bus is muted and which limiter is on. Choose one state in which the project is saved, and go back to it after each export.
- **Before a backing is given away, prove that no voice leaks.** Mute everything in `voice`, `backing` and `guide` and export. Silence shows that the voice takes no other way.
- Processing that lowers the backing while the voice sings does nothing once the voice is muted (inference). Let the user hear that backing on its own.
- In another key the files differ. Copy the finished project and exchange the files of the parts.
- Ask where the original for comparison should be. Suggest a separate project, because a forgotten mute would put it into every export.

## First finish with the effects of the DAW

Values, tables and places on the screen belong in the notes of the song.

1. **Line up.** Ask whether to [back up](daw.md#save-and-go-back) first. Use the sample rate and tempo of the accepted parts, and copy the files into the project ([24 bits](start.md#keep-24-bits)). Find out for each file whether the [reduction of the output](finish.md#use-the-accepted-sound-itself) is already in it. Put a missing reduction on the bus and leave the main output at 0.0, or files that hold it are lowered twice.
2. **Export before you process anything, and compare with the accepted sound.** Use 24 bits with normalize off. Set `--seconds` to half the length of the song: the script measures that much from the start and from the end.

   ```bash
   python3 scripts/find_gains.py bounce.wav approved.wav --seconds 120
   python3 scripts/same_sound.py --print bounce-1.wav bounce-2.wav
   ```

   It fits when `left over` is below −60 dB, `both` is 0.0 **and** `moved` is 0.0 ms. Read the numbers: a file that differs in level or in its start alone also returns 0, because the script lines the files up before it compares them. For a large `left over` look for a missing file, for another `both` for a level or normalize, for another `moved` for a shifted start. **Export everything twice, here and later, and compare the two.** An export can lack a few hundredths of a second without any message. With instruments playing live the two always differ.
3. **Decide what to correct by measuring.** With a recorded voice, settle its level first and check [what hides it](#make-room-for-a-recorded-voice). Then mute voice and guide and compare the backing with the [original without its voice](mix.md#make-the-original-without-its-voice). Leave alone what nobody would hear.
   - the level in bands across the song ([Measure](mix.md#measure)). If one part is off in a few bars only, change the gain there only
   - the highest peak. Settle the level of the delivered backing now ([how](#leave-room-in-a-backing-that-others-sing-to)). If a voice would not fit on top, a limiter on the bus `backing` can hold single peaks
   - the [very start of the drum hits](mix.md#compare-the-very-start-of-a-hit), even when `hit_balance.py` passes
4. **Add one effect at a time,** export, and measure that only the intended place changed. Take it off when it is no better. Note what you left out and why, for example a reverb that the original does not have. [Decide the processing of a group by ear](#decide-the-processing-of-a-group-by-ear). After a compressor or reverb on the voice, check again what hides it.
5. **Measure every form that is delivered.** A limiter reacts differently when a voice or guide is in it. Let the user hear each form. Without a recorded voice also let them hear the backing with its guide. A guide does not show whether words are covered.
6. **Set the level of the whole with a limiter, last on the main output.** Use one for each delivered file and have only one of them on during an export. Leave them off until the mix is accepted.
   - Measure loudness (`I`) and true peak with the limiter off, and calculate the gain from the target. [Find out](daw.md#add-an-effect) whether the ceiling moves the whole sound too. Keep the true peak at −1 dB or below.

     ```bash
     ffmpeg -hide_banner -nostats -i bounce.wav -af ebur128=peak=true:framelog=quiet -f null -
     ```

   - Put no equalizer there if the bands fit and nobody hears a fault. A compressor belongs on a group. On the main output it would lower the backing whenever the voice sings, differently in each file (inference).
7. **Export twice, and close and open the project in between.** This also shows that the saved state gives the same sound. Set the mutes and limiters from your table again before the second export, and restore the saved state at the end. Check:
   - loudness, true peak, length and gaps
   - that [the original is not in it](export.md#what-goes-into-the-list), also in the list of audio files of the project
   - that no voice is left in the backing, and the room for one
   - with a guide: that every note of it sounds (`lost_notes.py`) and that none starts with a click
8. **Deliver a file that holds sound only.** An export can carry its date or a start time, and another program may place the file there (not verified). This copies the sound alone:

   ```bash
   python3 -c "import sys, wave; r = wave.open(sys.argv[1]); w = wave.open(sys.argv[2], 'wb'); w.setparams(r.getparams()); w.writeframes(r.readframes(r.getnframes()))" bounce.wav finished.wav
   ```

   Use a new name for the second file, because an existing one is replaced. If Python does not know the format of the first, use Python 3.12 or later.
9. **Let the user hear every file that will be published, in full.** Ask only whether it passes or whether something bothers them ([what to say](../SKILL.md#the-request-and-the-answer)). After the answer tell which plug-ins made this version and where they are. Correct what was named, measure again and hand over a new number. This accepts the sound. Permission to publish is a separate question.
10. Write down the plug-ins, their order and every changed value. [Save the settings](daw.md#save-a-setting) as files and back up.

**After a correction, measure in a second way that works differently.** The strongest point alone can fit the original while bands above it became too weak. If possible, let another agent measure. The width of an equalizer (`Q`) is counted differently in each tool: after you carry over a value that was calculated outside, export and measure.

### Decide the processing of a group by ear

This decides whether a group such as drums or chords gets a compressor, which reduces the difference between loud and soft. Do it in step 4, after level and equalizer of the parts inside are settled. Skip it for a song without groups.

**The user decides by listening, one group at a time.** Numbers find values and side effects. A small change, or a change that does not clearly move toward the original, is no reason to withhold a comparison.

1. **Ask once which groups to hear.** List all of them, "none" and "leave the rest to you". Do not say what difference to expect. Suggest drums and chords. Offer the whole backing too, and measure first whether that helps.
2. **Check that the group holds the right parts.** On a copy, switch off the effects inside it and the limiter. Set solo on the group and export. Compare with the sum of its parts from `mix_parts.py`, using `find_gains.py`. Only the gain of the bus may be left, with `left over` below −60 dB and `moved` at 0.0 ms.
3. **Choose one thing to correct first:** what the user named, or the largest difference from the original, such as the start of hits, their length or the contrast between sections. Begin weakly and move one value at a time. A long attack often makes the start of a kick stronger. Processing that reacts to the whole group also lowers long chords. If that happens, let it react to part of the range only.
4. **Measure the group off and on,** with the voice and guide muted and the same limiter. Name the files `before.wav` and `after.wav`.

   ```bash
   python3 scripts/hit_start.py no-voice.wav@0.05 before.wav --midi song.mid --track kick --bpm 120 --others 'snare,hat' --bars 9-40
   python3 scripts/hit_start.py no-voice.wav@0.05 after.wav --midi song.mid --track kick --bpm 120 --others 'snare,hat' --bars 9-40
   python3 scripts/band_levels.py before.wav after.wav --seconds 8 --at 16,64,128,232 --louder 0.2
   ```

   - `highest` may rise by 0.5 dB at most. Leave out these two lines without a kick or with a drum that [cannot be judged](mix.md#compare-the-very-start-of-a-hit).
   - In the third line include a quiet place and the end of the song. `--louder` is the loss in loudness (LUFS), negative for a gain (`--louder=-0.2`). In the column `all` no place may fall by more than 1 dB. Ignore the other columns and the exit code.
   - From the second group on, also compare with the sound before any group was processed, with the same limits.
   - If nothing changed at all, the effect is off or its threshold is never reached.
   - If a limit is exceeded, weaken it and measure again. After five attempts tell the user only that no setting stays inside the limits, and let them choose whether to hear it anyway.

   These limits come from one song. Change them for another with a reason in the notes.
5. **Let the user [compare](../SKILL.md#prepare-a-listening-comparison)** `before.wav` and `after.wav` at matched loudness, as "before" and "after".
6. **Follow the answer.** "After": switch it on and save. The next group is compared with this sound. A remark such as "too strong": find out which of the two and where, correct, measure and compare again. "Before" or "cannot tell" without a remark: take it off. Tell what was changed right after any answer and write down values and answer.
7. If level or equalizer of a part inside changes later, the effect reacts differently. Move the threshold by the change in level of the group and repeat step 4 (not verified). The fader of the group comes after the effect and does not matter.

### Make room for a recorded voice

Do this only with a recorded voice: once in step 3 and once after compressor and reverb were put on the voice. It is not verified with one.

1. **Settle the level of the voice first.** In the fullest section lower the backing or raise the voice until the words can be followed. With a voice that is too soft, far too many bars are listed.
2. **Find the bars.** Export the voice alone and the backing alone, both from bar 1 with faders and effects.

   ```bash
   python3 scripts/voice_overlap.py backing.wav --voice vocal.wav --pair voice-a.wav@0.05,no-voice-a.wav@0.05 --pair voice-b.wav@0.05,no-voice-b.wav@0.05 --bpm 120 --bars 9-24 --bars 25-40
   ```

   At `set its level first` go back to step 1. Listen to the listed bars. Ignore the table of pitch ranges: another singer alone changes it. Without a voice in the original nothing can be compared. Let the user name the bars in which the words are lost.
3. **A few hidden bars:** raise the voice there by 1 to 2 dB. This does more than lowering parts.
4. **The same thing hidden again and again:** the backing gives way. Compare each part with the voice in a listed bar. `--at` is the second at which the bar begins, `--seconds` its length.

   ```bash
   python3 scripts/band_levels.py vocal.wav stems/bell.wav --seconds 2 --at 46
   ```

   Look at the fourth and fifth column (500 to 2000 Hz and 2000 to 6000 Hz), where words are heard. The part with the highest number there gives way. With an equalizer on its track, lower the range where its notes or their overtones lie, a little at a time, until the words can be followed. Touch two parts at most.
5. After each step check with `band_levels.py` that only the intended range changed. At the end repeat loudness, true peak, `hit_start.py` and `voice_room.py`.
6. If two parts are not enough, or the new tone bothers the user, stop and ask before you change the sound of a part.

It is finished when the user says that the words can be followed to the end. This equalizer stays in every backing exported from the project. Files handed out earlier do not change. Ask whether to replace them. In another key choose the ranges again.

### Leave room in a backing that others sing to

**Make a backing for others soft enough that a voice can be added without clipping.** A usual target of streaming services is too loud for this: the backing alone stays below 0 dB, and the sum with a voice does not.

1. Prepare three or four levels of the backing, as trials only.
2. Measure the sum with a voice. One separated from the original will do, because it is only measured.

   ```bash
   python3 scripts/voice_room.py backing.wav voice.wav@0.05 --at 0,2,4
   ```

   The script shifts the voice 31 times by a few hundredths of a second, because the highest peak depends on it. `+0` is a voice as loud as the backing. A raw recording has higher peaks, so read `+4` too.
3. Show the user how often each level reaches 0 dB, and how loud it will sound next to other songs at the place where it is published. The user chooses.
4. Measure again with the finished file. A change in the mix changes the peaks.

## Decide on a second finish

Ask after the first finish was accepted. The user decides.

1. Let the user name what bothers them in the first finish. After that tell the weak points that you measured, and [ask whether to correct them](../SKILL.md#ask-whether-to-correct-known-differences).
2. List the plug-ins that the user owns and may use ([available tools](start.md#available-tools)). Installed does not mean usable: a licence can have ended, or a device can be missing. Open it in the DAW and see that no window for a licence or trial appears.
3. **Read the terms of use before a program drives a plug-in,** as for [instruments](tone.md#choose-another-instrument). Where automated use is forbidden, the user inserts, sets and exports. Say so in the list, and pass the rule on to any agent that helps.

| Situation | Suggest |
|---|---|
| nothing bothers the user | no second finish |
| something does, and a plug-in that may be used can correct it | only for that |
| something does, and no such plug-in is there | none. Correct the values of the first finish |
| nothing does, and the user wants to try | do it |

## Second finish with other plug-ins

1. **Keep the project of the first finish and work on a copy** with a name that tells them apart. The first one also opens on a computer without those plug-ins.
2. Replace one effect at a time. Switch the old one off, do not delete it, and put the new one right after it. Export and compare with the new one switched off: some plug-ins pass the sound through unchanged, without a message, when their device lacks power or a rate is not supported.
3. Let the user compare with the sound chosen last, at matched loudness: the louder one seems better. For groups use the [order above](#decide-the-processing-of-a-group-by-ear). List every group with its first answer, and suggest the ones without processing. "Cannot tell" keeps the effect of the DAW.
4. Repeat steps 5 to 10 of the [first finish](#first-finish-with-the-effects-of-the-daw) and calculate the gain again. After a new equalizer or compressor, [check what hides the voice](mix.md#check-that-no-part-hides-the-voice) too. Write down product names and versions, and keep both projects.
