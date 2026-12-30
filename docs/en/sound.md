# Sound design, transcribing by ear, and handling separated sound

[日本語](../ja/sound.md)

The order for recreating the sounds of a reference track with synthesizers or sampled instruments (instruments that play back recordings), how to compare them, and the limits of separated sound. How to read this file and what the marks mean are in the [README](README.md).

## Order and choice of instruments

### B1

**When you recreate one sound with a synthesizer, match it in the order in which the sound flows. As a guide: position and pitch of the notes → waveform (the original shape of the sound) and octave → change of volume over time and movement of the filter (the part that cuts high components and others) → layering, detune (stacking copies with slightly shifted pitch) and stereo width → distortion and compression → echo (delay) and reverb → level and left-right position. When you listen to the reference, go the other way: imagine the sound without its reverb and echo. Change only 1 place at a time.**

- **Why:** In many synthesizers, the sound flows from the part that makes the waveform → the filter → the part that sets the volume. Articles that describe the steps for recreating a sound also switch the effects off first, then go through the waveform, the movement of the filter and the volume, the second sound and detune. Later effects cover the sound before them, so if you add them first, mistakes such as a wrong length at the end of a sound are hard to notice (inference). The single order that lines up everything, and "1 place at a time", were put together here (inference).
- **Exceptions and caveats:** When strong distortion or a large reverb is what makes the sound what it is, put it in early as a placeholder and match everything together (inference). The movement of the filter and the movement of the volume affect each other, so people differ on which comes first. You may go back and forth. Switch reverb and echo off only while you match the dry sound (the sound without effects), and bring them back once it matches ([B8](#b8), [B26](#b26)).
- **What to check:** Is there a step where you compare the dry sound with the reference while the effects (reverb, echo, distortion) are off? Does each change touch only 1 place?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S072](sources.md#s072) (vendor documentation), [S073](sources.md#s073) (practitioner's account), [S059](sources.md#s059) (practitioner's account), [S074](sources.md#s074) (commentary), [S075](sources.md#s075) (commentary)
- **See also:** [C25](vocal-mix-listening.md#c25)

### B2

**When you recreate a song, the basic order is drums → bass → the melodies that stand out → the rest. Before you start, make a tempo map (a record of the speed at each place in the song), and adjust it until the click (a sound that marks the beats) and the reference no longer sound doubled.**

- **Why:** A person whose job is re-recording famous songs says that they make an accurate tempo map, start from the rhythm foundation, and then go on to bass, guitars, strings and wind instruments, keyboards and vocals. A different duo, who recreate parts of songs, also say that they use a tempo map and start building from the drums.
- **Exceptions and caveats:** When some instruments are played live, another way is to record them first along with the reference and then build up from the drums. When the song has a distinctive sound that is its face, there is also advice to finish that sound first. The order can also change with what the person in charge is good at, for example by putting the guitars in early.
- **What to check:** Before you wrote down the notes, did you check at the start, around the middle and at the end of the song that the click and the reference do not sound doubled?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S006](sources.md#s006) (practitioner's account), [S059](sources.md#s059) (practitioner's account), [S076](sources.md#s076) (commentary)
- **See also:** [A3](process.md#a3), [A10](process.md#a10)

### B10

**If the original is a synthesizer sound, make it with a synthesizer that lets you change the movement of the volume and the filter (the part that cuts high components and others) yourself. For the sound of a live instrument, take a sampled instrument, recorded from the real one, as the first candidate, and look into the original model and era as well to narrow down the candidates.**

- **Why:** The maker of a DAW explains that subtractive synthesizers are not good at imitating real instruments, and that instruments that use recordings sound much more real. People who recreate parts of songs say that songs built mainly on synthesizers could be made with synthesizers alone, but that brass and strings cannot be done with programming (MIDI), except when they are hidden in the background. An instrument made of recordings needs separate recordings for each way of playing.
- **Exceptions and caveats:** If the original song made the sound with samples, a sampled instrument can be closer (inference). Do not hold on too tightly to having the same model. A specialist in re-recording says that the result can match even with equipment different from the original. For live instruments, another way is to layer a real performance on top of the programming.
- **What to check:** Is the reason for choosing a candidate written as the result of a listening comparison with the reference, and not as its name? Did you look into the era and the model of the original?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S072](sources.md#s072) (vendor documentation), [S059](sources.md#s059) (practitioner's account), [S019](sources.md#s019) (practitioner's account), [S106](sources.md#s106) (commentary)

## Making one sound similar

### B3

**The big clues for whether sounds seem similar are the attack time (how long the sound takes to rise) and the brightness. Match the whole first stretch in which the sound grows, not only the momentary click at the very start, and also look at how the volume changes after that.**

- **Why:** In an experiment where people rated how similar sounds were, the attack time, the brightness (spectral centroid = the center of weight of the components of the sound) and the fine arrangement of the components had a clear effect. In a different experiment, where people identified instruments, removing only the fast components at the onset lowered the correct answers by only about 6 points, while moving the part they heard from the onset to the middle lowered them by about 25 points (10 kinds of instruments, identified from snippets of 64 milliseconds).
- **Exceptions and caveats:** Matching the onset alone is not enough. In one experiment, sounds with the onset removed were still rated almost the same for similarity as the original sounds. For percussion, the time until the sound dies away and the amount of noise are clues too. All of the studies used sounds played one at a time, and none tested sounds mixed into a song.
- **What to check:** Did you put the reference and your own sound side by side one note at a time, and compare the attack time and the brightness of the onset separately? Did you pass it on the average components of the sound alone?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S077](sources.md#s077) (research), [S078](sources.md#s078) (research), [S079](sources.md#s079) (research), [S080](sources.md#s080) (commentary)

### B4

**Split the length of a sound into "note length (gate = from pressing a key until letting it go)" and "release (the time until the sound dies away after the key is let go)", and set them separately. In each part, also check that the gap before the next sound is the same as in the reference. Do not decide the length in the reference from only 1 place in the separated sound: measure several places that repeat, and confirm by listening to the original song (B18).**

- **Why:** In a synthesizer, the release begins only when the key is let go, so the two are different settings. The length of a sound is also tied to the feel of the playing: guitarists who were asked to play laid back, behind the beat, tended to play their sounds longer and darker. "long note + short release" and "short note + long release" may sound alike, but a difference appears in places where the speed or the sequence of notes changes (inference).
- **Exceptions and caveats:** With a sound that plays to its end once it is triggered (often the case for percussion), shortening the note may not change the length. A sound whose sustain (the level while the key is held) is 0 dies away partway even if you keep holding the key.
- **What to check:** Are the note length and the release value written down separately? Did you compare the gap from the end of a sound to the next sound between the reference and your own sound?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S081](sources.md#s081) (vendor documentation), [S082](sources.md#s082) (vendor documentation), [S083](sources.md#s083) (research), [S084](sources.md#s084) (practitioner's account), [S085](sources.md#s085) (commentary)
- **See also:** [B12](#b12)

### B5

**For the filter (the part that cuts high components and others of a sound), match not only how far it opens but also how it moves. Divide 1 sound into onset, middle and end and compare the brightness, and also check whether it gets brighter when it is played hard.**

- **Why:** A sound-design writer explains that a brass-like synthesizer sound can be recognized by its movement: brightest at the onset, then quickly settling down. The depth of the filter, the time it takes to settle and the value while the sound is held affect each other, so one of them alone does not decide the sound. Many real instruments get brighter the harder they are played. Comparing in 3 sections is a proposal of this document (inference).
- **Exceptions and caveats:** It is not needed for a simple sound without movement. In the experiment on similarity, the change of the components over time was a weaker clue than the attack and the brightness, and its effect varied when many other elements changed as well. Match the 2 clues in [B3](#b3) first.
- **What to check:** Did you compare the brightness separately at the onset, middle and end of the same sound? Did you compare with both soft and hard notes?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S073](sources.md#s073) (practitioner's account), [S077](sources.md#s077) (research), [S086](sources.md#s086) (vendor documentation), [S087](sources.md#s087) (commentary), [S088](sources.md#s088) (research)

### B6

**When 1 sound does not come close, suspect a layer of 2 or more sounds, and think of "the sound that makes the onset" and "the sound that makes the sustain" separately. Line up the starts when you want them heard as 1 sound. Shift the attacks on purpose when you want the sound to change partway.**

- **Why:** There is an experiment in which whether separate sounds were heard as one depended strongly on the offset between their starts and on how long they overlapped. The people who recreate parts of songs also say that they reproduced a chord sound of unknown origin by layering guitar and piano. Some producers layer the low part of a bass separately from the part that makes the attack and the texture.
- **Exceptions and caveats:** If the original is 1 sound, each added layer can take you further away (inference). Match with 1 sound first, put into words what is missing, and only then add (inference).
- **What to check:** Is the role of each added sound (onset, sustain, low end and so on) written in words? Did you compare before and after adding it at the same level? Is it decided whether the starts are lined up or shifted?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S089](sources.md#s089) (research), [S059](sources.md#s059) (practitioner's account), [S090](sources.md#s090) (practitioner's account), [S091](sources.md#s091) (practitioner's account), [S080](sources.md#s080) (commentary)

### B7

**A sound that is wide from left to right may be made inside the instrument or an effect, and not with pan (the knob that sets the left-right position). Before you match it, work out which of these it is: several voices with shifted pitch spread to the left and right, chorus, a short echo, a reverb that spreads left and right, or the same performance recorded 2 times.**

- **Why:** Synthesizers have a function that widens a sound by sending voices with shifted pitch to the left and right edges. A sound seems wide because it has components that move in opposite directions on the left and the right, and those components disappear in mono (left and right mixed into one). The list of candidates, and the order "work out the mechanism first", are a summary made by this document (inference).
- **Exceptions and caveats:** It is not needed for a sound that sits at 1 point in the center. The maker of a DAW explains that the lead vocal, solos, drums and bass are often placed in the center. If a sound already has a left and a right, a pan of the kind that has 2 positions can place left and right separately ([S094](sources.md#s094)).
- **What to check:** Did you compare how the level and the sound of the reference change in mono with how your own sound changes? Is it written down what makes the width?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S092](sources.md#s092) (vendor documentation), [S093](sources.md#s093) (vendor documentation), [S094](sources.md#s094) (vendor documentation), [S095](sources.md#s095) (research), [S096](sources.md#s096) (commentary), [S087](sources.md#s087) (commentary)

### B8

**Measure and match echo, reverb and release (how the sound dies away after the key is let go) as different things. Begin by switching off the reverb that the instrument comes with, then match the spacing of the echoes, the number of repeats, whether each repeat gets darker, and the length of the reverb, one at a time.**

- **Why:** Adding echo or reverb to a sound with a long release easily makes it cluttered. The people who recreate parts of songs say that they work out the length of the reverb by ear and match it exactly to the reference. Candidates for the echo can be calculated: 60000 ÷ BPM (the number of beats in 1 minute) × note length (quarter note = 1, dotted eighth = 0.75, eighth = 0.5) = milliseconds. This only divides 1 minute = 60000 milliseconds, and it holds when the BPM is counted in quarter notes.
- **Exceptions and caveats:** Echo does not always fit the tempo. An echo effect can also have a value that moves it away from the beat on purpose. Take the calculated value as a starting point, and make the final decision by a listening comparison with the reference. Echoes from old equipment or set by hand often do not fit exactly (inference). There is no fixed rule for when to add echo and reverb. Switch them off only while you match the dry sound. If removing something makes it a different sound, bring it back after matching and decide it at the sound-design stage as part of that sound ([B26](#b26)). The room reverb shared by everything stays provisional until the mix.
- **What to check:** Is it written down that the reverb inside the instrument was switched off? Did you record the spacing, number and brightness of the echoes and the length of the reverb as separate values?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S059](sources.md#s059) (practitioner's account), [S097](sources.md#s097) (vendor documentation), [S098](sources.md#s098) (vendor documentation), [S090](sources.md#s090) (commentary), [S087](sources.md#s087) (commentary), [S099](sources.md#s099) (commentary), [S100](sources.md#s100) (commentary)

### B9

**For a sound that lacks overtones (components at whole-number multiples of the original pitch), try light distortion. After adding it, bring the level back to what it was before you compare.**

- **Why:** Distortion creates components that were not in the original sound. An equalizer (a tool that changes the volume of each component) only raises or lowers a component and cannot create one that is missing (inference: explained from how the tool works). People tend to find louder sounds better, so the comparison is not correct unless the levels are matched. Compression (holding down loud sounds to narrow the difference between loud and soft) also changes the shape of the onset, so it becomes part of sound design.
- **Exceptions and caveats:** With too much of it, the original sound and the weight of the low end are lost. In that case, one way is to leave the original sound as it is and layer a distorted copy with its low part cut off. It is not needed for a sound that has enough high components from the start (inference). Use it when the high components are still lacking after you match the levels and compare the same parts with each other. If each part is close and only the density of everything together is different, leave it for later as in [B25](#b25) (inference).
- **What to check:** Did you compare before and after the distortion at the same level? Did the low end lose weight?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S101](sources.md#s101) (vendor documentation), [S102](sources.md#s102) (research), [S103](sources.md#s103) (commentary), [S104](sources.md#s104) (commentary), [S105](sources.md#s105) (commentary)
- **See also:** [C22](vocal-mix-listening.md#c22)

## Drums, bass and guitar

### B11

**For drums, compare each single hit with the reference by "pitch, length, onset and noise component", and fix only the elements that are not similar. Match the levels when you compare. When you layer 2 sounds, check that the direction and the position of their waves agree.**

- **Why:** An electronic bass drum is made from a low wave, the length until it dies away and the movement of the pitch at the onset, and a snare is made from a combination of a pitched part and noise. The bass drum of a famous drum machine raises its pitch by 1 octave or more only for about 6 milliseconds at the onset. This is too short to be heard as a change of pitch, but the attack feels sharper. In listening comparisons of percussion too, the time to die away and the amount of noise were the clues. The division into 4 is a summary made by this document (inference).
- **Exceptions and caveats:** When the compression of the whole kit or the room reverb is the character of the sound, matching single hits does not make it similar (inference). Match it at the point where all the drums are gathered.
- **What to check:** Did you listen to your hit and a prominent hit of the reference in turn, at the same level? Is it written down which of the 4 elements you fixed? When you layered sounds, is the low end thinner than with 1 sound?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S107](sources.md#s107) (vendor documentation), [S108](sources.md#s108) (vendor documentation), [S109](sources.md#s109) (research), [S110](sources.md#s110) (practitioner's account), [S080](sources.md#s080) (commentary), [S111](sources.md#s111) (commentary), [S076](sources.md#s076) (commentary)
- **See also:** [C22](vocal-mix-listening.md#c22), [D7](basics.md#d7)

### B12

**Check 3 aspects of the bass part. Listen for note lengths and gaps, the level balance when the bass and kick drum overlap, and the overtones audible on small speakers (components at integer multiples of the fundamental frequency). Set note lengths and gaps before fine-tuning the tone.**

- **Why:** The low part of a bass drum is easily hidden by low sounds that play at the same time. To avoid this, people often use a method that takes the bass drum as a cue and lowers other sounds for a moment (sidechain). Small speakers have trouble producing low sounds, but when there are overtones, the ear fills in the original low sound. The order "length first, sound later" is a proposal of this document (inference).
- **Exceptions and caveats:** For a low sound that is held without a break, look at how it overlaps with the bass drum before you look at the gaps (inference). In songs meant to be played on large speakers, the bass is sometimes made of low components only, on purpose. Some songs use the lowering by the bass drum in a big way, as a swaying effect. How to measure the length is in [B4](#b4).
- **What to check:** Did you compare the position where the sounds end with the reference? Where the bass and the bass drum play together, does one of them disappear? Can you follow the movement of the bass on small speakers?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S102](sources.md#s102) (research), [S112](sources.md#s112) (research), [S103](sources.md#s103) (commentary), [S085](sources.md#s085) (commentary), [S113](sources.md#s113) (commentary)
- **See also:** [B4](#b4)

### B13

**For a programmed guitar, first decide how close to a real one you want to get. To get close, put in chord shapes that can be held on a guitar, a time offset for each string, an order that is reversed between down-strokes and up-strokes, and a strength for each string, and do not sound the notes of a chord at the same moment.**

- **Why:** Writers on programming and reviews of instruments name the guitar as one of the instruments that are hardest to make sound real. There is only 1 example of the size of the offset. A writer measured their own slow stroke (the movement of strumming the strings) at BPM 120, and it took about 120 milliseconds from the first note to the last, and about 24 milliseconds on average between neighboring notes. It is an example of 1 time by 1 person, so when you can measure the reference, use that instead. When the strings are played from the bottom, the order is reversed.
- **Exceptions and caveats:** For a guitar that plays quietly in the background, is strongly processed or is cut short, programming can be enough (inference; for brass, there is an account that programming is enough when it is hidden in the background). Some dedicated instruments were praised for how they imitate playing techniques, but even that review does not go as far as calling them a replacement for the real thing. For a melody that stands in front, asking someone who can play it can be faster (inference). The offset between strings comes from the order in which the hand moves across them, and is not a random offset. Put it in to match the reference when you can hear that offset in the guitar of the reference. Do not put it in when everything in the reference sounds at the same moment ([B14](#b14)).
- **What to check:** Is the chord a shape that can really be held on 6 strings? Is the order of the notes reversed between down-strokes and up-strokes? Is it written down whether the offsets were measured from the reference or taken from a guideline?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S084](sources.md#s084) (practitioner's account), [S114](sources.md#s114) (practitioner's account), [S059](sources.md#s059) (practitioner's account), [S115](sources.md#s115) (commentary), [S106](sources.md#s106) (commentary)

## Timing offsets and strength

### B14

**Do not add "human-like offsets" that are not in the reference to a song made by machine. Measure the reference first, and check whether everything lines up exactly or there is a fixed sway (swing = delaying the off-beat notes in a regular way). If you do add something, use swing and dynamics before random offsets.**

- **Why:** In an experiment with professional performances, the version that was lined up exactly and the version that kept the small offsets of the original performance were rated about equally high for groove, and the version with exaggerated offsets was rated lower. A designer of drum machines says that once the swing and natural dynamics are right, exact timing is best, and that random offsets have rarely felt good. In electronic music, there is an example where everything down to the small notes is placed exactly and the dynamics are added in another way.
- **Exceptions and caveats:** When the reference is a live performance or played by hand, copy the offsets of the reference instead of shifting at random. The songs in the experiment were swing and funk, and electronic music was not tested. The ratings also changed with the experience of the listeners and the kind of song. The only thing this item stops is random offsets added without examining the reference. You may copy the guitar offsets that you hear in the reference ([B13](#b13)).
- **What to check:** Where offsets were added, is the value measured from the reference written down? Did you use the "humanize" function of the DAW (music production software) without measuring?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S116](sources.md#s116) (research), [S117](sources.md#s117) (practitioner's account), [S102](sources.md#s102) (research), [S086](sources.md#s086) (vendor documentation), [S118](sources.md#s118) (commentary)
- **See also:** [B35](#b35)

### B15

**Match a sound that rises slowly by "the beat you hear", and not by the position of its start on the screen. After you line up the starts of the notes, check by ear that it sits on the beat, and check the position again when you change to another sound.**

- **Why:** The start of a sound and the position that is felt as the beat are not the same. The slower the attack and the longer the sound, the later the felt position, and the wider its range. The averages in an experiment (people lined up artificial sounds with a click) were about 4 milliseconds late for short sounds and about 9 milliseconds late for long sounds with a fast attack, and about 13 milliseconds late for short sounds and about 25 milliseconds late for long sounds with an attack of 50 milliseconds (the lengths were 100 and 400 milliseconds).
- **Exceptions and caveats:** For a short sound with a fast attack, the position of the start and the position you hear are almost the same. The sounds in the experiment had attacks of up to 50 milliseconds, and how many milliseconds a slower pad (a chord sound that is held for a long time) is offset was not tested. Do not use the values as they are; match by ear. The felt position can also move when compression has changed the onset.
- **What to check:** For parts with a slow attack, is there a record that the beat was checked by ear? Did you check again after changing the sound?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S119](sources.md#s119) (research), [S102](sources.md#s102) (research)

### B16

**Velocity (the strength number that a MIDI note carries) is not volume. When you change the instrument, compare again by the level and the brightness of the sound that comes out. Do not say "the dynamics match" just because you copied the same numbers.**

- **Why:** The MIDI standard does not define how this number should sound. In a paper that measured 7 instruments, the difference between the softest and the loudest sound varied by 60 dB or more between the instruments (measured in 2006). Even within the same instrument, the difference varied with the sound. This number often moves not only the volume but also the brightness.
- **Exceptions and caveats:** Within the same sound and the same settings of the same instrument, you may compare by the numbers. In electronic music, there are also parts in which every note has the same strength.
- **What to check:** After you changed the instrument, did you compare the actual levels of a soft, a medium and a hard note? Did you also look at how the brightness changes?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S120](sources.md#s120) (research), [S086](sources.md#s086) (vendor documentation), [S102](sources.md#s102) (research)

## Handling separated sound

### B17

**Treat sound separated from a finished song (stems) as "estimated sound", and not as the original tracks. Next to every value taken from a stem, write how far it can be trusted.**

- **Why:** Separation causes both leakage from other sounds and missing or changed parts of the sound. A guide to how far to trust it (the grades are inference): (1) Position and pitch of prominent sounds = high. (2) Sharpness of the onset = medium. There are examples where it becomes rounded or hollow. The sound of cymbals changes easily. (3) High components of the bass = medium to low. They sometimes move into "other". (4) Left-right position made by a level difference = medium to high. In ordinary songs, the median error was 0.05 to 0.24 dB. Width made by a time difference breaks easily. (5) The end of a sound and the tail of the reverb = low. (6) Quiet sounds and sounds in the background = low (inference; there is no direct source). (7) The exact level of a part = medium to low (inference). In strongly compressed songs, the separation score fell by 0.12 to 0.85 dB on average, and by up to about 2.5 dB for drums. However, when the input level was matched, the average drop shrank to 0.08 to 0.26 dB.
- **Exceptions and caveats:** When there are officially distributed recordings of each part. When stems are added together, they return to a sound close to the original song, but this does not mean that each of them is correct. The values for the left-right error hold for the methods that were measured, not for every program that splits sound.
- **What to check:** Do the values taken from stems have a mark for how far they can be trusted? Did you also check the low ones in the original mixed song?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S121](sources.md#s121) (research), [S122](sources.md#s122) (research), [S123](sources.md#s123) (research), [S124](sources.md#s124) (research), [S061](sources.md#s061) (practitioner's account), [S125](sources.md#s125) (vendor documentation), [S126](sources.md#s126) (commentary)
- **See also:** [A32](process.md#a32)

### B18

**When you measure, doubt the end of a sound more than its start or its pitch. When you decide a length as a number, measure many places where the same shape repeats, use the median (the middle value), and also check it in the original mixed song. Write the end of the note and the tail of the reverb separately.**

- **Why:** Automatic transcription scores drop when the evaluation includes note endings. The F1 score accounts for both missed and false detections. On a 100-point scale, a 2018 study of piano recordings reported 82.29 for onset and pitch and 50.22 when note endings also counted. In a 2022 study, the same change in criteria reduced the score from 96 to 84 for piano and from 76 to 57 for synthesized multi-instrument music. Both studies measured audio before separation. Separation may also truncate note tails (inference). Using the median is a suggestion from this guide (inference).
- **Exceptions and caveats:** A sound that is cut short in a place where nothing else plays around it (inference). Some studies do not score the ends of drums, because they have no meaning as notes. "Correct" in these scores is judged with a margin: the offset may be up to 50 milliseconds or 20% of the length of the sound, whichever is larger.
- **What to check:** Does the value for the length of a sound come with the number of places measured and a mark that it was checked in the original song? Is the tail of the reverb counted in the length of the note?
- **Agreement across sources:** one school. **Type of evidence:** partly inference
- **Sources:** [S127](sources.md#s127) (research), [S128](sources.md#s128) (research), [S129](sources.md#s129) (research), [S130](sources.md#s130) (research), [S131](sources.md#s131) (research), [S132](sources.md#s132) (commentary)
- **See also:** [B19](#b19)

### B19

**When a stem (the sound of one instrument, separated from a finished song) makes you feel that "there is no sound", "it is short" or "it is weak", confirm it by listening to the same place in the original song. Also switch between the sum of all the stems and the original song and compare them by ear.**

- **Why:** Separation tools sometimes put the sound of an instrument into a different stem. Extra sounds and missing sounds can also appear. In listening tests too, separated sound was rated lower than the real isolated sound.
- **Exceptions and caveats:** Even if the sum is the same as the original song, it is not evidence that the separation is correct. The total stays the same even when sounds have been swapped between stems (inference).
- **What to check:** When it was judged that "this sound is not there" or "this sound is short", is there a record of listening to the same place in the original song?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S121](sources.md#s121) (research), [S061](sources.md#s061) (practitioner's account), [S133](sources.md#s133) (practitioner's account)
- **See also:** [A32](process.md#a32), [B18](#b18)

### B20

**When you compare your own sound with a stem in detail and are not sure, separate your own song with the same tool as well, and compare stem with stem.**

- **Why:** The artifacts (the damage left by separation) then go into both sides, and not only one. This makes it harder to mistake an artifact for a difference in sound (inference).
- **Exceptions and caveats:** How the artifacts appear changes with the content of the song, so they do not disappear completely (inference). It is not needed at the stage of fixing large differences that you can clearly hear (inference).
- **What to check:** Before you fixed a small difference in sound, how did you confirm that the difference is not "an artifact of separation"?
- **Agreement across sources:** one school. **Type of evidence:** partly inference
- **Sources:** [S133](sources.md#s133) (practitioner's account), [S121](sources.md#s121) (research)

## Listening comparisons and measuring

### B21

**Before you compare 2 sounds by ear, match the loudness of the same section. The same goes for comparing before and after processing. The loudness can be measured with a LUFS meter (LUFS = a unit of volume adjusted to how the human ear perceives it).**

- **Why:** People tend to find the louder one better. In an experiment, a lightly compressed, louder sound was preferred while the loudness was different, and this advantage disappeared when the loudness was matched.
- **Exceptions and caveats:** When you check whether the level of a part is right, match only the loudness of the whole song and leave that part as it is (inference). Differences between people are also large.
- **What to check:** Do the steps for the listening comparison say which section was matched, with which meter, and to what value?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S134](sources.md#s134) (research), [S054](sources.md#s054) (standard or official rule), [S135](sources.md#s135) (vendor documentation), [S136](sources.md#s136) (vendor documentation), [S137](sources.md#s137) (commentary)
- **See also:** [C22](vocal-mix-listening.md#c22)

### B22

**Compare short sections of the same place, lined up in position, by switching between them without a pause. Follow C23 for the length of the section and C27 for how long to listen without a break. If you can hide which one is the reference, hide it.**

- **Why:** The memory of a sound does not last long, so the standard asks for a procedure that relies only on short-term memory. If you know the answer, bias gets in (inference).
- **Exceptions and caveats:** The standard is for specialist tests that find small flaws in audio equipment. Applying it to listening comparisons in music making is inference. The flow and the build-up of a song cannot be judged without listening all the way through (inference).
- **What to check:** Are the sounds for the comparison cut short from the same place, in a form that lets you switch at once? Are there breaks?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S054](sources.md#s054) (standard or official rule), [S138](sources.md#s138) (practitioner's account), [S057](sources.md#s057) (commentary)
- **See also:** [C23](vocal-mix-listening.md#c23)

### B23

**Use numbers to "find the places that differ", and decide by ear whether it is similar enough. Decide before you start which differences you will fix and where you will stop.**

- **Why:** A calculated measure looks at only some properties of a sound. In a study on matching synthesizer sounds, the ranking by numbers and the ranking by ear mostly agreed, but sometimes they did not, and the numbers were not considered a replacement for listening. If you keep comparing with the reference without deciding where to stop, you fix too much.
- **Exceptions and caveats:** For things that have a single answer, such as the pitch of a sound, the number of notes or the length of an export, you may decide pass or fail by numbers (inference).
- **What to check:** Were "fix it if the difference is this big" and "stop here" written down before measuring? Is there a place where "similar" was decided by numbers alone?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S088](sources.md#s088) (research), [S124](sources.md#s124) (research), [S139](sources.md#s139) (vendor documentation), [S096](sources.md#s096) (practitioner's account), [S137](sources.md#s137) (commentary)
- **See also:** [B35](#b35), [C31](vocal-mix-listening.md#c31)

### B24

**Make the final decision on a sound or an equalizer while the other parts play along. Play a part alone (solo) only for things such as finding the cause of an unpleasant sound.**

- **Why:** Sounds hide each other, so a sound that is good alone is not always good in the whole. A sound that is not pleasing alone can also be useful in the whole.
- **Exceptions and caveats:** In places where only that part plays (such as an intro), the sound also needs to be similar on its own (inference). When you look for what differs from the reference, you may compare the same parts one by one ([A11](process.md#a11)).
- **What to check:** Was "it is similar" or "it got better" decided by listening to everything together?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S140](sources.md#s140) (practitioner's account), [S138](sources.md#s138) (practitioner's account), [S018](sources.md#s018) (practitioner's account), [S141](sources.md#s141) (commentary)
- **See also:** [A11](process.md#a11)

### B25

**Do not forget that a commercial song has already been through mastering (the final finishing). Differences in density and power that remain after you match the loudness may be differences in the finishing, so do not try to fill them at once with the sound design of the parts.**

- **Why:** Finishing often uses a limiter (a tool that puts a ceiling on the volume). In an analysis of 7200 songs, 65% of the songs later than 1994 were estimated to have a limiter working by more than 3 dB. In a listening experiment, a strong limiter on the whole after mixing was disliked.
- **Exceptions and caveats:** If the pumping (the volume swaying up and down) caused by compression on the whole is itself a feature of the song, put in provisional compression early and check. Some differences come from the arrangement, the performance or the recording, so the finishing is not always the only cause. If the high components are lacking even when you compare the same parts with each other, take it as a difference in sound design, not in finishing, and try [B9](#b9) (inference).
- **What to check:** Before you fixed a difference from the reference, did you consider whether it comes from the finishing?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S142](sources.md#s142) (research), [S143](sources.md#s143) (research), [S144](sources.md#s144) (practitioner's account), [S137](sources.md#s137) (commentary)

## Connecting to the mix

### B26

**Effects that make it a different sound when you remove them (strong distortion, movement of the filter, echo that fits the tempo, sidechain pumping and so on) go in at the sound-design stage. The shared room reverb, the final levels and the overall finishing are left for later. This division is inference. Sidechain means using one sound as a cue to lower another sound.**

- **Why:** Compression and sidechain change the shape of the attack of a sound. For this reason, the position of the beat you hear is likely to change too. In songs where the effects are about as important as the instruments, it is hard to decide levels and sounds without the effects.
- **Exceptions and caveats:** With live instruments and rock, many people also leave the effects as late as possible. When you ask someone to mix for you, leave the essential effects in when you hand the files over, and keep any reverb you are unsure about separate. Ask what they prefer first.
- **What to check:** For each effect, is it written down whether it "goes in with the sound design" or "is left for the mix", and why?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S102](sources.md#s102) (research), [S100](sources.md#s100) (practitioner's account), [S145](sources.md#s145) (practitioner's account), [S034](sources.md#s034) (standard or official rule)

### B27

**Move back and forth between sound design and mixing. During sound design too, keep provisional levels and left-right positions close to the reference, and decide the final values again after the vocals are in.**

- **Why:** Mixing is work in which fixing one thing changes another, and no setting is settled until the end. There is also a study saying that the first levels and left-right placement affect the result.
- **Exceptions and caveats:** When you share the work with other people, it is safer to decide a point where "the sounds are settled here" and the conditions for going back (inference).
- **What to check:** When you decided on a sound, were the level and the left-right position at provisional values close to the reference? Is there a step for deciding again after the vocals are in?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S146](sources.md#s146) (research), [S100](sources.md#s100) (practitioner's account), [S018](sources.md#s018) (practitioner's account), [S138](sources.md#s138) (practitioner's account)

### B28

**Put compression on the whole song in early if it is strong enough for the pumping to be heard, and near the end if it only lightly holds things together. Sidechain pumping is decided by the depth of the effect, the speed of the return and the length of the cue sound, so match these 3 to the reference.**

- **Why:** Compression on the whole changes the balance of the levels. The earlier you put it in, the more often you go back to the compression settings, and the later you put it in, the more you fix the levels.
- **Exceptions and caveats:** Some people always put it in from the start, and some put nothing in until the end. If you are not sure, keep a version without compression as well. What may go in early here is compression that makes pumping or cohesion. The tool for making things louder (a limiter) is switched off while you make mixing decisions, and taken out of the export that you hand over ([C15](vocal-mix-listening.md#c15)).
- **What to check:** Is it decided when the compression on the whole goes in, and why? For the pumping, did you compare not only the depth but also the speed of the return and the length of the cue?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S144](sources.md#s144) (practitioner's account), [S018](sources.md#s018) (practitioner's account), [S138](sources.md#s138) (practitioner's account), [S147](sources.md#s147) (practitioner's account), [S148](sources.md#s148) (commentary)

### B29

**Do not let the final output and the exports go over 0 dBFS (the digital upper limit). Match the levels of the tracks to 1 standard that you have chosen. An often used guide is around -18 dBFS, but it is not a rule.**

- **Why:** Today's DAWs (software for making songs) hardly ever distort internally. But the sound does distort when it goes over the limit at the output. Effects that imitate old equipment change their sound with the level that goes in, so they are easier to handle when the levels at the input are the same.
- **Exceptions and caveats:** Some people take -18 as "the average level" and others as "the loudest moment", and the meaning is different. Decide first which of them you measure. The maker of a DAW writes that it is not a problem if a track along the way lights up red, as long as the output is protected. The meaning of each number is in the table in [D6](basics.md#d6).
- **What to check:** Is it written down whether the number of your standard is the average or a moment? Does the loudest moment of the exported file go over 0 dBFS?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S149](sources.md#s149) (vendor documentation), [S150](sources.md#s150) (standard or official rule), [S151](sources.md#s151) (standard or official rule), [S152](sources.md#s152) (practitioner's account), [S105](sources.md#s105) (commentary)
- **See also:** [D6](basics.md#d6)

### B30

**Make a group for each kind of similar instruments, such as drums, bass, synthesizers and guitars. Share the common room reverb by sending to the same reverb with a send (a way to send part of a sound down another path). A reverb that is a feature of only one sound may be made separately.**

- **Why:** You can change the level and the processing together. When separate sounds are sent to the same reverb, they easily sound as if they play in the same place. You can switch the effects on and off all at once and compare.
- **Exceptions and caveats:** There are also well-known engineers who use a different reverb for each sound. In electronic music, first check whether the reference sounds like 1 room (inference).
- **What to check:** Is there a list that shows which group and which reverb each track is sent to?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S153](sources.md#s153) (vendor documentation), [S154](sources.md#s154) (research), [S100](sources.md#s100) (commentary), [S087](sources.md#s087) (commentary)
- **See also:** [C14](vocal-mix-listening.md#c14)

### B31

**When you have made a sound that is wide from left to right, play only that sound and listen while you switch between stereo and mono (left and right added into 1). If the level and the sound change a lot, and it is an important melody, make it again.**

- **Why:** Components whose waves point in opposite directions on the left and the right cancel each other out when they are added. Ways of widening with a time difference of about 5 to 35 milliseconds are affected especially strongly. The meter for the whole does not show the problems of single sounds.
- **Exceptions and caveats:** If a decorative sound only gets a little weaker, it is usually not a problem. If the reference gets weaker in the same way, you may match that (inference).
- **What to check:** For each widened sound, is there a record that you checked how it sounds in mono? Which sounds would be a problem if they disappeared?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S155](sources.md#s155) (vendor documentation), [S156](sources.md#s156) (vendor documentation), [S096](sources.md#s096) (practitioner's account), [S157](sources.md#s157) (commentary), [S158](sources.md#s158) (practitioner's account)
- **See also:** [D7](basics.md#d7)

## Features of a DAW

DAWs have similar features under different names. The sources of these 4 items are the manuals of several DAWs, and accounts of people who use them. That yours behaves the same way is an inference: read its manual first.

### B32

**Choose the way of going back by its purpose. Versions kept inside one track are for trying other notes or arrangements, versions of the whole project are for keeping a different mix or settings, freezing a track is a temporary change to audio that is easy to undo, and turning a track into sound in its place is for making an audio file.**

- **Why:** Versions inside one track can share the settings and the plug-ins. Then they cannot be used for a listening comparison of sounds (inference). Turning a track into sound can lose the original notes and settings, and you need to undo to get them back.
- **Exceptions and caveats:** Freezing can be impossible for an instrument that has several outputs or for a group, and it can leave the effects out. The point at which the sound is taken also differs: before or after the effects, before or after the volume. If you compare only 2 sounds, duplicating the track can be enough too (inference).
- **What to check:** Are you comparing versions of a sound inside one track, although they share the settings? Before you turned a track into sound, did you keep a version you can go back to?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S159](sources.md#s159) (vendor documentation), [S160](sources.md#s160) (vendor documentation), [S161](sources.md#s161) (vendor documentation), [S162](sources.md#s162) (vendor documentation), [S163](sources.md#s163) (vendor documentation), [S272](sources.md#s272) (vendor documentation), [S273](sources.md#s273) (vendor documentation), [S274](sources.md#s274) (vendor documentation), [S275](sources.md#s275) (vendor documentation)
- **See also:** [A19](process.md#a19), [C10](vocal-mix-listening.md#c10)

### B33

**Check the routing when grouping tracks. A folder used only to organize the display leaves the signal path unchanged. If the tracks feed 1 shared bus, apply compression or distortion to the parent track receiving that bus to process the whole group.**

- **Why:** If you do not know the path, you cannot tell the cause of "the effect does not work", "only the reverb remains" or "one side is quiet" (inference).
- **Exceptions and caveats:** A DAW can have only one of the 2 kinds. A group with a bus can become a mere folder when its tracks are sent to another output. When you take a track out of a group with a bus, its output can change. If you send a track in the group to another output, the effects of the parent stop working on it. A send can take the sound after or before the volume, and one that takes it before keeps sending even when you turn the volume down. The knob on a stereo track can be a balance (how the left and right volumes compare) or one that moves the sound together with its width.
- **What to check:** When an effect does not work, is there a procedure for checking the output, the kind of send and the kind of knob in order?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S164](sources.md#s164) (vendor documentation), [S165](sources.md#s165) (vendor documentation), [S166](sources.md#s166) (vendor documentation), [S167](sources.md#s167) (vendor documentation), [S276](sources.md#s276) (vendor documentation), [S277](sources.md#s277) (vendor documentation)

### B34

**When you import the reference track or stems, look first at the settings that stretch sound or follow its tempo, and turn them off. For exports used in comparisons, turn the automatic adjustment of the level off and include everything up to the end of the reverb.**

- **Why:** With such a setting on, the imported sound stretches and shrinks to fit the tempo of the song. The setting can be on from the start. If the reference changes, all the comparison work after that is off (inference). The automatic adjustment changes the level of the export by itself. An export can also leave out the end of the reverb.
- **Exceptions and caveats:** Importing can also have a setting that cuts the start of the sound to match the first beat. Including the reverb can make the file too long when there is a plug-in for finishing, so in that case decide the end position by hand. When you want to fit a song with a swaying tempo to the grid, use the stretching.
- **What to check:** After importing, did you check that the length of the reference is the same as that of the original file? Are the export settings recorded?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S168](sources.md#s168) (vendor documentation), [S169](sources.md#s169) (vendor documentation), [S278](sources.md#s278) (vendor documentation), [S279](sources.md#s279) (vendor documentation), [S280](sources.md#s280) (vendor documentation), [S281](sources.md#s281) (vendor documentation)
- **See also:** [C15](vocal-mix-listening.md#c15)

### B35

**Use the features that match things automatically for drafts and checks, and do not take their result as the answer as it is. Each has a set range it is good at: an EQ that matches 2 sounds handles only the average components of a sound, a feature that turns a melody into notes 1 note at a time, and drum replacement 1 or a few kinds of drum.**

- **Why:** Each of them handles only some properties of a sound, and none of them tells you when there is a mistake (inference). A maker also writes that you should play the result together with the original recording to check it.
- **Exceptions and caveats:** An EQ that matches does not match differences in dynamics, and it cannot create overtones that were not there. A tool for automatic mastering goes on the output of a new project that contains only the 1 exported file of the mix ([C21](vocal-mix-listening.md#c21); this division of use is inference), and the loudness that it aims at is not always the best. With drum replacement, deleting extra hits is easier than adding missing ones, so pick up slightly too many. Notes that begin softly can be missed, and other instruments in the same recording can be picked up as notes. A feature that makes notes sound "human" changes position, strength and length at random, so do not use it on parts copied from the reference (inference; [B14](#b14)).
- **What to check:** Did you play the automatic result together with the original sound to check it? Did you use a feature outside the range it is good at?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S139](sources.md#s139) (vendor documentation), [S172](sources.md#s172) (vendor documentation), [S173](sources.md#s173) (vendor documentation), [S111](sources.md#s111) (practitioner's account), [S174](sources.md#s174) (vendor documentation), [S175](sources.md#s175) (vendor documentation), [S177](sources.md#s177) (vendor documentation), [S179](sources.md#s179) (practitioner's account), [S282](sources.md#s282) (vendor documentation)
- **See also:** [B14](#b14), [B23](#b23), [C18](vocal-mix-listening.md#c18)

## Where experts disagree

### Should the starts of 2 layered sounds be lined up, or may they be shifted

- The more the starts line up and the longer the overlap, the more they are heard as 1 sound (research with short sounds made for the experiment) ([S089](sources.md#s089))
- Layering 2 sounds with different attack times makes the sound change partway and become interesting (a sound-design writer) ([S090](sources.md#s090))

**How to choose:** Listen to the reference and decide. If it sounds like 1 sound, line up the starts. If it sounds as if another sound comes in partway, shift the attacks.

### Is similarity decided by the onset or by the whole sound

- When the task is to identify an instrument, the onset is far more useful than the middle ([S078](sources.md#s078))
- When the task is to rate similarity, the onset alone, and also the rest without the onset, gives almost the same answers as the original sound ([S079](sources.md#s079))
- There are important clues in the attack, but they remain in the sustained part too. Especially when the sound wavers (vibrato), sounds are easy to tell apart even without the attack (a summary of past research) ([S080](sources.md#s080))
- The first part is important, but what decides it is the way the sound grows louder more than a sharp sound of a single moment. Removing the sharp components lowered correct answers by only 6%, and not using the first part lowered them by 25% (only the abstract was checked) ([S265](sources.md#s265))

**How to choose:** The tasks are different, so both can be correct. Match the onset first, but do not stop there: also compare the brightness of the held part and how its volume changes. Both experiments on identifying instruments used the sounds of live instruments, so for synthesizer sounds, check by ear.

### In separated sound, do reverb and echo stay with their own instrument

- The splitter inside one DAW was able to keep the reverb and echo in the stem of each instrument, according to an impression from 2025 ([S133](sources.md#s133))
- The echo parts were extracted with lower quality, according to an impression from 2024 (an earlier version) ([S061](sources.md#s061))
- With another method, the reverb at the end of a cello sound could not be captured, and the sound stopped suddenly ([S130](sources.md#s130))

**How to choose:** It changes with the version, the method and the song. Before you turn the length of a tail into a value, compare the same place in the stem and in the original song by ear, and also check that the tail has not moved into another stem.

### Does shifting the timing of notes a little make the groove better

- In an experiment from 2016, the ratings did not differ between exact timing and offsets up to about the size of the original performance. Offsets larger than in the original performance lowered them (professional drum and bass performances, swing and funk, 160 people) ([S116](sources.md#s116))
- A developer of drum machines says that swing (delaying the off-beat notes) and the dynamics of each note are important, and that random offsets were not very useful ([S117](sources.md#s117))
- A writer who teaches the programming of live instruments recommends scattering the starts a little, for example in guitar chords (1994) ([S084](sources.md#s084))

**How to choose:** When there is a reference, measure its positions and dynamics and copy them. When there is no reference, decide the swing and the dynamics first, and if you shift notes, keep it small.

### When to put in compression on the whole song

- Put it in from the start and mix through it (the account of 2 mix engineers) ([S018](sources.md#s018))
- Mix with nothing on the output (the account of another mix engineer) ([S138](sources.md#s138))
- Put strong settings in early and light settings later (a writer of articles on mixing) ([S144](sources.md#s144))

**How to choose:** Decide by whether you hear pumping from compression in the reference. If you hear it, put it in early. If you do not, leave it for later, and also keep a version without it.

### When to put in echo and reverb, and whether to include them when you hand files over

- For songs with live instruments and rock songs, people often work without effects as long as possible and put them in afterwards. For songs where the effects are about as important as the instruments, they go in early ([S100](sources.md#s100))
- When asking someone to mix, the preference is to include the essential effects and to keep effects and reverb you are unsure about separate. Ask them first ([S145](sources.md#s145))
- For delivery after completion, an industry organization recommends exporting the instruments with their effects, and exporting the lead vocal with the voice and the effects separate ([S034](sources.md#s034))

**How to choose:** Check whether it becomes a different sound when you remove the effect, and if it does, put it in early. If you hand the files to someone, ask them whether they need them with or without effects.

### Share one reverb for everything, or make one for each sound

- When it is shared, sounds that were recorded separately seem to belong together (a method that 4 engineers described in interviews) ([S100](sources.md#s100))
- When it is separate for each sound, you can adjust it in detail (a method that 3 other engineers in the same article described) ([S100](sources.md#s100))
- Take off the reverb that came with the instrument and send to the same reverb. But keep a reverb that is a feature as part of the sound ([S087](sources.md#s087))

**How to choose:** Decide by whether the reference seems to play in 1 place. If you are not sure, start with 1 shared reverb and keep only the reverbs that are a feature separate.

### How far can separated stems be trusted

- When the stems are added together again, the original file comes back completely (the writer of the article) ([S061](sources.md#s061))
- A slight difference can be heard between the original song and the sum of the stems, but they are almost the same (the writer of another article) ([S133](sources.md#s133))
- No single number represents human ratings of the quality of separated sound well enough ([S124](sources.md#s124))
- Even if you notice artifacts when you listen to it alone, they are often not a problem in the song ([S126](sources.md#s126))

**How to choose:** Do not base your trust on whether the sum matches. Check only the important decisions at the same place in the original song.

### Layer many sounds, or make it with one

- Layering is an ordinary, long-standing means of sound design (a sound-design writer, 1996) ([S090](sources.md#s090))
- Layer only a few sounds with different roles. Layering similar sounds makes them muddy and takes away their power (Native Instruments) ([S266](sources.md#s266))

**How to choose:** No material was found that rejects layering itself. Make it with 1 sound first, and only when it is clear which property is missing, add 1 sound that has it (inference).

### Is it necessary to match the track levels to -18 dBFS

- Technically it is not needed internally. But always using the same level is convenient. -18 is an average value, and -20 or -16 is also fine (a writer of articles on mixing) ([S152](sources.md#s152))
- Some people keep the loudest moment at or below -18 dBFS. There is no rule that fits everyone, so read the manual of the plug-in (the writer of another article) ([S105](sources.md#s105))

**How to choose:** If you use effects that imitate old equipment, follow the standard in their manual. If you do not, choose 1 value that is easy for you to use, and also write down whether it is the average or a moment.

### May a sound be panned all the way to the left or right edge

- The writer personally rarely places a single sound further out than about 85%, because of how it sounds on headphones. But many well-known engineers go all the way to the edge (a writer of articles on mixing) ([S267](sources.md#s267))
- For the width of an important sound, ways such as using only 3 places, left, center and right, are better than widening with a time difference (the writer of another article) ([S157](sources.md#s157))

**How to choose:** Measure the position in the reference and match it. A sound placed at the edge gets quieter in mono by up to about 3 dB, so if it is an important sound, listen in mono as well.

## What could not be confirmed

- The studies on source separation cited here do not tell how well the splitter inside a particular DAW works.
- No paper was found that measured in numbers how much the end of a sound is shortened in separated sound. There is only 1 report of an example where it was cut off ([B18](#b18)). No paper was found either that directly showed that quieter sounds are harder to separate.
- For the point that the length of bass sounds and the gaps between them make the groove, only commentary articles were found ([B12](#b12)).
- No material was found that measured the time offset between strings in guitar strokes for several people. The value of about 120 milliseconds is an example of 1 time by 1 writer ([B13](#b13)).
- No experiment on small offsets and groove was found that used electronic music ([B14](#b14)).
- No material was found that measured how many milliseconds later the beat is felt with sounds such as pads, whose attack is slower than 50 milliseconds ([B15](#b15)).
- For the experiment on guitar and bass performance (2020), the experiment on attack and brightness (2005), the experiment on onsets (1993) and the experiment on how sounds group together (2005), only the abstracts were read.
