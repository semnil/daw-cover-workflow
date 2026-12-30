"""Does this voice say words, in which language, and which? Runs on this Mac only. Needs Python 3, ffmpeg and whisper-cli.

usage: heard_words.py voice.wav --from 60 --to 90 --model ggml-medium.bin [--count]
voice.wav is the voice alone, a stem of the song. --from and --to are seconds of that file.
--model is a model file of whisper.cpp that knows many languages; it is only read. To find one that is here already:
  mdfind 'kMDItemFSName == "ggml-*.bin"'
--count prints how many letters were heard, not the words: use it for sung lines, whose words must not get into notes.
The second pass omits 0.7 s at each end. Both transcripts must contain at least 8 letters and reach
a similarity score of at least 70%. Steady noise can produce the same spurious text twice,
so the script skips audio with little variation in level.
"Thanks for watching" and the like can be false detections in a passage without speech.
Use 20 seconds or more of the isolated voice track when possible. The accepted range is 4 to 120 seconds.
Short clips and full mixes can make language detection less reliable.
Not told: whether the voice speaks or sings, and which words are wrong: expect some.
Exit status: 0 transcripts passed and both language estimates agree with confidence of at least 0.8 each,
1 speech or language checks failed, 2 unusable input. Passing does not guarantee a correct transcript or language.
"""
import argparse, difflib, json, pathlib, re, shutil, subprocess, tempfile
from midi_notes import stop
from sound import RATE, decibel, load, power

EDGE = .7               # seconds left out at both ends in the second reading
STEADY = 5              # dB between the loud and the quiet moments; noise has less than 2, voices 14 and more
SAME = .7               # share of the letters that both readings must have in common
SURE = .8               # how sure the program must be of the language, both times
FEW = 8                 # letters: fewer are no words
SHORT, LONG = 20, 120   # seconds; the language is taken from the first 30

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("voice"); parser.add_argument("--from", dest="first", type=float, required=True); parser.add_argument("--to", type=float, required=True)
parser.add_argument("--model", required=True, type=pathlib.Path); parser.add_argument("--count", action="store_true"); args = parser.parse_args()
length = args.to - args.first
if args.first < 0 or not 4 <= length <= LONG: stop(f"--from and --to must be 4 to {LONG} seconds apart, and not before the file begins")
if not shutil.which("whisper-cli"): stop("whisper-cli is not on this Mac (Homebrew: whisper-cpp). Ask the user before installing it")
if not args.model.is_file(): stop(f"{args.model}: no such file")
sound = load(args.voice, args.first, "aformat=channel_layouts=mono,highpass=f=150")[0]
if len(sound) / RATE < length - .1: stop(f"{args.voice} ends before {args.to:g} s")
levels = sorted(decibel(power(sound, moment * .05, .05)) for moment in range(int(length * 20))); change = levels[len(levels) * 9 // 10] - levels[len(levels) // 10]
if change < STEADY: print(f"no voice: the loudness changes by {change:.1f} dB only, like silence or noise"); raise SystemExit(1)

def letters(text): return re.findall(r"[^\W\d_]", re.sub(r"\[.*?\]|\(.*?\)|\*.*?\*|\uff08.*?\uff09", "", text).lower())   # [Music], (applause): not words

with tempfile.TemporaryDirectory() as folder:
    names = [f"{folder}/{number}" for number in (1, 2)]
    for name, edge in zip(names, (0, EDGE)):
        done = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(args.first + edge), "-t", str(length - 2 * edge), "-i", args.voice, "-ac", "1", "-ar", "16000",
                               "-c:a", "pcm_s16le", name + ".wav"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if done.returncode: stop(f"cannot read {args.voice}: {done.stderr.strip()}")
    done = subprocess.run(["whisper-cli", "-m", str(args.model), "-l", "auto", "-nf", "-oj", *(word for name in names for word in ("-f", name + ".wav", "-of", name))],
                          capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL)
    sure = re.findall(r"auto-detected language: (\w+) \(p = ([\d.]+)\)", done.stderr)
    if done.returncode or not all(pathlib.Path(name + ".json").is_file() for name in names): stop("whisper-cli failed: " + done.stderr.strip()[-300:])
    if len(sure) < 2: stop(f"{args.model.name} does not tell languages apart; take a model without .en in its name")
    lines = [[(part["offsets"]["from"] / 1000, part["offsets"]["to"] / 1000, part["text"].strip()) for part in json.loads(pathlib.Path(name + ".json").read_text(errors="replace"))["transcription"]]
             for name in names]

heard = [letters(" ".join(text for _, _, text in reading)) for reading in lines]
same = difflib.SequenceMatcher(None, *heard, autojunk=False).ratio() if all(heard) else 0
(one, first), (two, second) = sure
print(f"{len(heard[0])} and {len(heard[1])} letters heard, {100 * same:.0f}% the same both times; language {one} ({float(first):.2f}) and {two} ({float(second):.2f})")
if min(map(len, heard)) < FEW or same < SAME: print("no words that can be trusted" + ("; with 20 seconds or more there may be" if length < SHORT else "")); raise SystemExit(1)
for start, end, text in lines[0]:
    if letters(text): print(f"  {args.first + start:6.1f} - {min(args.to, args.first + end):6.1f} s  {f'{len(letters(text))} letters' if args.count else text}")
if one == two and min(float(first), float(second)) >= SURE: print(f"words, language {one} (estimated)"); raise SystemExit(0)
print("words, but the language is not sure: two languages in this part, a part that is too short, or instruments in it"); raise SystemExit(1)
