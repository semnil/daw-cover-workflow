"""Wait until a DAW has finished writing its exported files. Needs Python 3 and ffmpeg.

usage: wait_exports.py FOLDER NAME [NAME ...] [--minutes 5]
START THIS BEFORE pressing the export button, in the background: it remembers what is in the folder now, so files of an
earlier export with the same names are not taken for the new ones. NAME is the file name, with or without .wav.
A file is finished when it is new or changed, has kept its size for 2 seconds, and ffmpeg can read it. Files that are not
named, such as the temporary ones a DAW writes, do not matter.
Exit status: 0 every file is finished, 2 time is over (the missing ones are named). It cannot tell whether the sound is right:
run check_export.py next.
"""
import argparse, pathlib, subprocess, sys, time
from midi_notes import stop

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("folder", type=pathlib.Path); parser.add_argument("names", nargs="+"); parser.add_argument("--minutes", type=float, default=5)
args = parser.parse_args(); args.names = [name[:-4] if name.lower().endswith(".wav") else name for name in args.names]
if not args.folder.is_dir(): stop(f"{args.folder}: no such folder")
def look():
    found = {}
    for name in args.names:
        try: state = (args.folder / f"{name}.wav").stat(); found[name] = state.st_mtime_ns, state.st_size
        except FileNotFoundError: pass
    return found

first, since, done, begun = look(), {}, set(), time.time()
print(f"waiting for {len(args.names)} files; {len(first)} of these names are there already and must change", flush=True)
while time.time() < begun + args.minutes * 60:
    for name, state in look().items():
        if name in done or state == first.get(name) or not state[1]: continue
        if since.get(name, (None,))[0] != state: since[name] = state, time.time()
        elif time.time() - since[name][1] >= 2 and not subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(args.folder / f"{name}.wav"), "-f", "null", "-"], capture_output=True).returncode: done.add(name)
    if len(done) == len(set(args.names)): print(f"all {len(done)} files are finished, {time.time() - begun:.0f} s"); sys.exit(0)
    time.sleep(.5)
stop(f"time is over, not finished: {', '.join(name for name in args.names if name not in done)}")
