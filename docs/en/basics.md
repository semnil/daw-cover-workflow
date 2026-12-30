# Terms and the basics of sound

[日本語](../ja/basics.md)

The terms used in the other 3 documents, and the basics of rhythm, pitch, chords and level. How to read the items and what the marks mean is in the [README](README.md).

## Terms

| Term | Meaning |
|---|---|
| Backing track | The accompaniment without the vocal. Also called "off vocal" or "inst" (instrumental). |
| DAW | Music production software for recording, programming (MIDI), editing and mixing on a computer. |
| MIDI (said "middy") | Data about notes and controls: which pitch to play, when, and how strongly. It is not the sound itself, so the pitch and the sound (the tone color) can be changed later. |
| Velocity | The number for strength that a MIDI note carries. The range is 0 to 127. 0 is used as a signal to stop the note, so a note that sounds has 1 to 127. How loud or how bright the note plays differs from instrument to instrument. |
| Guide melody | A model melody that helps the singer learn the pitch and the timing. It is either made with a machine sound, or it is a scratch vocal sung by a person. |
| Click, count | A click is a ticking sound that marks the beat. The clicks played before the singing or playing starts are called the count. |
| Tempo map | A map of the speed of the song, place by place, for a song whose speed changes along the way. |
| Common start point (aligned start) | Exporting every file so that it starts from the same position, silence included. The files then line up just by placing them side by side. |
| Dry | A voice or sound with no processing added afterwards, such as reverb or pitch correction. Whether light shaping by the equipment during recording still counts as dry depends on the person, so check when you hand files over. |
| Source separation | Splitting a mixed song by machine into vocal, drums, bass and so on. Bleed from other instruments, or missing parts, can remain in the separated sound. |
| Stem | It has 2 meanings. (1) In the recording industry: an approved mix exported in groups, such as drums, bass and vocal. (2) In source separation tools: each single sound split out of a mixed song, which is an estimated sound. Write down which meaning you use. It is not the same as the unprocessed recordings of each part (multitracks, also called "para data" in Japan). |
| SDR | A score in dB for how close a separated sound is to the original track. Higher is closer. It does not always match how good the sound seems to a listener. |
| Envelope | The shape of how the level or the brightness changes over time. The 4 common settings are attack (the time to rise), decay (the time to settle), sustain (the level while the key is held) and release (the time from letting go of the key until the sound is gone). |
| Gate time | The time from pressing a key to letting it go. In other words, the length of the note. The release starts after this. |
| Filter | A building block that cuts some of the components of a sound. The type that cuts the high components is often used, and it sets how bright a synthesizer sounds. |
| Overtone (harmonic) | A component at a whole-number multiple of the original pitch. The more there are, the brighter and clearer the sound tends to be. |
| Spectral centroid | A number that shows at which pitch the center of weight of a sound's components lies. The higher it is, the brighter the sound seems. |
| Detune, unison | Detune means shifting the pitch of a sound slightly. Unison is a function that plays several synthesizer voices at the same time from 1 note. Together they give thickness and a wavering quality. |
| Perceived beat (P-center) | Not the start of a sound, but the position where a person feels that it sounded. For a sound that rises slowly, or a long sound, it comes later than the start. |
| Take, comping | A take is one recording of singing (or playing) a passage once. Comping means choosing the good places from several takes and joining them into 1. |
| Harmony vocal, double | A harmony vocal is layered with the main melody at a different pitch. A double is the same melody sung once more and layered, which is not the same as a copy of the same recording. |
| Noise sample (noise profile) | Only the noise, taken from a place with no singing, that a noise removal tool has been made to learn. |
| Clip gain | A function that changes the level of just one portion of a recording, before effects are applied. |
| Sample rate | How many times per 1 second the sound is recorded. 44.1 kHz is often used for CDs and 48 kHz for video. If the song setting and the file differ, the file can play back at a different pitch. |
| Bit depth (such as 24-bit) | How finely the level of the sound is recorded. With 24-bit, the detail is enough even if you record at a rather low level. |
| WAV | A file format that records the sound without removing anything. MP3 removes some of the sound to make the file smaller. |
| Mono and stereo | Mono is 1 channel of sound. Stereo is 2 channels, left and right. |
| Mono compatibility | When left and right are mixed into one, nothing disappears and the sound does not change greatly. |
| dBFS | The unit for the level of digital sound. 0 is the upper limit, and values are normally written as negative numbers. |
| LUFS (said "luffs") | A unit of loudness, measured in a way that is close to how the human ear perceives it. The closer to 0, the louder. There is an average for the whole song and there are values for short periods, so write down which one you mean. |
| True peak (dBTP) | The real maximum level, estimated so that it includes what happens between the recorded points. |
| Clipping | The sound goes over the upper limit, the tops of the wave are cut off, and it distorts. |
| Headroom | The room left between the loudest moment and the upper limit. |
| Normalize | A function that changes the overall level automatically at export, based on the loudest moment. |
| Loudness normalization | A system in which the streaming service evens out the level at playback, to reduce the differences between songs. It is not the same as normalize. |
| Pan | Where a sound is placed between left and right. |
| Solo | A function that plays only 1 part so that you can hear it alone. |
| Bus, send | A bus is a path that carries several sounds together. A send is the mechanism that splits off some of a sound to another path, and also the amount that is sent. |
| EQ (equalizer) | A tool that changes the level of each pitch range, such as the low sounds or the high sounds. |
| Compressor | A tool that holds down loud sounds and narrows the difference between loud and quiet. |
| Sidechain | A way of using a compression tool: a different sound from the one being processed is fed in as the signal. For example, the bass is turned down every time the bass drum plays. |
| Limiter, maximizer | A limiter is a tool that holds a sound down so that it does not go over a set level. A maximizer is a tool that uses this to make the whole song sound louder. |
| Reverb | Sound that keeps ringing in a room and lingers. Also the effect that adds this afterwards. |
| Automation | A function that moves settings such as level and left-right position automatically over time. |
| Reference (reference track) | A finished song used as the standard for comparing the balance of levels and the sounds. |
| Rough mix | A temporary mix in which level and left-right position are roughly set, during production or when recording is finished. |
| Static mix | The foundation made at the start of mixing. It mainly sets level and left-right position, and nothing moves during the song. The definition differs from person to person. |
| Mix (mixing) | The stage that adjusts the level, left-right position, tone quality and reverb of all the parts and brings them together into 1 song. |
| Mastering | The stage that finishes the single mixed sound to the level and the form in which it will be released. |

