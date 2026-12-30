"""Is there original audio in a sound of your own? Make it once more while all audio of the project is unreadable, and compare the files.

usage: rebuild_blind.py MADE --hide FOLDER[,FOLDER ...] [--show PATH[,PATH ...]] -- COMMAND ... OUT ...
For macOS (sandbox-exec) and Python 3. For a part that looks like the original although it was made without it: the same factory sample, or a
computed tone of the same pitch. The wave cannot tell the two cases apart, the way it was made can.
MADE     the folder with the files that are used in the song. Its audio is hidden too
--hide   folders whose audio files no program of COMMAND can read or change: the whole project, and every other place where the original, its
         stems or pieces of them lie, such as a scratch folder. Folders that a link in there leads to are hidden as well
--show   files or folders in there that stay readable, because COMMAND needs them: only sounds that are known to hold no original audio
         Both can be given more than once; a path with a comma in it needs its own --hide or --show
COMMAND  makes the files again. The word OUT in it becomes a new folder, which is deleted afterwards. Every file in it is compared with the file
         of the same name, and the same subfolder, in MADE. COMMAND really runs, once or twice. Only audio files are protected from it: it must
         write nothing but OUT, or it changes your notes, settings and projects
Audio files are told by the end of their names (.wav .wave .bwf .aif .aiff .aifc .caf .au .snd .flac .ape .wv .mp3 .m4a .m4b .aac .ogg .oga .opus
.wma .mp4 .m4v .mov .mkv .mka .webm .w64 .rf64 .raw .pcm .f32). Under another name, such as .npy, they are not hidden. A sound that a running app
plays or reads for COMMAND is not covered either.
Numbers that were measured on the original (pitches, levels) can still be read: this shows that no audio went in, not that nothing was measured.
When files differ, COMMAND runs a second time with everything readable, but still not changeable, to see whether it ever makes the same file twice.
Exit status: 0 every file that is also in MADE came out the same to the last byte, and a sound was among them (this says nothing about files
listed as NOT MADE AGAIN), 1 a file is different only when the audio is hidden, 2 it could not be decided.
"""
import filecmp, os, pathlib, subprocess, sys, tempfile

AUDIO = "wav wave bwf aif aiff aifc caf au snd flac ape wv mp3 m4a m4b aac ogg oga opus wma mp4 m4v mov mkv mka webm w64 rf64 raw pcm f32".split()

def stop(message): print(message, file=sys.stderr); sys.exit(2)

def quoted(path): return '"' + str(path).replace("\\", "\\\\").replace('"', '\\"') + '"'

def audio_in(place):
    """all audio files in a folder, or the file itself; links are followed to the file they stand for"""
    if place.is_file(): return {place}
    return {pathlib.Path(folder, name).resolve() for folder, _, names in os.walk(place) for name in names if name.lower().rsplit(".", 1)[-1] in AUDIO}

def with_linked(folders):
    """the folders, and every folder outside of them that a link in them leads to"""
    todo, found = list(folders), []
    while todo:
        place = todo.pop(0)
        if any(place == folder or folder in place.parents for folder in found): continue
        found.append(place); todo += [pathlib.Path(folder, name).resolve() for folder, names, _ in os.walk(place) for name in names if os.path.islink(os.path.join(folder, name))]
    return found

