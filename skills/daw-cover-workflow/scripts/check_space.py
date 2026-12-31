"""Is there room on the disk, and have the folders used for work grown too large? Needs Python 3 and macOS. DELETES NOTHING.

usage: check_space.py FOLDER [FOLDER ...] [--min-free GB] [--max-folder GB]
FOLDER is a place where sounds are written during the work, such as the working folder or the folder of the exports.
Prints the free space of the disk, the size of each folder, and what is largest in it by name and by kind of file. Links are
not followed: "link" is behind the name, and deleting it leaves the sound it points to.
"frees" is what deleting this one entry alone gives back. It is less than the size when files share their contents (APFS clones): a copy
made by the Finder or by cp -c takes no room, so neither the copy nor the original frees anything until both are gone. It can be too
high when a copy was changed in part, or when a snapshot of the disk still holds the contents.
Exit status: 0 within the chosen limits, 1 below --min-free (default 20 GB) or above --max-folder (default 10 GB),
2 could not measure. Choose positive limits for the planned writes and backups. A GB is 1024 MB as in df -h.
Shared contents count in full for each file in the folder size.
"""
import argparse, collections, ctypes, math, os, pathlib, shutil, struct
from midi_notes import stop

GB, SHOWN, SMALL = 1024 ** 3, 8, 10 * 1024 ** 2

def limit(text):
    value = float(text)
    if not math.isfinite(value) or value <= 0: raise argparse.ArgumentTypeError("expected a positive finite size in GB")
    return value

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--min-free", type=limit, default=20)
parser.add_argument("--max-folder", type=limit, default=10)
parser.add_argument("folders", nargs="+", type=pathlib.Path); args = parser.parse_args()
trouble, unread, seen = 0, [], set()
PRIVATE, CLONE_ID, CLONES, NO_FOLLOW, EXTENDED = 0x8, 0x100, 0x1000, 0x1, 0x20                 # see man getattrlist
system = ctypes.CDLL(None)

class Wanted(ctypes.Structure): _fields_ = [("count", ctypes.c_ushort), ("reserved", ctypes.c_ushort)] + [(name, ctypes.c_uint32) for name in ("common", "volume", "folder", "file", "fork")]

def shared(path, size):
    """(bytes that only this file holds, id of its contents, number of files that share them); a disk that cannot tell shares nothing"""
    room = ctypes.create_string_buffer(64)
    if system.getattrlist(os.fsencode(path), ctypes.byref(Wanted(5, 0, 0, 0, 0, 0, PRIVATE | CLONE_ID | CLONES)), room, 64, NO_FOLLOW | EXTENDED): return size, 0, 1
    return struct.unpack_from("<qQI", room, 4)

def frees(files):
    """Bytes that come back when all these files are deleted: contents that are shared come back only with the last file that holds them"""
    total, groups = 0, collections.defaultdict(list)
    for size, own, contents, clones, names, found in files:
        if found < names: continue                                                          # the file has another name elsewhere
        total += own
        if clones > 1: groups[contents].append((size - own, clones))
    return total + sum(group[0][0] for group in groups.values() if len(group) >= group[0][1])

def words(size): return f"{size / GB:7.1f} GB" if size >= GB else f"{size / 1024 ** 2:7.0f} MB"

def size_of(path, kinds):
    """Bytes on the disk of a file or of everything below a folder, and what frees() needs of every file; a file with two names counts once"""
    total, waiting, files = 0, [path], {}
    while waiting:
        one = waiting.pop()
        try:
            state = one.lstat(); folder = one.is_dir() and not one.is_symlink()
            if folder: waiting += one.iterdir()
        except OSError as error: unread.append(str(error)); continue
        key, size = (state.st_dev, state.st_ino), state.st_blocks * 512
        if key in files: files[key][-1] += 1
        elif not folder: files[key] = [size, *shared(one, size), state.st_nlink, 1]
        if key in seen: continue
        seen.add(key); total += size
        if not folder: kinds[one.suffix.lower() or "no ending"] += size
    return total, files

for folder in args.folders:
    if not folder.is_dir(): stop(f"{folder}: no such folder")
disks = {folder.stat().st_dev: folder for folder in args.folders}
for folder in disks.values():
    free = shutil.disk_usage(folder).free / GB; trouble |= free < args.min_free
    print(f"{free:7.1f} GB free on the disk of {folder}" + (f"  LESS THAN {args.min_free} GB" if free < args.min_free else ""))
for folder in args.folders:
    seen.clear(); kinds = collections.Counter()
    try: inside = {one: size_of(one, kinds) for one in folder.iterdir()}
    except OSError as error: stop(str(error))
    total = sum(size for size, _ in inside.values()) / GB; trouble |= total > args.max_folder; every = {}
    for _, files in inside.values():
        for key, file in files.items(): every[key] = [*file[:-1], file[-1] + (every[key][-1] if key in every else 0)]
    back = frees(every.values()) / GB
    print(f"{total:7.1f} GB in {folder}" + (f", deleting all of it frees {back:.1f} GB" if total - back >= .1 else "") + (f"  MORE THAN {args.max_folder} GB" if total > args.max_folder else ""))
    for one, (size, files) in sorted(inside.items(), key=lambda pair: -pair[1][0])[:SHOWN]:
        if size >= SMALL or one.is_symlink(): print(f"    {words(size)}  frees {words(frees(files.values()))}  {one.name}{'/' if one.is_dir() and not one.is_symlink() else ''}{'  link' if one.is_symlink() else ''}")
    print("    by kind: " + ", ".join(f"{kind} {words(size).strip()}" for kind, size in kinds.most_common(4)))
if unread: stop(f"{len(unread)} places could not be read, so the sizes are too small; the first: {unread[0]}")
print("make room: show the user this list and ask before deleting" if trouble else "there is room")
raise SystemExit(int(trouble))
