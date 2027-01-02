# Melody

Read this before you use a separated voice as a draft, and before you call the melody finished. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts). Start with the [whole guide](#check-the-guide-across-the-whole-song) even when the first concern is one repeat.

## Check the guide across the whole song

1. **Account for every passage.** Follow the full original from the intro through transitions, instrumental breaks, late variations, the ending and the last vocal tail. Check for singing where the guide rests and guide attacks where the singer rests. Include the pickup into each section and follow held notes across its end. Inspect both sides of each boundary but count each start once. Record gaps in the evidence.
2. **Use the right comparison.** For [repeated sections](#compare-repeated-sections-of-the-guide) of unequal lengths, align corresponding phrases and compare equal spans separately. Check any unmatched remainder against its own source. For a phrase heard only once, use the original, separated voice and actual guide without requiring a repeat. At octave jumps compare the lower voice and its upper harmonics. Preserve supported differences in the lead.
3. **Test possible echoes.** Compare the waveform of the suspected copy with the earlier sound after aligning them by the measured delay. Check the level change, both channels and consistency across other occurrences where available. Check for a fresh vocal attack or another singer. [Echo measurements](effects.md#measure-echoes-left-and-right) are clues. Omit a delayed copy from the sung line only with supporting evidence. Preserve the reference and mark doubtful cases for listening.
4. **Keep the comparison fixed.** Before editing, mark the reliable vocal intervals on the original. Measure both versions on the same vocal intervals with the same alignment and rules. Measure silence where the guide drops out. While it sounds, compare its pitch with the lead and record pitch errors separately. Count unclear pitch separately from both. Report time covered, total reference time and any change in coverage. A smaller pitch error count can hide new gaps. Check extra guide sound outside the intervals too.
5. **Report the result including echoes first.** If useful, add a second comparison excluding echoes supported by step 3. List the exclusions and apply them equally to both versions. Give the counts or durations and denominators for each result. Inspect local regressions in the full mix, especially where a different voice becomes prominent.
6. **Verify the saved change.** Compare the new MIDI export with the intended guide edits and the previous export of all untouched tracks. Check unchanged guide passages too. [Verify every guide note in the actual output](export.md#check-every-midi-note-against-audio), including added notes and range extremes. Restore the listening setup. Record unresolved lead choices at their project times. Missing required checks leave the draft incomplete.

## Measure gaps in the separated voice

Check coverage before trusting a separated voice. A gap may be a rest or a separation error. Without a voice stem, compare the guide against the unsplit recording and identify any lines you cannot judge.

1. Where comparable passages exist, distinguish the same recording from another performance of the same words. Only the former should match exactly after alignment. Without repeats, check each line individually.

   ```bash
   python3 scripts/compare_stems.py --bpm 120 --bar1 0.05 --at 20,24,28 --repeat 33-48=81 appA=voice-a.wav appB=voice-b.wav
   ```

   The counts show possible gaps and differences in the passages measured. Compare how much singing each file covers before choosing a separation. Check even the quiet places shared by all files against the unsplit recording. All can lose the same phrase.

2. At a suspected gap, check the same place before separation and, if available, in another verified local separation. If evidence conflicts, leave the gap open.
3. Check local operation before any use. Confirm that the feature works offline with permitted test material. Network activity alone cannot establish what was sent.
4. Inspect other available stems for the missing voice. A rise in another part is a clue. Check it against the original in context.

Tell the user which one you use, with numbers, for example how many sixteenths differ by more than 6 dB between two places of the same recording.

## Compare with the number of sounds in the lyrics

Check every line for timing, length, pitch and omissions. Use independent counts only for sung lines where a counting rule and counts are available. Mark wordless passages as outside this check. For missing data, say where counts were unavailable and how the line was checked instead. Resolve unexplained gaps before accepting the guide.

1. Obtain only the number per line. Do not copy or store the words.
2. Record the unit before counting. For example, one Japanese convention counts a kana pair such as *kya* as one and omits the small *tsu* and long vowels. Choose a rule that fits the language and delivery. Do not assume one note per unit.
3. Write a table `bar,bars,sounds` (first bar, number of bars, number of sounds) and compare.

   ```bash
   python3 scripts/count_notes.py guide.mid lines.csv --tracks GUIDE-A,GUIDE-B
   ```

4. Put lines with the same melody side by side, **also those whose number is right**: an extra note can hide a missing one.

   ```bash
   python3 scripts/count_notes.py guide.mid lines.csv --tracks GUIDE-A,GUIDE-B --same 33,45,65,77
   ```

   Suspect a short note marked `same pitch as the note before` first: one held note was cut in two. Other words can bring other notes, so not every row is a mistake. Measure whether the voice starts anew there before you delete.
5. Go through every line that differs until you can explain it. One sound sung on two pitches gives one note more, and that is right.

A difference is a question, not proof of a missing note. Show unexplained lines by location, alongside a comparable line if there is one.

Matching counts can hide different starts, pitches or lengths. Compare repeated sections even without a lyric count. The `--same` check above uses pitch as well as rounded start time and groups the pickup with the line.

## Compare repeated sections of the guide

1. **Align the section heads.** Identify corresponding phrases from the full original. Use each section's start on the project grid and the tempo map, not its first guide note. Record absolute project times and compare starts relative to each section. Keep the shared origin early enough to include the first pickup. Count the pickup (notes starting just before the section) separately from the body. Count a note held across the boundary once, at its start. Check any earlier held sound as context. If there is no comparable repeat, check each line against its own voice.
2. **Pair starts one to one by relative time, without using pitch.** Compare one vocal line at a time. Choose a timing tolerance from reliable attacks and nearby note spacing. Repeat with a narrower tolerance. Prefer the most ordered pairs within tolerance, then the smallest total time difference. Flag ties and pairings that change. Report the two locations, onset difference, pitch difference, duration difference and notes found on only one side. Look for a shared offset across several attacks before moving individual notes.

   ```bash
   python3 scripts/guide_repeats.py guide.mid --track GUIDE-A --starts 4 20 36 --length 15 --pickup 1 --tolerance 0.2 0.05
   ```

   Use the current [exported MIDI](daw.md#export-the-notes). Replace the example values with positions in quarter notes from file time zero. Give at least two section starts and equal body lengths. Use exact MIDI tick boundaries for starts and lengths. A fraction such as `1/3` is allowed. Each range includes the pickup and excludes the end. Avoid overlapping ranges. The two tolerances round down to whole ticks. The script compares all pairs of sections. Differences are later section minus earlier. A timing tolerance permits a pairing, not a pass. A result of 0 covers the written notes only. Separate simultaneous voices or compare them manually.
3. **Check the sound in both directions.** Compare the full original, separated voice and rendered guide at each occurrence. Include a third repeat when available. Check extra attacks against a fresh vocal onset and scan guide gaps for sustained singing, even where all repeats agree. Compare more than one time window. Check consonants, slides, syllable changes and octave errors. Separate overlapping voices from changes in the lead. A faint stem or the majority of repeats cannot decide what was sung.
4. **Correct only supported errors.** Preserve timing, pitch and phrasing differences heard in the original. Never copy one repeat over another just to make them agree. After editing, check the updated MIDI and actual output at both changed and unchanged passages, including pickups. Record which differences belong to the singer, which were guide errors and which remain uncertain. [Mark unresolved passages](../SKILL.md#identify-passages-to-revisit) with both locations for listening after the user resumes.

## Decide quiet places by chord and repeat

Where the voice fades out, or slides up from below, the measured pitch turned into notes jumps up and down. In quiet places these three count more than the measured pitch:

1. **Rhythm.** Check the actual onset. Use sixteenths only where the performance fits that grid. Preserve timing elsewhere. For pitch changes within a sound see [below](#a-sound-that-moves-to-another-pitch).
2. **Chord.** Compare against the local harmony and [look for clashes](../SKILL.md#look-for-clashes-before-anybody-listens). An unusual note can be intentional.
3. **Repeat.** Use a matching performance to investigate a gap. Check one-off differences individually before changing anything.

Do not use the share of notes that agree with the measured pitch as a goal. It can fall when you correct well, because slides and fading ends are not written as notes. Tell the user the time of every note that you concluded instead of measured.

### A sound that moves to another pitch

When one sound is held, moves to another pitch and stays there, write two notes. The second note is not a new sound of the lyrics, so it does not have to lie on a sixteenth. Put on the grid, it can seem late although its pitch is right.

1. Candidates are lines with one note more than sounds, and the same place in lines with the same melody.
2. Measure a sound whose place you know first: a guide exported from the DAW. The `middle` at the end is the delay of the measurement. Give it to `--ruler` when you measure the original, with every repeat of the words in `--at`.

   ```bash
   python3 scripts/glide_end.py guide.wav --bpm 120 --from B3 --to A3 --at 20:3-4.5,36:3-4.5,68:3-4.5
   python3 scripts/glide_end.py voice.wav --bpm 120 --bar1 0.05 --from B3 --to A3 --at 20:3-4.5,36:3-4.5,68:3-4.5 --ruler 25
   ```

3. Treat `nearest` as an estimate when the measurements agree. If they disagree or only one is available, check by ear and report the uncertainty. Do not force a change onto the suggested grid.
4. Tell the user the times, and ask whether the second note seems early, late or right.