def run(command, out, rules):
    whole = [str(out) + word[3:] if word == "OUT" or word.startswith("OUT/") else word for word in command]
    result = subprocess.run(["sandbox-exec", "-p", rules] + whole, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    return result.returncode, result.stdout.decode("utf-8", "replace").strip()

def files_of(folder): return sorted(str(path.relative_to(folder)) for path in folder.rglob("*") if path.is_file() and path.name != ".DS_Store")

def main():
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]: print(__doc__); return 0
    if "--" not in sys.argv: stop("write -- before the command. See --help")
    cut = sys.argv.index("--"); mine, command = sys.argv[1:cut], sys.argv[cut + 1:]; named = {"--hide": [], "--show": []}; made = []
    while mine:
        word = mine.pop(0)
        if word in named:
            if not mine: stop(f"{word} needs a folder")
            given = mine.pop(0); named[word] += [given] if os.path.exists(os.path.expanduser(given)) else given.split(",")
        elif word.startswith("-"): stop(f"unknown: {word}. See --help")
        else: made.append(word)
    if len(made) != 1 or not named["--hide"] or not command: stop("needs MADE, --hide and a command. See --help")
    if not any(word == "OUT" or word.startswith("OUT/") for word in command): stop("the command must write into OUT")
    made, hide, show = pathlib.Path(made[0]).resolve(), *([pathlib.Path(path).expanduser().resolve() for path in named[key]] for key in ("--hide", "--show"))
    for path in [made] + hide:
        if not path.is_dir(): stop(f"not a folder: {path}")
    if not any(map(audio_in, hide)): stop("there is no audio file to hide in " + ", ".join(map(str, hide)))
    for path in show:
        if not path.exists(): stop(f"not found: {path}")
        if not any(folder == path or folder in path.parents for folder in hide): stop(f"--show {path} is not in a folder of --hide")
        if any(path == folder or path in folder.parents for folder in hide): stop(f"--show {path} would open a whole folder of --hide")
    hide = with_linked(hide + [made]); seen = set().union(*map(audio_in, show)) if show else set()
    for path in sorted(seen):
        if not any(path == place or place in path.parents for place in show): stop(f"a link in --show leads to {path}. If that is a sound of your own, name it in --show too")
    hidden = set().union(*map(audio_in, hide)) - seen
    if not hidden: stop("--show leaves nothing to hide")
    ending = r'(regex #"\.(' + "|".join("".join(f"[{c}{c.upper()}]" if c.isalpha() else c for c in end) for end in AUDIO) + r')$")'
    places = [f"(require-all (subpath {quoted(folder)}) {ending})" for folder in hide] + [f"(literal {quoted(path)})" for path in sorted(hidden) if not any(folder in path.parents for folder in hide)]
    rules = "(version 1)\n(allow default)\n" + "".join(f"(deny file-read* {place})\n(deny file-write* {place})\n" for place in places)
    rules += "".join(f"(allow file-read* ({'subpath' if path.is_dir() else 'literal'} {quoted(path)}))\n" for path in show)
    guard = "(version 1)\n(allow default)\n" + "".join(f"(deny file-write* {place})\n" for place in places)      # for the second run
    probe = min(hidden)
    if subprocess.run(["sandbox-exec", "-p", rules, "/usr/bin/head", "-c", "1", str(probe)], capture_output=True).returncode == 0: stop(f"the audio could not be hidden: {probe} can still be read")
    if subprocess.run(["sandbox-exec", "-p", rules, "/usr/bin/true"], capture_output=True).returncode: stop("sandbox-exec does not work here")
    print(f"hidden: {len(hidden)} audio files. Readable in there: {len(seen)}" + "".join(f"\n  {path}" for path in show))
    with tempfile.TemporaryDirectory(prefix="rebuild-blind-") as work:
        work = pathlib.Path(work).resolve(); own = f"(allow file-read* file-write* (subpath {quoted(work)}))\n"; blind = work / "blind"; blind.mkdir(); status, said = run(command, blind, rules + own)
        if status: stop(f"the command ended with {status}. Either it reads a hidden file, or it fails anyway:\n" + "\n".join(said.splitlines()[-6:]))
        for path in blind.rglob("*"):
            if path.is_symlink() and blind not in path.resolve().parents: stop(f"{path.relative_to(blind)} is only a link to {path.resolve()}: it was not made again")
        new = files_of(blind); known = [name for name in new if (made / name).is_file()]; other = []
        if not known: stop(f"the command made {len(new)} files, none with the name of a file in {made}")
        if not any(name.lower().rsplit(".", 1)[-1] in AUDIO for name in known): stop("no sound was compared, only " + ", ".join(known))
        for name in known:
            if (made / name).resolve() in seen: stop(f"{name} itself is readable through --show: the command could copy it")
        different = [name for name in known if not filecmp.cmp(blind / name, made / name, shallow=False)]
        if different:
            free = work / "free"; free.mkdir(); status, said = run(command, free, guard + own)
            if status: stop(f"with everything readable the command ended with {status}:\n" + "\n".join(said.splitlines()[-6:]))
            other = [name for name in different if not (free / name).is_file() or not filecmp.cmp(free / name, made / name, shallow=False)]
        for name in known: print(("cannot tell " if name in other else "DIFFERENT   " if name in different else "same        ") + name)
        for name in new:
            if name not in known: print("not in MADE " + name)
        for path in sorted(audio_in(made)):
            if made in path.parents and str(path.relative_to(made)) not in new: print(f"NOT MADE AGAIN {path.relative_to(made)}")
        print(f"{len(known)} files compared, {len(known) - len(different)} the same, {len(different) - len(other)} different, {len(other)} cannot be told")
        if other: print("cannot tell: also with everything readable the file does not come out like the one in MADE. It was made another way, or comes out differently each time")
        return 1 if len(different) > len(other) else 2 if other else 0

if __name__ == "__main__": sys.exit(main())
