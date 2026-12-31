"""Check a project folder chosen by the user without creating or changing it.

Give the absolute path, including the last folder even when the DAW will create it.
Only that last folder may be missing. After saving, pass the folder actually used
with --actual. Use the resolved path printed by the first check as the expected one.
Exit status: 0 paths passed these checks, 1 temporary or different destination,
2 cannot check. This cannot prove that storage is permanent or that a DAW can write.
"""
import argparse
import os
from pathlib import Path
import sys


def temporary_roots(folder):
    roots = [Path(value) for key in ("TMPDIR", "TMP", "TEMP") if (value := os.getenv(key))]
    if os.name == "posix":
        roots.extend(map(Path, ("/tmp", "/var/tmp", "/dev/shm")))
    if sys.platform == "darwin":
        roots.extend(p for p in (folder, *folder.parents) if p.match("/private/var/folders/*/*/[Tt]"))
    return roots


def check(path, planned=False):
    if not path.is_absolute():
        raise ValueError(f"{path}: expected an absolute path")
    try:
        resolved = folder = path.resolve(strict=True)
    except FileNotFoundError:
        if not planned or path.is_symlink() or path.name == "..":
            raise
        folder = path.parent.resolve(strict=True)
        resolved = folder / path.name
    if not folder.is_dir():
        raise ValueError(f"{folder}: expected a directory")
    # On a case-insensitive volume, different spellings can name the same directory.
    ancestors = [p.stat() for p in (folder, *folder.parents)]
    for root in temporary_roots(folder):
        target = root.resolve()
        try:
            state = target.stat()
        except FileNotFoundError:
            same = False
        else:
            same = any(os.path.samestat(state, parent) for parent in ancestors)
        if same or path == root or root in path.parents or resolved == target or target in resolved.parents:
            sys.exit(f"{path}: temporary location ({root}). Ask the user for a permanent folder.")
    if not os.access(folder, os.W_OK | os.X_OK):
        raise ValueError(f"{folder}: no write or search access")
    return resolved


def project_folder(folder, actual=None):
    expected = check(folder, planned=actual is None)
    if actual is not None:
        saved = check(actual)
        if not saved.samefile(expected):
            sys.exit(f"different project folder: expected {expected}, found {saved}")
    return expected


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--actual", type=Path, help="existing project folder after saving or on resuming")
    args = parser.parse_args()
    try:
        print(f"project folder: {project_folder(args.folder, args.actual)}")
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(2, f"cannot check project folder: {error}\n")


if __name__ == "__main__":
    main()