## Rhythm, pitch and chords

### D1

**Rhythm is a combination of when a sound starts, how long it lasts, which sounds are stronger, and where the rests are. Check it separately from the pitch and the sound. Write positions in beats (the steady pulse) and bars (groups of beats). To convert to milliseconds (1/1000 of a second), calculate 1 beat = 60,000 ÷ BPM (the number of beats in 1 minute).**

- **Why:** Even when the starts match, different lengths or rests make it sound like a different rhythm (inference). The same 10 ms shift stands out more or less depending on the speed of the song and the length of the sound, so the number alone does not decide whether it is good or bad. Example: at BPM 120, 1 beat is 500 ms and a 16th note (1 beat divided into 4) is 125 ms. In an experiment that moved 1 of 6 tones played at equal intervals, the average point at which people began to notice was about 10 ms for sounds shorter than about 240 ms, and about 5% of the length for longer sounds.
- **Exceptions and caveats:** The experiment used a simple row of tones, and the same numbers do not always hold inside a song. For a performance by people, or a song whose speed wavers, match the positions in the reference, not the grid (the evenly spaced lines on the screen) ([B14](sound.md#b14)). For a sound that rises slowly, the start on the screen and the perceived beat do not match ([B15](sound.md#b15)).
- **What to check:** Does this procedure compare start, length, strength and rests with the reference as separate items? Where a shift is written as a number, are the speed of the song and the point it was measured from written too?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S244](sources.md#s244) (vendor documentation), [S082](sources.md#s082) (vendor documentation), [S245](sources.md#s245) (research), [S246](sources.md#s246) (research)

### D2

**Write a pitch not only with its note name but also with its MIDI number (a running number from 0 to 127). The units are the semitone (the difference between neighboring keys), the octave (12 semitones) and the cent (1/100 of a semitone). When you change the key (the base pitch of the song), move every part that has a pitch by the same number of semitones, and do not move the drums.**

- **Why:** Some devices call the same C in the middle of the keyboard C3, and others call it C4. If you pass on only the name, the result can be 1 octave off. With the number there is only 1 answer: 60. A drum note often stands for which instrument to play, not for a pitch, so moving it plays a different drum (inference).
- **Exceptions and caveats:** A drum sound with a clear pitch is sometimes moved to fit the song (inference). How far a voice is off pitch is looked at in cents, which are finer than semitones, but singing can sound right without sitting exactly on the lines on the screen. In a study where experts listened to singing without accompaniment, the steps between the notes of a melody could be judged correct even when they were off by 20 to 25 cents on average. Decide by ear whether to correct it ([C7](vocal-mix-listening.md#c7)).
- **What to check:** Where a pitch is written, is the number given, or which of the two naming systems is used? After a key change, did you check that all parts moved by the same number and that the drums stayed as they were?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S247](sources.md#s247) (vendor documentation), [S082](sources.md#s082) (vendor documentation), [S248](sources.md#s248) (research)

### D3

**Compare a chord (3 or more notes sounding at the same time) with the reference in 3 separate parts: (1) its name, which is the base note (root) and the type, (2) the note that sounds at the bottom, and (3) the pitches at which the notes are laid out. In the low range, leave wide gaps between the notes.**

- **Why:** Even when chords have the same name, a different bottom note or a different layout changes how they sound (inference). The difference between a bright chord (major) and a dark chord (minor) is decided by the pitch of the 3rd note (called the third), so a mistake in this 1 note stands out ("stands out" is inference). When 2 notes are close together in the low range, their components clash and tend to sound muddy.
- **Exceptions and caveats:** If the reference uses a muddy chord on purpose, match the reference (inference). The pitch below which notes turn muddy changes with the sound and with the distance between the notes, so you cannot draw 1 line. Some chords have no 3rd note.
- **What to check:** Where a chord has been transcribed, are the bottom note and the pitches of all the sounding notes written down, and not only the name? When it sounds muddy, did you look for notes close together in the low range before changing the sound?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S249](sources.md#s249) (vendor documentation), [S250](sources.md#s250) (research)

## Components, level and overlap of sounds

### D4

**Frequency (Hz = the number of vibrations in 1 second) shows how low or high a sound is. Even 1 sound has a lowest component (the fundamental) and components lined up above it (overtones). Before you use an EQ (a tool that changes the level of each pitch range), write down where the fundamental of that part is and which other parts sound in the same range.**

- **Why:** When sounds are close in pitch, the louder one tends to hide the quieter one (masking). It happens more readily that a low sound hides a high sound than the other way round. So before you raise a part you cannot hear, look for another part in the same range. Rough positions: the lowest E of a bass is about 41 Hz, and the A used for tuning is 440 Hz (calculated from 440 Hz as the standard). The fundamentals of a bass guitar are around 40 to 120 Hz. A sound with a lot of 2 to 5 kHz seems close, but too much of it hurts the ears.
- **Exceptions and caveats:** The numbers are rough guides and change with the key and the sound. In a place where a part plays alone, cutting the low range can make it sound thin (inference). When you are making it like the original song, match the amount the reference has in that range (inference). Placing the parts apart to the left and right sometimes means that no EQ is needed.
- **What to check:** Does the instruction to move the EQ say which range (Hz) to move, and which part it clashes with? After moving it, did you check with everything playing?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S202](sources.md#s202) (practitioner's account), [S201](sources.md#s201) (practitioner's account), [S251](sources.md#s251) (research), [S251](sources.md#s251) (commentary), [S252](sources.md#s252) (vendor documentation)

### D5

**A dB (decibel) value is not an amount in itself. It is a difference from something. Do not write only the number; add what it is compared with. dBFS is measured from the digital upper limit. LUFS is measured from the upper limit with a method close to how people perceive sound. dBTP is the maximum including what is between the points. dB SPL is the strength of the sound in a room.**

- **Why:** When the height of the wave becomes 2 times as large, the level goes up by about 6 dB; at half, it goes down by about 6 dB. To feel 2 times as loud, on the other hand, a sound is said to need about 10 dB more (for a simple 1 kHz tone). So a request to "make it half" leads to a misunderstanding unless it is turned into a number. When level is the only difference, it is said to be hard to state firmly that there is a difference unless the gap is about 1 dB for a trained listener, or about 2 to 3 dB for an untrained one.
- **Exceptions and caveats:** In the balance of a part that plays together with other sounds, even smaller differences can sometimes be heard. There is an engineer who writes that the figure 0.25 dB comes up often. When you discuss a small difference, listen again with the versions hidden ([C24](vocal-mix-listening.md#c24)).
- **What to check:** Where dB is written, is there a standard (dBFS, LUFS, dBTP, SPL, or "how many dB from now")? For the size of a correction, do you first try an amount that you can clearly hear (for example 2 to 3 dB), and make it finer once the direction is right (this way of working is inference)?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S253](sources.md#s253) (standard or official rule), [S254](sources.md#s254) (standard or official rule), [S255](sources.md#s255) (commentary), [S251](sources.md#s251) (commentary)

### D6

**Measure level in 2 ways. The momentary maximum (peak) is for checking that the sound does not clip. The perceived level, which is close to an average (loudness), is for balance and for listening comparisons. The room left from the peak to the upper limit of 0 dBFS is called headroom. Keep some of it at the output, where everything is added together.**

- **Why:** When digital sound goes over 0 dBFS, the tips of the wave are cut off and the sound clips. Adding tracks together makes the total at the output larger, so the output can go over even when each track is fine by itself. With the same peak, a momentary sound such as a hand clap seems quiet, and a continuous sound such as a distorted guitar seems loud. So matching the peaks does not prepare you for a listening comparison.
- **Exceptions and caveats:** The maker of one DAW explains that a track along the way can turn red without a problem as long as the output is not over ([S149](sources.md#s149)). However, this is about the inside of that DAW. Do not apply it to files exported along the way, or to effects that imitate old equipment (inference). An ordinary peak meter can miss the maximum between the points, so for finishing, use a True Peak meter (the maximum including what is between the points).
- **What to check:** Does a target number say the stage (recording, production, finishing), the place it is measured (track or output) and the type of meter (peak, average, LUFS, True Peak)? Do you check for clipping and compare levels with separate meters?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S254](sources.md#s254) (standard or official rule), [S256](sources.md#s256) (standard or official rule), [S068](sources.md#s068) (vendor documentation), [S149](sources.md#s149) (vendor documentation)

| Stage | What is measured | Number often used | Meaning |
|---|---|---|---|
| Vocal recording | The loudest moment | Around -10 dBFS | A rough guide for avoiding clipping ([C4](vocal-mix-listening.md#c4)) |
| Tracks in production | Often the average | Around -18 dBFS | A rough guide that makes effects imitating old equipment easier to handle, not a rule ([B29](sound.md#b29)) |
| Finishing | True peak | Below -1 dBTP | Recommended by streaming services ([C18](vocal-mix-listening.md#c18)) |
| Playback | The average of the perceived level | -14 LUFS | The loudness Spotify evens songs out to at playback. It is not a pass mark ([C18](vocal-mix-listening.md#c18)) |

- **See also:** [B29](sound.md#b29), [C4](vocal-mix-listening.md#c4), [C18](vocal-mix-listening.md#c18)

### D7

**Phase describes the position in time of the peaks and valleys of a wave. When you layer 2 similar sounds, they strengthen each other or cancel each other out, depending on where the peaks and valleys are. If the layered sound feels thinner, or the low sound has gone, check the time shift and the up-down direction of the wave (polarity) before you change the sound.**

- **Why:** Even with exactly the same sound, if you flip one wave upside down and add the two, they disappear. If you delay one slightly and add them, only components at certain pitches disappear, and the result sounds muffled or nasal (the wording for how it sounds is inference). This tends to happen with layered drums, with copies of the same sound, and when a sound that is wide to the left and right is played in mono. Example of the calculation: with a 0.5 ms shift, 1 kHz disappears and 2 kHz is strengthened.
- **Exceptions and caveats:** Different sounds, or sounds that were played separately, do not cancel completely. Some people use this effect on purpose to change a sound. When a sound plays alone, it sounds the same even when it is flipped. With a delay longer than about 25 ms, you start to hear it as an echo (delay) more than as a change in the sound.
- **What to check:** Does the procedure for layering sounds have a step that compares, at the same level, whether the result became thicker or thinner? When it became thinner, did you try flipping the wave and aligning the timing, and did you also listen in mono?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S156](sources.md#s156) (vendor documentation), [S155](sources.md#s155) (vendor documentation), [S257](sources.md#s257) (commentary), [S201](sources.md#s201) (practitioner's account)
- **See also:** [B11](sound.md#b11), [B31](sound.md#b31), [C20](vocal-mix-listening.md#c20)

### D8

**A compressor reduces the level of sounds above a threshold, narrowing the range between loud and quiet passages. First check whether the range is too wide or the overall level is wrong. To adjust only the overall level, use the volume control.**

- **Why:** If you use it on a sound that is only too quiet overall, the dynamics shrink and the thing you wanted to correct stays (inference). There are 4 main settings: threshold (the level above which compression begins), ratio (how much it turns down), attack (the time from crossing the threshold until it starts turning down) and release (the time until it returns). Example: with the threshold at -20 dB and a ratio of 4:1, a peak of -16 dB becomes -19 dB. With a short attack, the beginning of the sound changes.
- **Exceptions and caveats:** Programmed (MIDI) sounds with even strength often do not need it (inference). It is a different matter when you use it as an effect that makes the whole song pump (rise and fall in level) or gives a distorted feel ([B28](sound.md#b28)). If only some places in the vocal are too quiet, it can be quicker to move the level at those places ([C14](vocal-mix-listening.md#c14); inference).
- **What to check:** Is the reason for adding the compressor written in terms of the difference between loud and quiet? Did you compare the sound with it on and with it off, matched to the same level? Did you also compare the beginning and the end of the sound with the reference?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S258](sources.md#s258) (vendor documentation), [S259](sources.md#s259) (vendor documentation), [S052](sources.md#s052) (practitioner's account)
