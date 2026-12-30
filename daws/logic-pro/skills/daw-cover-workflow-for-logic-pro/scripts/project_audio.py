#!/usr/bin/env python3
"""Which audio files does a Logic Pro project hold, and may a file be deleted from it? Reads only. Needs Python 3.

usage: project_audio.py song.logicx                        every file in Media/Audio Files, with what the project says about it
       project_audio.py song.logicx --delete NAME.wav ...  may these files be deleted?
A file is in one of three states. "used": a track plays it, a muted track too. "unused, still registered": no track plays it, but the
project still lists it, so it has to be taken out of the browser first. "not registered": the project does not know it any more.
Only the last may be deleted, and only if nobody needs the sound: the script cannot know that. A track that is deleted moves its file from the first state to the second, not to the third.
What is read is the project as it was SAVED (the time is printed): save first. A file that came into the folder after that is shown as
"newer than the last save" and may not be deleted, because the project may know it by now. A project with more than one alternative is read whole,
and a file that one of them uses is used. A sound that a sampler of the project plays counts as used too. The backups that Logic Pro keeps of earlier saves hold no audio, so going back to one of them
does not bring a deleted file back.
Exit status: 0 nothing is left over (with --delete: all may be deleted), 1 something is left over or missing (with --delete: one may not
be deleted), 2 the project or a name could not be used.
"""
import argparse, pathlib, plistlib, sys, time, unicodedata
sys.dont_write_bytecode = True
from ending import stop
USED, UNUSED, FREE, NEW = "used", "unused, still registered", "not registered", "newer than the last save"
def plain(name): return unicodedata.normalize("NFC", name)      # the disk and the project may write the same letters in two ways
def registered(project):
    """({name: USED or UNUSED}, time of the last save) over all alternatives"""
    states, saved = {}, []
    plists = sorted(p for p in project.glob("Alternatives/*/MetaData.plist"))
    if not plists: stop(f"{project}: no Alternatives/*/MetaData.plist, so this is no project of Logic Pro, or it is being saved")
    for path in plists:
        try: saved.append(min(path.stat().st_mtime, (path.parent / "ProjectData").stat().st_mtime)); data = plistlib.loads(path.read_bytes())      # the list is written after ProjectData
        except (OSError, ValueError, plistlib.InvalidFileException) as error: stop(f"{path}: {error}")
        if not isinstance(data, dict) or not all(isinstance(data.get(k), list) for k in ("AudioFiles", "UnusedAudioFiles")):
            stop(f"{path}: the lists AudioFiles and UnusedAudioFiles are not both there, so nothing can be said")
        for key in ["UnusedAudioFiles"] + [k for k in data if k != "UnusedAudioFiles" and isinstance(data[k], list)]:      # the samplers have lists of their own, with full paths
            state = UNUSED if key == "UnusedAudioFiles" else USED
            for entry in map(str, data[key]):
                outside, inside, name = entry.partition("/Media/Audio Files/")
                if entry.startswith("/"):
                    if not inside or not (project / "Media" / "Audio Files" / name).is_file(): continue      # a file outside the project
                elif entry.startswith("Audio Files/"): name = entry.split("/", 1)[-1]
                elif key in ("AudioFiles", "UnusedAudioFiles"): name = entry
                else: continue      # Samples/..., Impulse Responses/...: other folders of Media
                name = plain(name)
                if states.get(name) != USED: states[name] = state
    return states, max(saved)
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("project"); p.add_argument("--delete", nargs="+", metavar="NAME"); a = p.parse_args()
    project = pathlib.Path(a.project); folder = project / "Media" / "Audio Files"
    if not folder.is_dir(): stop(f"{folder}: no such folder")
    states, saved = registered(project)
    files = {plain(str(f.relative_to(folder))): f for f in folder.rglob("*") if f.is_file() and not f.name.startswith(".")}
    disk, listed, states = {n.casefold(): n for n in files}, states, {}      # the disk of a Mac takes Kick.wav and kick.wav for one file
    for n, state in listed.items():
        n = n if n in files else disk.get(n.casefold(), n)
        if states.get(n) != USED: states[n] = state
    for n, f in files.items():
        if n not in states and max(f.stat().st_ctime, f.lstat().st_ctime) > saved: states[n] = NEW
    print(f"saved {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(saved))}")
    if a.delete:
        def named(n):      # a path counts only when it leads into the folder of this project
            path = pathlib.Path(n); full, home = plain(str(path.parent.resolve() / path.name)), plain(str(folder.resolve())) + "/"
            return full[len(home):] if "/" in n and plain(n) not in files and full.startswith(home) else plain(n)
        names = [named(n) for n in a.delete]; unknown = [n for n in names if n not in files]
        if unknown: stop(f"not in {folder}: {', '.join(unknown)}")
        for n in names: print(f"{'may be deleted' if n not in states else 'NO, KEEP IT':15} {n}: {states.get(n, FREE)}")
        kept = [n for n in names if n in states]
        print(f"{len(names) - len(kept)} of {len(names)} may be deleted" + (f"; not {kept[0]}: {states[kept[0]]}" if kept else "")); sys.exit(bool(kept))
    over = 0
    for state in (USED, UNUSED, NEW, FREE):
        for n, f in sorted(files.items()):
            if states.get(n, FREE) == state: size = f.stat().st_size / 1e6; over += size if state != USED else 0; print(f"{state:25}{size:8.1f} MB  {n}")
    missing = [n for n in sorted(states) if n not in files]
    for n in missing: print(f"{'NO SUCH FILE':25}{'':11}  {n}: {states[n]}")
    count = lambda state: sum(states.get(n, FREE) == state for n in files)
    print(f"{len(files)} files: {count(USED)} used, {count(UNUSED)} unused but registered, {count(FREE)} not registered ({over:.0f} MB left over)" + (f"; {count(NEW)} newer than the last save, save first" if count(NEW) else "") + (f"; {len(missing)} MISSING, the first is {missing[0]}" if missing else ""))
    sys.exit(bool(missing or count(UNUSED) or count(FREE) or count(NEW)))
if __name__ == "__main__": main()
