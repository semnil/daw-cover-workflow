# Drums

Read this before you write drum notes. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

Use these checks for the drums present. Confirm which kit pieces can be distinguished. Steps based on a grid and repeats apply only to matching patterns. Check fills, variations and unique passages individually in the unsplit sound.

1. Follow the [separation plan](start.md#split-a-song), which makes the kit pieces in the first pass where the tool can. Reuse matching kit pieces and MIDI. Only [split](daw.md#split-a-song) again or [convert](daw.md#turn-sound-into-notes) missing detail when it helps resolve a hit. Otherwise check the combined sound and mark hits you cannot isolate.
2. Compare the notes with the undivided drum stem. If the tool left none, play the kit pieces together into one file with `mix_parts.py`, use it as `drums.wav`, and give the original with `--song` too. For each sixteenth, the script names extra and missing hits. It learns the bands of each drum from the sound, and counts a hit only where all of them rise.

   ```bash
   python3 scripts/check_hits.py drums.mid drums.wav --bpm 120 --bar1 0.05 --repeat 9-40/2 --repeat 49-80/2
   ```

   MIDI made by the converter can be late by the same time as the sound it came from, when the start was shifted for playing only. Look whether its first notes lie on the bar lines. If not, give the time to `--late`.
3. For kick and snare, check reported differences in context. A hit marked `soft in the MIDI too` may be deliberately soft.
4. For fast sounds such as hi-hats, check a representative bar and compare each occurrence. Avoid copying a pattern over a variation.
5. Before you delete a hit marked `extra`, measure again with the song before any split: weak hits get lost in a separation. Do not use `--song` on your own export, because it would hide missing hits.

   ```bash
   python3 scripts/check_hits.py drums.mid drums.wav --bpm 120 --bar1 0.05 --repeat 9-40/2 --repeat 49-80/2 --song original.wav@0.05
   ```

6. Use repeated findings to locate likely omissions. Verify them before correcting. Look under `cannot tell` with `--all` for single hits, including fills.
7. For a sustained cymbal, check the decay of strong hits listed in `--at`. Compare the unsplit sound with any available separations. A missing ring in a stem alone is inconclusive.

   ```bash
   python3 scripts/long_rings.py drums.wav --bpm 120 --bar1 0.05 --at 9:1-1,33:1-1,49:1-1 --repeat 9-40/2 --repeat 49-80/2
   ```

8. A unique weak kick candidate may be another low drum. Confirm its identity before assigning a track.
9. For repeating hits with a stable waveform, compare the wave as well as the level. Separation can introduce misleading accents.
   - For drums that play the same wave each time, lay all hits on top of each other ([how](tone.md#compare-the-first-moment-of-a-drum)). Fit this mean to every sixteenth of the song and note the share with which it appears.
   - Check several clear hits across bands before trusting an estimate. With no clean examples, report the uncertainty.
   - Use the median of comparable repeats to flag candidates. Verify each hit against the original and keep its intended dynamics. `dB = 20 × log10(share)`: 50 % is −6 dB. Measure how many dB the instrument changes with velocity before you turn dB into velocity.
   - When hits vary, check each one in the stem and the full original. Do not replace an accent with the median.
10. Match left and right with the first line of `check_hits.py` (`left minus right`), original against export. Do not take it from old notes or from a sound that was joined into one channel.
11. After you chose sounds, compare how they end. A shorter note does not always shorten a sample ([length](tone.md#match-the-length), item 7). For samples of your own see [Short sounds in a sampler](tone.md#short-sounds-in-a-sampler).
12. Export each drum and run the [checks](export.md).

For a requested drum comparison with drums present, [prepare the listening rows](../SKILL.md#prepare-a-listening-comparison) only if the current version still needs a decision. Reuse verified rows.
