# Drums

Read this before you write drum notes. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

Begin with the splitter and the converter of the DAW ([Split a song](daw.md#split-a-song), [Turn sound into notes](daw.md#turn-sound-into-notes)). A converter can miss hits and invent others, so compare its notes with the drum sound before it was split into kit pieces.

1. Split the drums into kit pieces and convert them one by one.
2. Compare the notes with the drum stem **before the second split**. For each sixteenth, the script names extra and missing hits. It learns the bands of each drum from the sound, and counts a hit only where all of them rise.

   ```bash
   python3 scripts/check_hits.py drums.mid drums.wav --bpm 120 --bar1 0.05 --repeat 9-40/2 --repeat 49-80/2
   ```

   MIDI made by the converter can be late by the same time as the sound it came from, when the start was shifted for playing only. Look whether its first notes lie on the bar lines. If not, give the time to `--late`.
3. Correct kick and snare with the result. A row marked `soft in the MIDI too`, seen after the correction, is a hit that is meant to be soft. Keep it.
4. **For small, fast sounds such as a hi-hat, trust neither the converter nor this result alone.** Both can miss most of the hits. Decide the pattern of one bar first, put it into all bars, and compare again.
5. Before you delete a hit marked `extra`, measure again with the song before any split: weak hits get lost in a separation. Do not use `--song` on your own export, because it would hide missing hits.

   ```bash
   python3 scripts/check_hits.py drums.mid drums.wav --bpm 120 --bar1 0.05 --repeat 9-40/2 --repeat 49-80/2 --song original.wav@0.05
   ```

6. Add a `missing` hit when it sounds in more than half of the repeats. A hit that comes once is under `cannot tell`. Fills and ornaments appear there: look at them with `--all`.
7. Put a cymbal that rings only where the script says `rings`. List every place with a strong hit in `--at`. Measure the stems of two apps: one of them can lose the ring.

   ```bash
   python3 scripts/long_rings.py drums.wav --bpm 120 --bar1 0.05 --at 9:1-1,33:1-1,49:1-1 --repeat 9-40/2 --repeat 49-80/2
   ```

8. When `missing` or `cannot tell` of the kick comes up in places that do not repeat, and each is weaker than the usual kick, suspect another low drum. It gets a track of its own.
9. **Measure the strength of each hit and small missing hits with the wave, not with the level of a stem.** A stem adds its own ups and downs, and they end up as accents.
   - For drums that play the same wave each time, lay all hits on top of each other ([how](tone.md#compare-the-first-moment-of-a-drum)). Fit this mean to every sixteenth of the song and note the share with which it appears.
   - Do not decide from one place: where nothing plays, the share can be 10 % either way. The middle of eight repeats or more is within about 3 %, if you use only pitches at which no other drum plays. Count only what stays when you change the band.
   - Write the middle of the repeats, not the number of each hit. `dB = 20 × log10(share)`: 50 % is −6 dB. Measure how many dB the instrument changes with velocity before you turn dB into velocity.
   - For drums that change with every hit, take the level in the stem, and use the middle of the same place in all repeats (not verified).
10. Match left and right with the first line of `check_hits.py` (`left minus right`), original against export. Do not take it from old notes or from a sound that was joined into one channel.
11. After you chose sounds, compare how they end. A shorter note does not always shorten a sample ([length](tone.md#match-the-length), item 7). For samples of your own see [Short sounds in a sampler](tone.md#short-sounds-in-a-sampler).
12. Export each drum and run the [checks](export.md).

Before you hand over, compare with the drums of the original as in [Prepare a listening comparison](../SKILL.md#prepare-a-listening-comparison).
