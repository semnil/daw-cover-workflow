# Vocals, mixing, finishing, listening comparisons

[日本語](../ja/vocal-mix-listening.md)

How to record and tidy up vocals, mixing, mastering, how to decide by listening, and how to share the work with a helper. How to read this file and what the marks mean are explained in the [README](README.md).

## Before recording, and recording

### C1

**Before the singer starts recording, settle the backing track (everything except the vocal), the key (how high or low the whole song sits), the tempo (the speed of the song) and the structure of the song. Give the singer in advance a practice track whose levels are set so that it is comfortable to hear while singing, and a plan of what to sing where.**

- **Why:** The singer takes the pitch and the rhythm from the backing track they hear. So finish correcting the pitch and the timing of the backing track before the vocal is recorded. If the drums of the backing track are too loud, it is hard to find the pitch. If they are too quiet, it is hard to keep the rhythm. Changing the key, the tempo or the structure later tends to mean recording again (no primary source was found that says exactly this) (inference).
- **Exceptions and caveats:** The stage where you record a scratch vocal to decide the key or the structure. If you only improve the sounds of the backing track later, without changing pitch or rhythm, that can also be done after the vocal is recorded (inference). [A27](process.md#a27) gives a guide to how finished the backing track must be before you can hand it over.
- **What to check:** Before you ask for the vocal, are the pitch and timing corrections of the backing track, the key, the tempo and the structure settled? Is the balance of the practice track close to the finished one? Is there a list of the parts to sing?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S180](sources.md#s180) (practitioner's account), [S181](sources.md#s181) (practitioner's account), [S145](sources.md#s145) (practitioner's account)
- **See also:** [A5](process.md#a5)

### C2

**Write down the conditions for the vocal files and hand them over before recording. The basics are: WAV (a format that throws no sound away), 24-bit (how finely the level of the sound is recorded), the same sample rate as the backing track (how many times per second the sound is recorded; 48 kHz if it will become a video), an export that starts at the very beginning of the backing track file you gave (count-in included), 1 file per part, and names that show the song, the part and the version. Ask for the files back without effects. If the person who mixes asks for something else, that comes first.**

- **Why:** When all files start at the same point, placing them side by side is enough to line them up. A file whose sample rate differs from the setting of the song may play back at a different pitch. 48 kHz is often used for video, and YouTube also recommends 48 kHz. Without a name, nobody can tell which part or which version a file is.
- **Exceptions and caveats:** Some people accept 16-bit or 44.1 kHz. Leave an effect on if the sound cannot do without it, and put an effect you are unsure about in a separate file. The lead vocal is often requested in mono (a single channel of sound), but this differs from person to person.
- **What to check:** Have these 7 things reached the other person before recording: format, bit depth, sample rate, start position, how the parts are split, names, and whether effects are on?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S034](sources.md#s034) (standard or official rule), [S145](sources.md#s145) (practitioner's account), [S183](sources.md#s183) (vendor documentation), [S065](sources.md#s065) (vendor documentation), [S053](sources.md#s053) (commentary)
- **See also:** [A24](process.md#a24)

### C3

**Make a short test recording before the real one, check that it meets the conditions, and only then go on. Put in the test the place that is sung loudest, and a stretch with no singing where only the sound of the room is recorded. When you ask someone in another place, have them send the test recording, tell them that it passed, and then have them do the real recording (inference).**

- **Why:** Checking at the loudest place prevents clipping (sound that goes over the upper limit and distorts). The stretch without singing can serve a noise removal tool as the sample of the noise. The suggested length varies: a few seconds in the manual of a tool, 10–15 seconds in a recording guide, 20–30 seconds in the example of an engineer. Too much noise can mean singing it again.
- **Exceptions and caveats:** You can skip it for a person who had no problem before in the same room, with the same equipment, set up the same way (inference). If everything has already been recorded, check the same points on the day you receive it.
- **What to check:** Did you check for clipping at the place that is sung loudest? Is there a stretch with only the sound of the room? Did you look at clipping, room reverb, noise, start position and file format before the real recording?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S184](sources.md#s184) (practitioner's account), [S185](sources.md#s185) (vendor documentation), [S186](sources.md#s186) (commentary), [S187](sources.md#s187) (commentary)
- **See also:** [A25](process.md#a25)

### C4

**Record in 24-bit, and do not let even the loudest moment reach 0 dBFS (the upper limit of digital sound). A guide is around -18 dBFS on average, or around -10 dBFS at the loudest moment. Choose a quiet room with little reverb, and use closed-back headphones, which let little sound leak out.**

- **Why:** Sound that goes over the limit distorts. With 24-bit, the recording is fine enough even at a lowish level, and the noise often comes from the room or the equipment. The reverb of the room is one of the clues that easily gives away a vocal recorded at home, and it also makes pitch correction tools work less well. Sound that leaks from the headphones gets into the microphone.
- **Exceptions and caveats:** The numbers are a guide and change with the song and the way of singing. The real recording tends to be louder than the test, so check again after the first take. Too close to the microphone, breath, mouth noise and low frequencies increase.
- **What to check:** Is the recording in 24-bit? At the loudest place, is there room left below 0 dBFS? Did you check the reverb of the room, sounds from outside, and sound leaking from the headphones?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S188](sources.md#s188) (standard or official rule), [S184](sources.md#s184) (practitioner's account), [S189](sources.md#s189) (commentary), [S190](sources.md#s190) (commentary), [S150](sources.md#s150) (standard or official rule), [S191](sources.md#s191) (practitioner's account), [S180](sources.md#s180) (practitioner's account)
- **See also:** [D6](basics.md#d6)

### C5

**Record several takes (the same place sung more than once), section by section. To join them (comping), take the best single take of each section as the base and replace only the weak places. At the end, listen to the whole song without looking at the screen.**

- **Why:** With one good take as the base, there are fewer joins and the natural flow is more likely to stay. A join is less noticeable in silence, or just before a consonant that stops the sound for a moment, such as "t" or "k". When you join on a breath, make the overlap longer (there are examples of 30–100 milliseconds).
- **Exceptions and caveats:** There is no rule for the number of takes. Some people keep 4–8 takes, some sing 3–4 times and then add the weak places, and some sing the whole song again and again until they are satisfied. When only 1–2 takes arrive, there is less to choose from for replacements.
- **What to check:** Is the base take settled for each section? Is there a list of the places that were replaced? After joining, did you listen to the whole song without looking at the screen?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S192](sources.md#s192) (practitioner's account), [S193](sources.md#s193) (practitioner's account), [S194](sources.md#s194) (practitioner's account), [S195](sources.md#s195) (practitioner's account)

### C9

**For harmony vocals (vocals layered at a different pitch) and doubles (the same melody sung once more and layered), make a list before recording: which section, which part, how many takes. In the layered vocals, line up the position of the consonants and the ends of the words with the lead vocal.**

- **Why:** The number of takes and the time you need change a lot with the way of layering. A true double is made from 2 separate performances and is not the same as a copy of one recording. When consonants sound at scattered moments, the words are harder to follow, and word ends that do not match stand out.
- **Exceptions and caveats:** In a song where the voice should feel close and intimate, a double can work against you. How tightly to line things up depends on the kind of song. Dedicated tools for lining up timing can save work. Harmony vocals are easier to match when the lead vocal is recorded first. Some people record the harmony vocals first, and in that case have them sing to a scratch vocal (the part about using a scratch vocal is an inference).
- **What to check:** Is there a list of sections, parts and number of takes? Did you check against the list after recording? Is the double a separate performance? Do the consonants and the ends of the words match the lead vocal?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S198](sources.md#s198) (practitioner's account), [S181](sources.md#s181) (practitioner's account), [S180](sources.md#s180) (practitioner's account), [S199](sources.md#s199) (vendor documentation)
- **See also:** [A6](process.md#a6)

## Tidying up the vocal

### C6

**A typical vocal edit starts with checking the files, removing unwanted noise, selecting and joining takes, correcting pitch and timing, and roughly balancing levels before mixing. If the recording needs noise reduction, do it before pitch correction. Finish pitch correction before applying EQ (adjusting levels by frequency band), compression (reducing the range between loud and quiet passages) or reverb in the mix.**

- **Why:** Tools that correct pitch and timing work better on sound with little noise. Many pitch correction tools take in the sound together with the effects applied before them, so if you put the compressor first, you cannot change it later. If words that are too loud are turned down first, the compressor does not work too hard. Putting everything into one single order comes from joining several sources together (inference).
- **Exceptions and caveats:** If the noise does not bother you, skip noise removal. Even experts have not settled whether pitch or timing comes first. Swapping noise removal and the choice of takes is unlikely to cause trouble (inference).
- **What to check:** Is noise removal before pitch correction? Is pitch correction before the compressor? Where you changed the order, is the reason written down?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S196](sources.md#s196) (practitioner's account), [S197](sources.md#s197) (vendor documentation), [S180](sources.md#s180) (practitioner's account), [S193](sources.md#s193) (practitioner's account)

### C7

**Correct pitch and timing only as much as needed. Start with the places that are clearly off, and decide by ear while the backing track plays along. Do not line everything up with the lines or the grid on the screen.**

- **Why:** If you line up every note, the expression of the vocal disappears. If you process even the consonants and the breaths, it sounds unnatural. Looking at the screen pulls the judgment of your ears along, so after correcting, take your eyes off the screen and listen through the section again. Asking the singer beforehand how far they like to go reduces misunderstandings (inference).
- **Exceptions and caveats:** Songs that use a machine-like voice as an effect. For harmony vocals in the background (vocals layered at a different pitch), lining them up automatically is often fine. How closely to line things up depends on the kind of song. Some people use no tool and fix things only by singing again and joining takes.
- **What to check:** Did you listen through the corrected places together with the backing track, without looking at the screen? Have you avoided lining up every note automatically in one go? Can you compare with the sound before the correction?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S180](sources.md#s180) (practitioner's account), [S193](sources.md#s193) (practitioner's account), [S181](sources.md#s181) (practitioner's account), [S195](sources.md#s195) (practitioner's account)

### C8

**Do not mechanically delete all the breaths, small noises and silences between the sung parts. Keep the breath before a phrase (one stretch of singing). Fix mouth noise, and the thump of breath hitting the microphone on "p" and "b", only where it occurs.**

- **Why:** A small noise that goes on all the time is less likely to be noticed, but it stands out when it suddenly stops or comes back. In a song with few instruments, dropping to complete silence can sound unnatural.
- **Exceptions and caveats:** In a song with many instruments, you may cut out coughs and footsteps where there is no singing. In a song with few instruments, it is better to turn them down than to delete them. The time before and after the song and long instrumental breaks may be cut too, if the backing track hides the cut.
- **What to check:** Is there any place where the noise suddenly stops or comes back? Is the breath before each phrase still there? Is each fix applied only where the problem occurred?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S196](sources.md#s196) (practitioner's account), [S193](sources.md#s193) (practitioner's account)

### C10

**Do not touch the original files you received. Work on copies. Each time you finish joining takes or correcting pitch, export to a new file, and keep the version from before the change instead of deleting it.**

- **Why:** When you notice later that you went too far, you can go back one step. A copy in another place also protects you from a disk failure. The commands that turn takes into one can remove the parts that the current comp does not use ([S200](sources.md#s200)).
- **Exceptions and caveats:** Versions that a DAW keeps inside 1 project can share the same audio files, so they do not replace a copy of the original sound. Once the work is published and safely stored, you may clear away the intermediate working files (inference).
- **What to check:** Are the original files kept in a place separate from the working files? Do you have both before and after each correction? Did you make a copy before turning the takes into one?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S193](sources.md#s193) (practitioner's account), [S034](sources.md#s034) (standard or official rule), [S200](sources.md#s200) (vendor documentation), [S041](sources.md#s041) (vendor documentation)
- **See also:** [B32](sound.md#b32), [C33](#c33)

## Mixing

### C11

**Before the mix (setting level, left/right position and sound so that everything becomes one), put a step that is only preparation. If one person does it all, do the two on different days if possible. The preparation passes on 4 points: all parts are there, nothing is missing compared with the rough mix, everything has a name, and editing is finished (inference).**

- **Why:** When preparation is separate, you can concentrate on the sound with fresh ears during the mix. Even among professionals, there is a case where the sound that arrived was 32 bars shorter than the rough mix. Naming, color coding, and fixing noise or timing are work that clears problems away, and differ in nature from work that shapes the sound.
- **Exceptions and caveats:** For a song with only a few parts, or when you mix while you compose, you need not use separate days. Even then, check the 4 points at the end (inference). The conditions on the side of the content, such as whether the notes and sounds are settled, are in [A15](process.md#a15).
- **What to check:** Before starting the mix, did you compare all parts with the rough mix? Do they have names? Is any work left on noise, joins, pitch or timing?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S018](sources.md#s018) (practitioner's account), [S193](sources.md#s193) (practitioner's account)
- **See also:** [A15](process.md#a15)

### C12

**At first, leave all parts playing and make a rough shape with level and left/right position (pan). Start at the most important or the most exciting place of the song (often the chorus). Avoid building the sound in detail in solo, where only one part plays.**

- **Why:** A sound that you improved in solo may not fit once it is in the whole. In interviews with 4 professionals, all of them started from the loudest or the most important place. If you fix one thing after another in detail too early, it is easy to lose sight of the whole.
- **Exceptions and caveats:** When you search for noise or faulty joins, you may listen in solo. Which part to bring in first differs from person to person. Some people start with light processing on the whole or on groups of parts from the beginning. When you look into where you differ from the reference track, you may also compare part by part ([A11](process.md#a11)).
- **What to check:** Did you make the first shape with all parts playing? Is the place where you started the most important one of the song? Did you listen again, inside the whole, to sounds you decided in solo?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S018](sources.md#s018) (practitioner's account), [S195](sources.md#s195) (practitioner's account), [S193](sources.md#s193) (practitioner's account), [S201](sources.md#s201) (practitioner's account)
- **See also:** [A11](process.md#a11), [A16](process.md#a16)

### C13

**In a song with vocals, bring the vocal in early and settle its place. If the vocal gets buried, then before turning it up, try turning down the sounds of the backing track that collide in the same range, or cutting them with EQ (a tool that changes the level of each range of low and high sound). Judge the level of the vocal against a reference track of a similar kind, with the loudness matched.**

- **Why:** If the vocal comes late, guitars and other parts take the space first and no room is left for it. If you turn the vocal up too much, the backing track sounds small. Turning part of the backing track down slightly only while the vocal is singing makes the fine expression of the vocal easier to hear.
- **Exceptions and caveats:** If the original vocal is simply too quiet, turn it up. For dance music, some people build the backing track first. The level of the vocal differs by kind of music. In a study of hit songs, the vocal was louder than the backing track in country, rap and pop, about the same in rock, and quieter in metal.
- **What to check:** Did you bring the vocal in before building the backing track in detail? Did you look for colliding sounds before turning the vocal up? Is the reference track the same kind of music? Did you match the loudness before comparing?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S018](sources.md#s018) (practitioner's account), [S202](sources.md#s202) (practitioner's account), [S201](sources.md#s201) (practitioner's account), [S203](sources.md#s203) (research), [S204](sources.md#s204) (research)

### C14

**Route parts with similar roles to a bus (a shared signal path). First balance the parts using fixed volume and pan settings throughout the song. Then use automation (changes to settings over time) to adjust levels for words that are hard to hear or passages that need emphasis.**

- **Why:** With a bus, you can move all the drums or all the harmony vocals in one place. Moving the level of the lead vocal in fine steps so that the words can be heard is normal in professional work. Some engineers treat fine movements as work for after the overall shape is there.
- **Exceptions and caveats:** A song with few parts, where nothing needs to be moved together, needs no bus. For a song whose quiet and loud places need different sounds, there is also the method of splitting the tracks by section and processing them differently.
- **What to check:** Are the parts you want to move together in the same bus? Can you listen through the song with a balance that does not move? After that, did you fix the words you could not make out, one by one?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S201](sources.md#s201) (practitioner's account), [S193](sources.md#s193) (practitioner's account), [S018](sources.md#s018) (practitioner's account), [S198](sources.md#s198) (practitioner's account), [S205](sources.md#s205) (vendor documentation)
- **See also:** [B30](sound.md#b30)

### C16

**Choose the reference tracks before you start. When you compare, match the loudness, set a question such as "Is the vocal too loud?" or "Is there too much low end?", and listen at the breaks between steps of the work.**

- **Why:** Ears quickly get used to the sound they are hearing now, so you need a standard from outside. Commercial songs have been made loud in the finishing, and if you do not match them, the difference in loudness pulls your judgment. If you compare every time you move one thing, you can no longer judge your own song.
- **Exceptions and caveats:** If the reference track has other instruments or is built differently, yours will not become the same sound. There is no rule for the number of songs, and one engineer asks for about 10 songs, each with a short reason. If you do not write what you like about the reference (the reverb of the vocal, the sound of the drums and so on), you end up imitating the wrong thing. Comparing the same kind of section (chorus with chorus) is a recommendation from a how-to article. The first time, listen through without a question, and from the 2nd time on, listen with a question set ([C30](#c30)).
- **What to check:** Are the reference tracks and the reasons for choosing them written down? Did you match the loudness? Did you set the question before comparing? Do you compare at a break, such as after the balance is done or after a rest?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S058](sources.md#s058) (practitioner's account), [S201](sources.md#s201) (practitioner's account), [S193](sources.md#s193) (practitioner's account), [S213](sources.md#s213) (practitioner's account), [S210](sources.md#s210) (practitioner's account), [S057](sources.md#s057) (commentary)
- **See also:** [A30](process.md#a30), [C22](#c22)

## Finishing and publishing

### C15

**In the export that goes to mastering (the work of finishing the one completed sound to a loudness and tone that can be published), take off the tools that make the whole louder (limiter, maximizer) and do not let it clip. In the export, switch off the automatic adjustment of the level (often called "Normalize").**

- **Why:** Sound that has been squashed hard leaves little room for work in the later steps. With this adjustment on, the whole goes up until the loudest moment reaches the limit. So the amount it goes up differs between versions, and the versions are harder to compare (inference).
- **Exceptions and caveats:** For test listening, you may hand over a version with the limiter. In that case, make it clear by the name. If the limiter is part of the sound design, some people hand over both, with and without. Many people keep a compressor that was lightly applied to the whole from the start as part of the sound design. Some guides give a margin of -3 to -6 dBFS, but it is not a number you must keep. If in doubt, make 2 versions: one with the compression at the output of the whole mix also taken off, and one for test listening.
- **What to check:** Is the file you hand over the one without the limiter? Is the automatic adjustment off? Does it stay below the limit? Can you tell by the name which file is for test listening and which is for handing over?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S206](sources.md#s206) (practitioner's account), [S207](sources.md#s207) (vendor documentation), [S208](sources.md#s208) (practitioner's account), [S209](sources.md#s209) (practitioner's account), [S210](sources.md#s210) (practitioner's account), [S211](sources.md#s211) (practitioner's account), [S212](sources.md#s212) (commentary)
- **See also:** [B34](sound.md#b34)

### C17

**Do not try to repair a failed mix in mastering (finishing the one completed sound). A problem of a particular part, such as a buried vocal or one piece of the low end that is too loud, is fixed by going back to the mix.**

- **Why:** In sound that has been put together into one, fixing one thing also moves the other sounds in the same range. For example, turning down the low end also affects the low part of the vocal and the drums. If you go back to the mix, you can fix that part alone.
- **Exceptions and caveats:** If the data of the mix is gone and only the one completed sound is left, there is also the method of fixing it in part, with a tool that separates sounds, for example. One guide says that people with little experience can avoid overdoing it more easily if they start with just 3 tools: EQ, compressor and limiter. This is a recommendation from a how-to article, not a rule.
- **What to check:** Is what you want to fix in the finishing a problem of the whole or of one part? If it is one part, is there a procedure for going back to the mix?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S206](sources.md#s206) (practitioner's account), [S214](sources.md#s214) (practitioner's account), [S145](sources.md#s145) (practitioner's account), [S201](sources.md#s201) (practitioner's account), [S215](sources.md#s215) (commentary)
- **See also:** [A17](process.md#a17)

### C18

**Know the loudness to which the streaming side matches songs at playback, and then decide the loudness of the finished song by the sound that suits it. Spotify by default matches to -14 LUFS (LUFS is a unit of loudness close to how people perceive it). It recommends keeping the true peak (the real maximum, including between the recorded points) below -1 dBTP, or below -2 dBTP if you finish louder than -14 LUFS.**

- **Why:** Even if you make it loud, it is turned down at playback wherever the matching works. Data compression for streaming can raise the maximum value, and without a margin the sound distorts. Apple also recommends a margin of at least 1 dB, and says that which loudness to choose is the maker's technical and artistic choice.
- **Exceptions and caveats:** -14 LUFS is the playback standard and recommendation of one company, not a pass mark shared by the whole industry. Even at Spotify, the matching does not work in the web player or on devices from other companies. Broadcasting has a different standard: the EBU uses -23 LUFS. In the official guidance of YouTube, a target number was not found. You may use -14 LUFS as a starting point for trials, but it is not a pass mark. What each number means is in the table in [D6](basics.md#d6).
- **What to check:** Did you read again, at that time, the official guidance of the place where you publish? Did you measure LUFS and true peak? Are you squashing the loud and quiet of the song just to meet a number?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S067](sources.md#s067) (vendor documentation), [S216](sources.md#s216) (vendor documentation), [S188](sources.md#s188) (standard or official rule), [S151](sources.md#s151) (standard or official rule), [S070](sources.md#s070) (practitioner's account)
- **See also:** [A34](process.md#a34), [B35](sound.md#b35), [D6](basics.md#d6)

### C19

**Export the sound for YouTube in stereo at 48 kHz (recorded 48,000 times per second), as the official recommendation says. Before publishing, upload it as an unlisted video or similar and actually listen to the sound that YouTube plays (inference). Include in the check that two things can change the sound: the setting with which YouTube automatically adjusts the sound of an upload, and "Stable volume", a function on the viewer's side that evens out loud and quiet.**

- **Why:** The official help recommends stereo, 48 kHz, and for stereo 384 kbps (the amount of data per second). YouTube sometimes adjusts the level and the balance automatically, and Stable volume is on from the start on the viewer's side. Neither works on every video, so the sure way to know what happens to your own video is to upload it and listen (inference).
- **Exceptions and caveats:** Songs that do not go to YouTube. If you turn the automatic adjustment off, it affects only future uploads, and viewers may lose the use of Stable volume. Stable volume does not work on official music videos. A target in LUFS (a unit of loudness matched to how human ears perceive it) was not found in the official help, so you cannot write "the official standard is -14".
- **What to check:** Is the export stereo at 48 kHz? Did you listen to the sound as played on YouTube before publishing? Did you listen with Stable volume both on and off? Does your procedure avoid giving a LUFS number as an official value of YouTube?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S065](sources.md#s065) (vendor documentation), [S217](sources.md#s217) (vendor documentation), [S218](sources.md#s218) (vendor documentation), [S219](sources.md#s219) (practitioner's account)
- **See also:** [A34](process.md#a34)

### C20

**Listen to the finished file itself once from beginning to end. On headphones, search for small noises and dropouts. Also check on other devices that people are likely to use, such as speakers and earphones. Listen in mono as well, with left and right added together, for parts that get quieter or disappear.**

- **Why:** Small noises and dropouts can be hidden on speakers and found on headphones. Listeners use all kinds of devices in all kinds of places. Sounds whose phase (the timing of the peaks and valleys of the wave) is opposite on the left and the right cancel each other out and disappear when added.
- **Exceptions and caveats:** If something bothers you on only one device, listen to the reference track on the same device too. If the reference sounds the same way there, it is probably a quirk of the device, so do not fix the mix. Changing devices is a check for after the choice has been made. While you compare 2 versions to choose one, do not change devices ([C28](#c28)).
- **What to check:** Did you listen to the file you will hand over, and not to the sound from the editing screen? Did you go through to the end? Is there a record of listening in these 3 ways: headphones, another device, mono?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S220](sources.md#s220) (practitioner's account), [S201](sources.md#s201) (practitioner's account), [S215](sources.md#s215) (practitioner's account), [S216](sources.md#s216) (vendor documentation), [S221](sources.md#s221) (research)
- **See also:** [A33](process.md#a33), [A35](process.md#a35), [D7](basics.md#d7)

### C21

**If the same person does the mix (blending the parts) and the mastering (finishing the whole), decide where the mix ends, export it to a single stereo file, leave some time, and then start the finishing in a new project. Compare with a reference track, and if possible have someone else listen too.**

- **Why:** The great value of asking another person lies in experienced ears that are not used to the song. When the same person does it, time, a reference track and a change of screen make up for that. After long listening, ears get used to the sound.
- **Exceptions and caveats:** There is no rule for how many days to leave. Writers differ: at least half the time spent on the mix, at least 1 day, 1–2 weeks. If the tone or the balance is bad, do not fix it in the finishing; go back to the mix.
- **What to check:** What decides the end of the mix? Will you start the finishing in a separate project? Are the time to leave and the reference track to compare with written down?
- **Agreement across sources:** common practice. **Type of evidence:** primary sources
- **Sources:** [S214](sources.md#s214) (practitioner's account), [S212](sources.md#s212) (practitioner's account), [S222](sources.md#s222) (practitioner's account), [S215](sources.md#s215) (practitioner's account), [S223](sources.md#s223) (commentary)
- **See also:** [C29](#c29)

## Listening comparison, and how to ask

### C22

**Before comparing 2 sounds, match the loudness you hear. Measure in LUFS (a unit of loudness matched to how human ears perceive it), match them, confirm by ear at the end, and record the values you matched.**

- **Why:** When a louder and a quieter version of the same recording are compared one right after the other, the louder one is said to be more likely to sound better. When the loudness changes, the rating of other points, such as brightness and fullness, changes too. In international listening tests as well, the rules require matching the level of the compared devices exactly and writing the loudness conditions in the report.
- **Exceptions and caveats:** Questions that decide the loudness itself. Even then, match the loudness of the whole song. Different kinds of sound (speech and music, for example) may not sound balanced even at the same LUFS. Louder is not always preferred. In a survey that only turned 3 songs down by 3 dB and 6 dB, the overall scores showed no difference. There is also a study in which versions that had been squashed hard were rated lower whether the loudness was matched or not.
- **What to check:** With what did you measure the loudness of the 2 sounds, and how large was the difference? Are the values kept? Do they sound equally loud to the ear as well?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S224](sources.md#s224) (standard or official rule), [S054](sources.md#s054) (standard or official rule), [S225](sources.md#s225) (research), [S226](sources.md#s226) (research), [S069](sources.md#s069) (research), [S227](sources.md#s227) (practitioner's account), [S057](sources.md#s057) (practitioner's account), [S070](sources.md#s070) (commentary)
- **See also:** [A30](process.md#a30), [B9](sound.md#b9), [B11](sound.md#b11), [B21](sound.md#b21), [C16](#c16)

### C23

**For comparing fine differences, take about 10–20 seconds from the same place, without cutting a phrase in the middle, and hand them over in a form that can be switched instantly. After deciding the fine difference, listen again through a long stretch. This length is a range that joins a standard saying about 10 seconds and a standard saying 15–20 seconds at most; both are rules for testing audio equipment and data compression. Applying them to comparing mixes is an inference.**

- **Why:** The memory for fine details of sound does not last long. When people listen to a long sound without a break, the impressions of the beginning and the end pull them along.
- **Exceptions and caveats:** The flow of the song, the build-up and how tiring it is cannot be judged from a short stretch, so listen all the way through for these. Differences that are clear and noticed right away.
- **What to check:** Are the 2 sounds from the same place? How many seconds long are they? Can you switch without a gap? Is there a step for listening all the way through after deciding?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S055](sources.md#s055) (standard or official rule), [S224](sources.md#s224) (standard or official rule), [S054](sources.md#s054) (standard or official rule), [S228](sources.md#s228) (practitioner's account), [S057](sources.md#s057) (practitioner's account)
- **See also:** [A30](process.md#a30), [B22](sound.md#b22)

### C24

**In a comparison that checks whether a difference can be heard at all, hide which one is the newer version, and listen several times with the order swapped. Choosing the same version 2 times out of 2 happens half the time by pure guessing, so treat it as weak evidence, and for important decisions repeat 4–5 times (the number of times is an inference from the calculation). If the answers are split, treat the difference as small (inference).**

- **Why:** Knowing what you are listening to changes the rating. In a study that compared the level of the vocal, the version heard first tended to be rated higher. The probability that someone who guesses chooses the same version every time is 1/2 for 2 times, 1/8 for 4 times and 1/16 for 5 times (calculation).
- **Exceptions and caveats:** Checking faults that anyone can hear, such as clipping, missing parts or wrong notes. Points where the difference is small and either one is fine. The calculation of the number of times holds only when the listener must always choose A or B. When you ask about preference, include "same" and "can't tell" ([C26](#c26)); if "same" comes up, take the difference as small and do not do the calculation.
- **What to check:** Is the listener unaware of which one is the newer version? Did you swap the order? How many times did they listen, and how many times was the answer the same?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S054](sources.md#s054) (standard or official rule), [S224](sources.md#s224) (standard or official rule), [S229](sources.md#s229) (research), [S230](sources.md#s230) (practitioner's account)

### C25

**Decide only 1 thing in each listening, and change only 1 thing between the candidates. Have 2 candidates, 3 at most (the number of candidates is an inference).**

- **Why:** If you change 2 or more things at once, you cannot tell which one made the difference. The rules for tests also ask about only 1 thing at a time, because making listeners answer about many kinds of points at once burdens or confuses them.
- **Exceptions and caveats:** When you collect first impressions. When 2 settings work only in combination, treat them as a pair and as 1 candidate (inference).
- **What to check:** Can you say in 1 sentence what this listening will decide? Is there only 1 difference between A and B? How many candidates are there?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S055](sources.md#s055) (standard or official rule), [S054](sources.md#s054) (standard or official rule), [S057](sources.md#s057) (practitioner's account)
- **See also:** [B1](sound.md#b1)

### C26

**Always include "same" and "can't tell the difference" among the possible answers. Do not make a big decision on a single answer from a person with little experience: ask again on another day, or ask another person too (the part about how to decide is an inference).**

- **Why:** The international rating scale for comparisons has "same" in the middle. In a study of loudspeakers, the order of preference of untrained people was almost the same as that of trained people. On the other hand, the ability to hear differences and repeat the same answer was much higher in trained people. So the direction of a preference is useful, but a single answer can be expected to waver (inference).
- **Exceptions and caveats:** When the person only decides which one they like for their own work. Small points where wavering does no harm. This study compared loudspeakers, not mixes. Only when you check whether a difference can be heard at all, have the listener always choose one of the two ([C24](#c24)).
- **What to check:** Does the answer field have "same" and "can't tell"? Is any big decision resting on a single answer from 1 person?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S224](sources.md#s224) (standard or official rule), [S055](sources.md#s055) (standard or official rule), [S231](sources.md#s231) (research), [S232](sources.md#s232) (practitioner's account)

### C27

**Break up the work of deciding by ear every 15–30 minutes and rest. Settle the playback volume at a place that is not too loud, and use the same position every time. Do not listen for long at a high volume.**

- **Why:** The rules for international tests limit continuous listening to 15–20 minutes or 20–30 minutes, and put in a rest at least as long. When the volume changes, how much low and high sounds stand out changes, and so does the perception of pitch. As a guide for protecting hearing, the WHO (World Health Organization) gives up to 40 hours a week at 80 dB, and up to 4 hours a week at 90 dB.
- **Exceptions and caveats:** For people used to the work, there are examples of a rest after about 30 minutes, 45 minutes, or every 60–90 minutes. For the final check, people sometimes change the volume on purpose. Work that does not use the ears, such as naming, does not need this. The numbers of the WHO are a guide for not damaging the ears, not for how long judgment stays sharp.
- **What to check:** Are the upper limit for continuous listening and the length of the rest written down? Is the position of the usual volume settled?
- **Agreement across sources:** broad agreement. **Type of evidence:** primary sources
- **Sources:** [S224](sources.md#s224) (standard or official rule), [S054](sources.md#s054) (standard or official rule), [S233](sources.md#s233) (standard or official rule), [S018](sources.md#s018) (practitioner's account), [S180](sources.md#s180) (practitioner's account), [S234](sources.md#s234) (practitioner's account), [S235](sources.md#s235) (practitioner's account)

### C28

**Give headphones and speakers different roles. On headphones, check noise, joins and the details of quiet sounds. On speakers, check the stereo width and the weight of the low sounds. While you compare 2 versions to choose one, change neither the device nor the volume. In the check after the choice, change devices and listen all the way through (C20).**

- **Why:** Headphones send separate sound to the left and the right ear. Fine sounds are therefore easier to hear, but the left/right position feels different from what it really is, and the low sound that you feel in the body is missing. If you change devices on the way, you can no longer tell whether a difference came from the sound or from the device.
- **Exceptions and caveats:** If you cannot use speakers, or the acoustics of the room are bad, working on headphones alone can be more reliable. In that case, make up for it with practice and with comparison against a reference track. Some people settle the amount of reverb on headphones, but it may sound different on other devices, so check on both (inference).
- **What to check:** Is it written down which device this check is done on? Are you keeping the same device during a comparison? Are you deciding the low sounds on headphones alone?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S054](sources.md#s054) (standard or official rule), [S055](sources.md#s055) (standard or official rule), [S236](sources.md#s236) (practitioner's account), [S234](sources.md#s234) (practitioner's account), [S052](sources.md#s052) (practitioner's account)

### C29

**Do not make a big decision final on the same day. On the next day, listen through once without looking at the screen, write down what bothers you first, and only then fix it (the order of writing it down is an inference).**

- **Why:** Ears get used to a sound they have heard for a long time. One engineer says that after a night, small fixes turn up that went unnoticed the day before. The first impression after a rest is said to be fairly reliable.
- **Exceptions and caveats:** Wrong notes, missing parts and clipping are fixed on the spot. When you are in a hurry, put in at least a quiet rest of 10 minutes and 5 seconds of the reference track. The order for listening through, and how to put the question, are in [C30](#c30).
- **What to check:** Was the final pass given on a different day from the day of the work? Did you write after listening, and fix after writing?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S235](sources.md#s235) (practitioner's account), [S018](sources.md#s018) (practitioner's account), [S201](sources.md#s201) (practitioner's account), [S057](sources.md#s057) (practitioner's account), [S145](sources.md#s145) (practitioner's account)
- **See also:** [A33](process.md#a33), [C21](#c21)

### C30

**When you ask someone to listen, write the time or the place in the lyrics, which part, what to listen for, what to compare with, the possible answers, and what counts as a pass (including what counts as a pass is an inference). The first time, have them listen through without a question and write down the times of the places that bother them. From the 2nd time on, have them answer 1 question (this order is an inference). Example: the level of the harmony vocal at 1:05–1:15. In A and B, which one makes the words of the lead vocal easier to follow? Answer A / B / same / can't tell.**

- **Why:** Words for feelings, such as "brighter", change their meaning with the person, the kind of music and the region. With "more low end", nobody can tell whether it means the bass part or low sound as a whole. The rules for tests also define the points to be rated clearly beforehand.
- **Exceptions and caveats:** The reason for giving no question the first time is that a question given first may make people miss other problems (inference). When you check again after fixing an obvious mistake, you may start with the form of the 2nd time (inference). Naming what to listen for also shows what is expected, and that can steer the answer (inference). Knowing which version is heard changes a rating too ([C24](#c24)). So the skill of this repository tells before a choice only which sound is before and which is after the change, and explains the rest after the answer.
- **What to check:** Can the reader tell where to listen, what to listen for and how to answer, without asking back? Do words for feelings come with an explanation?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S237](sources.md#s237) (research), [S054](sources.md#s054) (standard or official rule), [S145](sources.md#s145) (practitioner's account), [S238](sources.md#s238) (practitioner's account), [S052](sources.md#s052) (practitioner's account)
- **See also:** [A29](process.md#a29)

## Sharing the work, versions, passing

### C31

**What a person with little experience learns first are 4 things: (1) the balance of level between the parts, (2) large errors of pitch and timing, (3) noise, clipping and dropouts, (4) comparison with a reference track at matched loudness (narrowing it down to 4 is an inference). Leave checking the loudness value, the maximum value, the length and the file format to tools or to the helper (inference), and do not let tools decide taste and expression.**

- **Why:** An engineer who has listened to many amateur mixes writes that loose timing and pitch are the most frequent weakness. On the other hand, even among good commercial mixes, the graphs that show how strong each range of low and high sound is do not have the same shape, so a graph alone cannot decide what is good or bad.
- **Exceptions and caveats:** When a measurement does not agree with the ear, look into both again. The scores of tools that split a song into its instruments do not always agree with human ratings either. No study was found on which order of learning is fastest.
- **What to check:** Among the points you ask people to listen for, are there any that a number decides? Is any point of taste being decided by a graph or a score alone?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S201](sources.md#s201) (practitioner's account), [S228](sources.md#s228) (practitioner's account), [S239](sources.md#s239) (research), [S240](sources.md#s240) (research)
- **See also:** [B23](sound.md#b23)

### C32

**At the start, name 1 person to make the final creative decisions and record that name. This extends the practice of having 1 point of contact to creative decisions (inference). Assistants prepare materials, take measurements, keep records and develop options. They leave matters of taste to the designated decision maker. Explain the purpose of each option and provide a measurement or reference to support it (inference).**

- **Why:** In a studio, the engineer shapes the sound, and the assistant takes on the daily tasks, the records and the storage, and speaks up when asked or when there is a technical problem. Changes that simply add up the opinions of many people easily lose their way. In a survey about AI tools as well, professionals preferred the form where the machine proposes and a person adjusts, and in the end decided by their own experience.
- **Exceptions and caveats:** Clear mistakes (clipping, missing parts, a wrong file) are reported first by the helper. For the work of a group, everyone's agreement is sometimes needed. An industry guide treats as an approved mix one that 3 parties have accepted: the artist, the producer and the engineer. Even then, keep 1 contact point for replies.
- **What to check:** Is the name of the person who decides in the end written down? Is the helper deciding matters of taste without asking? Do the candidates come with a purpose and grounds?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S034](sources.md#s034) (standard or official rule), [S241](sources.md#s241) (practitioner's account), [S239](sources.md#s239) (research), [S238](sources.md#s238) (practitioner's account), [S052](sources.md#s052) (practitioner's account)
- **See also:** [A8](process.md#a8), [A29](process.md#a29)

### C33

**Number every version and do not overwrite. For every version, write in 1 place what changed, what did not change, the reason, the settings used and the device it was heard on (writing what did not change, the reason and the device is an inference). For a version you handed over, also keep the project as it was at that time, and keep 3 copies of the finished master file in at least 2 places.**

- **Why:** If an earlier version was better, you can return to the same state (recall). After many months, nobody can tell what is in a file without a name or a description. Mistakes in storage or records become a problem only after time has passed.
- **Exceptions and caveats:** Trial states on the way, which you have not handed to anyone, need neither a number nor a record (inference). The numbers of 3 copies in at least 2 places are a recommendation for the finished master file, not a rule for every file in progress.
- **What to check:** Can you carry out the return to an earlier version with only the records you have now? Does the file name contain the song, the version number and the sample rate? Is there also a copy in another place?
- **Agreement across sources:** broad agreement. **Type of evidence:** partly inference
- **Sources:** [S034](sources.md#s034) (standard or official rule), [S242](sources.md#s242) (practitioner's account), [S241](sources.md#s241) (practitioner's account), [S193](sources.md#s193) (practitioner's account)
- **See also:** [A20](process.md#a20), [C10](#c10)

### C34

**At each break between steps, decide that the step has passed, record it, and then go on. Put such a pass in at least 4 places: the backing track and the key are settled (before recording), vocal editing is finished (before the mix), the mix is finished (before mastering), and the finished file (the number 4 and the places are an inference). When you go back, first write down the steps that have to be done again (inference).**

- **Why:** The delivery guide of the industry has people put the material into a form that can be passed on before moving to the next stage: the approved mix goes to mastering, and the mastered result goes to distribution. If the material or the structure changes on the way, later work has to be done again.
- **Exceptions and caveats:** Small fixes that do not affect later steps. A break does not mean "you can never go back": if you notice a bad balance during the finishing, go back to the mix. The list of conditions before starting the mix is in [A15](process.md#a15).
- **What to check:** For each step, are the condition for its end and the person who gives the pass written down? When you go back, is it clear from where to start again?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S034](sources.md#s034) (standard or official rule), [S145](sources.md#s145) (practitioner's account), [S193](sources.md#s193) (practitioner's account), [S180](sources.md#s180) (practitioner's account), [S214](sources.md#s214) (practitioner's account)
- **See also:** [A5](process.md#a5), [A15](process.md#a15)

### C35

**Before work starts, agree on what counts as a revision round and which changes it covers. Collect all requests in 1 list and settle conflicting priorities. Have 1 contact send 1 message per round. Start with up to 3 major issues in order of importance. Keep the rest on the list and listen again before sending them in the next round. If conflicting instructions arrive during the work, pause and ask what outcome is intended.**

- **Why:** Fixing one thing also changes how the others sound, so it is faster to fix the large things first. Requests that arrive one at a time easily contradict each other. The fix that was asked for and the result that is really wanted can differ.
- **Exceptions and caveats:** There is no rule for the number of rounds. Some people do not limit it and keep fixing until the result is satisfying. The way of dividing the scope (adjusting level and texture is included; changing the material, the structure or the key is not) is 1 example from an explanatory article. For work you do entirely by yourself, no agreement on the number of rounds is needed (inference).
- **What to check:** Are the changes put into 1 message? Are they in order of importance from the top? Are the number of rounds and the scope written down before starting? Is there a step for stopping when requests contradict each other?
- **Agreement across sources:** common practice. **Type of evidence:** partly inference
- **Sources:** [S145](sources.md#s145) (practitioner's account), [S238](sources.md#s238) (practitioner's account), [S213](sources.md#s213) (practitioner's account), [S243](sources.md#s243) (commentary)
- **See also:** [A8](process.md#a8), [A29](process.md#a29)

## Where experts disagree

### Whether to hand a version with the limiter to mastering

- Use it only for test listening and take it off when handing over (2 engineers) ([S209](sources.md#s209))
- The work is easier with 2 versions: one without processing, and one made louder for test listening (a mastering engineer) ([S206](sources.md#s206))
- Hand over both, with and without, together with a picture of the settings. The one with the limiter is often the one that gets used (a mix engineer) ([S211](sources.md#s211))

**How to choose:** In every position, a version without the limiter is made. If in doubt, export both, make them clear by the name, and hand them over.

### Whether to correct the pitch of the vocal with a tool

- Correct only where needed, as little as possible, with a tool (an engineer) ([S180](sources.md#s180))
- Use no tool, sing many times, and shape it by joining takes (a producer) ([S195](sources.md#s195))

**How to choose:** If there is time to ask for singing again and naturalness matters to you, fix it first by singing again and joining takes. If you cannot ask, or the error is slight, correct it as little as possible with a tool.

### How many takes to record

- Keep 4–8 takes for each section and swap in better ones as you go (an engineer) ([S192](sources.md#s192))
- It is best to sing 3–4 times, join them, and add only the weak places. In practice it tends to become 15–20 times (a magazine writer) ([S194](sources.md#s194))
- Sing from the beginning to the end of the song, as many times as it takes to be satisfied (a producer) ([S195](sources.md#s195))

**How to choose:** Decide not by the number but by whether every section has a usable take. For singers with little experience, recording section by section is recommended.

### Whether to correct pitch or timing first

- Pitch first, timing after. But this is a habit that comes from the tool used, and not a strong conviction. Other professionals do not agree among themselves either. Correcting the 2 at the same time is not recommended (an engineer) ([S180](sources.md#s180))

**How to choose:** Either is fine, so start with the one that is easier for you, and do the 2 separately. The only grounds are the experience of 1 engineer and the impression that this person got from looking into what professionals do.

### Whether to match the finished loudness to a fixed number

- Aim at -14 LUFS, because playback matches to that loudness (Spotify) ([S067](sources.md#s067))
- For streaming, take a little louder than -14 LUFS as the base and vary it by kind of music. For pop, rock and EDM there are examples of -12 to -8 LUFS (the writer of an article, iZotope) ([S212](sources.md#s212))
- Loudness is both a technical and an artistic choice, and no fixed number is asked for (Apple) ([S216](sources.md#s216))
- The streaming guideline of the AES is for the side that streams, and the side that makes the music can choose the loudness that suits the song (commentary by a mastering engineer) ([S070](sources.md#s070))
- Broadcast programs are matched to -23 LUFS (EBU R 128). When they are passed on to streaming, sending them unchanged at first is also recommended (supplement s2 of the same document) ([S151](sources.md#s151))
- Loudness is for the maker to choose. Make the sound as you intend it, without fitting it to the playback system (Apple) ([S068](sources.md#s068))
- The target for internet streaming outside broadcasting has not settled on a single number (a report of the ITU-R, 2018) ([S268](sources.md#s268))

**How to choose:** Decide by where it goes. For broadcasting, follow the rules of that station. For music streaming, compare with a reference track at matched loudness and choose the loudness that suits the song. -14 is the loudness to which playback is matched, not a pass mark. If in doubt, take around -14 LUFS as a starting point for trials, and decide by whether it is free of distortion and by how it sounds next to a song of the same kind at matched loudness (inference).

### How much margin to leave at the maximum

- Below -1 dBTP (the highest point of the wave once it is joined up again). If you finish louder than -14 LUFS, below -2 dBTP (Spotify) ([S067](sources.md#s067))
- A margin of at least 1 dB (Apple) ([S216](sources.md#s216))
- In production, -1 dBTP at most. Lower still for some destinations (EBU R 128) ([S151](sources.md#s151))
- Start with the limiter ceiling at -1.0 to -0.3 dBFS. If you measure with True Peak, there is also the method of going up to near -0.1 (the writer of an article, iZotope) ([S212](sources.md#s212))

**How to choose:** For streaming and video, stay at -1 dBTP or lower, and if you finish on the loud side, at -2 dBTP or lower. Use -0.3 or -0.1 only after checking the rules of the destination.

### What to look at to judge the recording level

- Keep the average at about -18 dBFS (-20 is fine too), and the maximum up to about -10 dBFS (a magazine writer) ([S190](sources.md#s190))
- Keep the loudest place at least 10 dB below 0 dBFS (Neumann, a microphone company) ([S269](sources.md#s269))
- Up to -6 dBFS at the maximum, about -18 dBFS on average (sE Electronics, a microphone company) ([S270](sources.md#s270))

**How to choose:** To compare the 3 recommendations for a 24-bit recording, check peak and average levels separately. Keeping peaks at or below -10 dBFS does not guarantee an average near -18 dBFS.

### Whether to always listen at the same volume or to change it

- Always listen at the same volume (a mix engineer) ([S018](sources.md#s018))
- Settle on one volume, between 75 and 85 dB SPL (a unit of how strong a sound is) depending on the room (the writer of an article, iZotope) ([S057](sources.md#s057))
- Besides the base volume, also check at a volume 12–20 dB lower. The base for a small room is 70–73 dB SPL (iZotope) ([S215](sources.md#s215))
- Compare at different volumes too, because how much low and high sounds stand out changes with the volume (an engineer) ([S235](sources.md#s235))

**How to choose:** You can do both. Use the same volume while deciding, and change to a low volume and so on only for the final check (inference).

### How often to rest

- Up to 15–20 minutes at a stretch (ITU-R BS.1284-3, tests of sound quality) ([S224](sources.md#s224))
- Up to 20–30 minutes (ITU-R BS.1116-3, tests of small differences) ([S054](sources.md#s054))
- 5–10 minutes about every 30 minutes (a magazine writer, work on headphones) ([S234](sources.md#s234))
- About 45 minutes (an engineer, vocal editing) ([S180](sources.md#s180))
- Every 60–90 minutes (an engineer, mixing) ([S018](sources.md#s018))

**How to choose:** For fine comparisons that choose the better one, go by the shorter times (15–30 minutes). For editing, where your hands are at work, 45–90 minutes is fine too.

### Whether you may finish on headphones alone

- Both headphones and speakers are really needed. But if the room and the speakers are not good, headphones can be more reliable (a magazine writer, 2006) ([S236](sources.md#s236))
- There are difficulties, but with practice you can get good results (the same writer, 2003) ([S234](sources.md#s234))

**How to choose:** If you can use both, check on both. If you have only headphones, make up for the left/right position and the low sounds by comparing with a reference track and by playing the song on other devices.

### How closely to follow the rough mix (demo)

- Some people treat it as a loose guide, and some first make the mix the same and then improve it. Neither is wrong (an engineer) ([S213](sources.md#s213))
- Sometimes the sound of the demo is meant to be kept, and sometimes it only shows the direction. About 77% of the people answered that they use the demo mix as a guide (researchers, a questionnaire with 22 people) ([S237](sources.md#s237))

**How to choose:** Before starting, ask which places of the demo are "to be kept" and which are "only a guide", and write it down.

### How often to listen to the reference track

- At least every 15 minutes (Mastering The Mix, an explanatory article) ([S271](sources.md#s271))
- Only before starting, during rests, and when the rough balance is done. If you compare too closely, you lose sight of the sound you are aiming for (an engineer) ([S058](sources.md#s058))

**How to choose:** If you rest every 15–30 minutes and listen briefly to the reference track after each rest, you come close to both (inference).

### Whether to cut the parts without singing between the vocals

- In a song with many instruments, you may clean up to just before the next breath. In a song with few instruments, turn it down instead of deleting it (a magazine writer) ([S193](sources.md#s193))
- Do not cut everything by reflex. A small background noise that suddenly disappears stands out all the more. If you cut, do it at a break of the song or on a strong beat (an engineer) ([S196](sources.md#s196))

**How to choose:** Listen together with the backing track. If you can hear the cut, turn it down instead of deleting it. If the backing track is so thick that you cannot hear it, you may cut and clean up. In either case, keep the breath before a phrase.

## What could not be confirmed

- An official loudness number set by YouTube was not found. An official text that says clearly that YouTube compresses uploaded sound again was not found either. The only way to know how it behaves now is to upload a video and check ([C19](#c19)).
- The originals of the guideline for streaming loudness (AES TD1008) and of the standard that followed it (AES77) could not be opened. Only commentary on them was read, so they are not used as support.
- No source was found that directly recommends this procedure: a person in another place sends a test recording, is told that it passed, and then does the real recording ([C3](#c3)). Several sources mention testing the loudest place before recording.
- No study was found that directly examined whether a difference in loudness of only about 1 dB changes preference ([C22](#c22)).
- The numbers for the length of listening comparisons, for rests and for hiding which is which come from standards for testing audio equipment and data compression. No study was found on whether the same numbers are best when deciding a preference between mixes ([C23](#c23), [C24](#c24), [C27](#c27)).
- No study was found that directly examined the number of candidates, the number of rounds of changes or the order of learning that suits people with little experience. The "2, 3 at most" in [C25](#c25), the "4 things" in [C31](#c31) and the "4 places" in [C34](#c34) are inferences. The "up to 3" in [C35](#c35) is the advice of 1 engineer.
- No material was found on how to divide the roles when a conversational AI helps with production ([C32](#c32)).
- Of the study on vocal level and listening order (2022), the study on trained and untrained listeners (2003), and the study on the level of vocal and backing track (2023), only the abstracts were read.
- Edition 6 of ITU-R BS.1770 came out in December 2026. The explanations of Spotify and others do not give the edition number, so it is not known which edition they measure with.
