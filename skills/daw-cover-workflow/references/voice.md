# Voices that are not sung

Read this before you make a voice that is not in the lyrics: speech in a break, chopped voices, shouts. **Read it before you choose a tool for voices, and before you suggest buying anything.** Commands start in the folder of the skill.

## First find out what is said

Length and pitch do not tell how to make a voice. What looks like a chopped voice can be a text that somebody reads aloud, and then a speech tool is enough.

1. Look at a picture of the sound: time from left to right, pitch from bottom to top. Bright lines that bend together for a second or two, with rests between them, can be speech. Singing without gaps looks alike, so the picture alone does not decide.

   ```bash
   ffmpeg -ss 90 -t 14 -i voice.wav -lavfi "aformat=channel_layouts=mono,showspectrumpic=s=1400x360:legend=0:scale=log:stop=5000:drange=70" /path/to/temporary/voice.png
   ```

2. Let the script find out whether there are words, in which language, and which. It uses `whisper-cli` on this computer only.

   ```bash
   mdfind 'kMDItemFSName == "ggml-*.bin"'
   python3 scripts/heard_words.py voice.wav --from 90 --to 115 --model /path/to/ggml-medium.bin
   ```

   - The first line looks for a model that is already here. Read a model of another app, never move it. When tool or model are missing, ask the user before you install them.
   - Use the isolated voice. The full mix can make the language harder to identify.
   - Use at least 20 seconds when possible, including surrounding quiet for a short voice sample. The script accepts 4 to 120 seconds.
   - Exit code 0 means both runs identified the same language and met the confidence and transcript checks. The result is an estimate. Exit code 1 means the speech or language checks failed. If you hear two languages, check each section separately.
   - Sentences such as "thank you for watching" can be false detections in a passage without speech.
   - For sung lines use `--count`. It prints only the number of letters, so no lyrics get into the notes.

3. Search for a page that could hold the text, from the meaning of the words, and compare. The page corrects what was heard wrongly and shows the terms of use. Send only text, never the sound, and no text at all when it is lyrics.
4. Tell the user what you found before you suggest anything: language, speech or singing, the source, the terms.

**How the pitch moves does not separate speech from singing.** Both move by about the same amount per second.

## Match start and end of a voice that you made

Match the time of every phrase before the user listens. **Do not decide the end by level alone**: a low note of another instrument can stay in the stem and look like the voice. Look at both, one above the other, over the same time.

```bash
python3 scripts/two_pictures.py voice.wav@100.5 trial.wav@10.5 --seconds 4.4 --out /path/to/temporary/pair.png
```

- The original is above, yours below. A vertical line stands every half second. A voice is many lines that bend together. A low note that stayed is one or two straight lines at the bottom.
- Look at every phrase. When one is wrong, the others were decided in the same way: check them all.
- Look again after the correction. The word times of `whisper-cli` show that something is off, but are too coarse to correct with.

## Before you suggest tools, look at what is there

The same holds for software and samples of any kind.

1. Read the list of equipment and software that the user keeps, if there is one. A program can be installed without a licence, so the lists below do not decide.
2. List what is installed, and the [sounds of the DAW](daw.md#list-the-sounds-there-are). On a Mac:

   ```bash
   ls /Applications /Library/Audio/Plug-Ins/Components /Library/Audio/Plug-Ins/VST3 /Volumes
   ```

3. List the instruments without opening them. On a Mac, for those in the Audio Units format (a DAW that loads only VST3 shows its own list):

   ```bash
   auval -l 2>/dev/null | grep '^aumu'
   ```

   Do not use `auval -a` or `auval -s aumu`: they open each instrument, take long, and can bring up error windows of software that the user does not even use.
4. Before you read large sound files, find those whose contents are only in iCloud. Name and size are visible, but reading starts a download of gigabytes.

   ```bash
   find ~/Documents -flags +dataless -size +100M
   ```

5. Compare with what you found out about the voice. Show the user what does not fit too, with the reason.
6. Order the ideas: what is there, what is free, what costs money. Give the terms of use and what is not checked yet for each. Read the terms before you use anything ([instruments](tone.md#choose-another-instrument), item 2).
