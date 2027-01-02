"""Copy the sound of a track that Logic Pro has just bounced in place out of the project, never the sound of an earlier time. Needs Python 3 and ffmpeg.

usage: take_bounce.py start PROJECT.logicx                                      once, BEFORE the first track is bounced
       take_bounce.py take PROJECT.logicx TRACK=OUT.wav [TRACK=OUT.wav ...] [--minutes 3]       after OK was pressed, before the undo
Logic writes the sound of TRACK to Media/Audio Files/TRACK_bip.wav. When an older one is still there, the new one is called
TRACK_bip_1.wav, and whoever goes by the name alone measures the old sound again. start remembers which ones are there now.
take waits for one of TRACK that was not there or has changed, copies it to OUT.wav and remembers it, so start is not needed again
between two tracks. A file is finished when it has kept its size for 2 seconds and ffmpeg can read it. take ends as soon as all are copied;
--minutes is how long it waits at most. A track as long as a song can take nearly two minutes.
OUT.wav is never overwritten. Nothing in the project is changed or deleted: take ends with the number and size of the bounced files
that are still there, which stay after the undo.
Exit status: 0 every sound is copied, 2 not (the tracks are named: was OK pressed, is the track muted?). It cannot tell whether the
sound is right.
"""
import argparse, hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile, time, unicodedata
from ending import stop

def plain(name): return unicodedata.normalize("NFC", name)
def bounced(folder):
    found = {}
    for entry in os.scandir(folder):
        name = re.fullmatch(r"(.+)_bip(_\d+)?\.wav", plain(entry.name))
        if not name: continue
        try: state = entry.stat(); found[entry.name] = name[1], [state.st_mtime_ns, state.st_size]
        except FileNotFoundError: pass
    return found
def told(found): return ", ".join(f"{name} of {time.strftime('%m-%d %H:%M:%S', time.localtime(state[0] / 1e9))}" for name, (track, state) in sorted(found.items(), key=lambda one: one[1][1])) or "none"
def readable(path): return not subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(path), "-f", "null", "-"], capture_output=True).returncode

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("what", choices=["start", "take"]); parser.add_argument("project", type=pathlib.Path)
parser.add_argument("sounds", nargs="*", metavar="TRACK=OUT.wav"); parser.add_argument("--minutes", type=float, default=3)
args = parser.parse_args(); folder = args.project / "Media" / "Audio Files"
if not folder.is_dir(): stop(f"{folder}: no such folder")
known = pathlib.Path(tempfile.gettempdir()) / f"take_bounce-{hashlib.sha256(str(folder.resolve()).encode()).hexdigest()[:16]}.json"
if args.what == "start":
    if args.sounds: stop("start takes only the project")
    there = bounced(folder); known.write_text(json.dumps({name: state for name, (track, state) in there.items()}))
    print(f"ready; bounced files from before: {told(there)}"); sys.exit(0)

if not args.sounds: stop("which track? TRACK=OUT.wav")
wanted = {}
for text in args.sounds:
    track, mark, out = text.partition("="); track, out = plain(track), pathlib.Path(out)
    if not track or out.suffix.lower() != ".wav": stop(f"{text}: write TRACK=OUT.wav")
    if track in wanted: stop(f"{track}: named twice")
    if out.exists() or out in wanted.values(): stop(f"{out}: is there already and is not overwritten. Nothing was copied: run take again with another name, before you bounce again")
    if not out.parent.is_dir(): stop(f"{out.parent}: no such folder")
    wanted[track] = out
if not known.exists(): stop(f"start was not run before the bounce, so old and new cannot be told apart. There now: {told(bounced(folder))}")

seen, since, begun = json.loads(known.read_text()), {}, time.time()
while wanted and time.time() < begun + args.minutes * 60:
    fresh = {}
    for name, (track, state) in bounced(folder).items():
        if track in wanted and seen.get(name) != state and state > fresh.get(track, ("", [0, 0]))[1]: fresh[track] = name, state
    for track, (name, state) in fresh.items():
        if since.get(track, (None,))[0] != (name, state): since[track] = (name, state), time.time(); continue
        if time.time() - since[track][1] < 2 or not readable(folder / name): continue
        out = wanted.pop(track); half = out.with_name(out.name + ".part"); shutil.copyfile(folder / name, half); half.rename(out)
        seen[name] = state; known.write_text(json.dumps(seen))
        print(f"{track}: {name}, written {time.time() - state[0] / 1e9:.0f} s ago -> {out}", flush=True)
    if wanted: time.sleep(.25)
there = bounced(folder)
if there: print(f"still in the project: {len(there)} bounced files, {sum(state[1] for track, state in there.values()) / 1e6:.0f} MB. After the undo, follow the cleanup rules before removing any files.")
if wanted: stop(f"no new sound of {', '.join(wanted)} within {args.minutes:g} min. Was OK pressed? A muted track makes none. There now: {told(there)}")
