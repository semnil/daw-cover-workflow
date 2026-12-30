#!/usr/bin/env python3
"""Check audio file references in a saved Logic Pro project. Read-only. Requires Python 3.

usage: project_audio.py song.logicx                        list audio files and their status
       project_audio.py song.logicx --delete NAME.wav ...  check selected names without deleting anything

Save first. The script checks the saved project, including all alternatives and sampler references.
  used                        referenced by the project, even on a muted track
  unused, still registered    still listed in the project browser after removal from a track
  not registered              absent from the saved project lists
  newer than the last save    unlisted but changed since the save. Save and check again.
An unregistered file may still be needed elsewhere. The project's automatic backups do not restore audio.
Exit status: 0 all files used (--delete: all selected names have status "not registered"),
1 missing, unused, unregistered or newer files (--delete: at least one name needs review), 2 invalid project or filename.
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
        for n in names: print(f"{n}: {states.get(n, FREE)}")
        kept = [n for n in names if n in states]
        print(f"{len(names) - len(kept)} of {len(names)} not registered (excluding files newer than the last save). Check other uses before deleting any file.")
        sys.exit(bool(kept))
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
