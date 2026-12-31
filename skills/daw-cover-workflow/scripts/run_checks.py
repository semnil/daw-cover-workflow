"""Run many checks side by side and give one line for each and one answer for all. Needs Python 3.

usage: run_checks.py checks.txt [--out FOLDER] [--accept NAME[,NAME]]
checks.txt has one check on each line:
  NAME: command              any command that ends with 0 (pass), 1 (something found) or 2 (could not measure). A command
                             that begins with the name of a script in this folder needs no path and no python3
  known NAME: command        a check that is expected to find something, because every finding was looked at and accepted.
                             Put the version, scope and reason on a # line immediately above it. After review run once with
                             --accept NAME to save a finding (status 1) in checks-known/LIST.reviews/NAME.json beside checks.txt.
                             Later a 1 counts as known only for the same list, name, mark, note, expanded command and output.
                             No tolerance is inferred from printed numbers. Review old .txt records before accepting again.
  must NAME: command         a finding is a mistake: a lost note, silence, clipping, original audio, a wrong length, a part
                             that differs from its notes, its setting or its accepted trial (a part that plays an echo too)
  hint NAME: command         a finding is a difference from the original to look into: the level, the tone, the width, the
                             amount of echo or reverb. It still counts as found (exit status 1); only the word and the last
                             line are different. Both can stand beside known, as in "known hint NAME: command". A line
                             without a mark is a must; a list without any mark keeps the old last line (found something)
  WORD=value                 a value for $WORD in the commands below, such as a folder; spaces need no quotes here
  # text                     a note; empty lines are skipped
The commands run in the folder of checks.txt, so paths in it begin there. The whole output of every check is kept in FOLDER (default: checks-out beside checks.txt) as NAME.txt.
Two runs at the same time would overwrite each other's FOLDER, so the second one is refused. The same is true for files that
are made before the checks, such as a mix: whatever makes them has to refuse a second run by itself.
Two processor cores are always left free. Exit status: 0 all passed, 1 at least one found something, 2 at least one could
not measure, or the list itself is wrong.
"""
import argparse, fcntl, json, os, pathlib, re, shlex, string, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from midi_notes import stop

HERE, EACH = pathlib.Path(__file__).resolve().parent, 2       # processor cores for one check
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("list"); parser.add_argument("--out")
parser.add_argument("--accept", type=lambda text: text.split(","), default=[])
args = parser.parse_args(); listing = pathlib.Path(args.list).resolve(); listing.is_file() or stop(f"{args.list}: no such file")
checks, words, hints, marked = {}, {}, set(), False
reviews = {}
lines = listing.read_text("utf-8").splitlines()
for number, line in enumerate(lines, 1):
    line = line.strip(); word = re.fullmatch(r"([A-Za-z_]\w*)=(.*)", line); check = re.fullmatch(r"((?:(?:known|must|hint)\s+)*)([\w.-]+):\s+(.+)", line)
    if not line or line[0] == "#": continue
    try:
        if word: words[word[1]] = string.Template(word[2]).substitute(words); continue
        if not check or check[2].lower() in map(str.lower, checks): stop(f"{args.list}, line {number}: " + (f"the name {check[2]} is used twice" if check else "write it as NAME: command"))
        marks = check[1].split(); marked = marked or bool({"must", "hint"} & set(marks))
        if len(set(marks)) < len(marks) or {"must", "hint"} <= set(marks): stop(f"{args.list}, line {number}: {' '.join(marks)}: write each mark once, and only one of must and hint")
        command = [string.Template(part).substitute(words) for part in shlex.split(check[3])]
    except (KeyError, ValueError) as error: stop(f"{args.list}, line {number}: {error if isinstance(error, ValueError) else f'no value for ${error.args[0]}'}")
    script = HERE / command[0] if (HERE / command[0]).is_file() else command[0]
    if "hint" in marks: hints.add(check[2])
    checks[check[2]] = "known" in marks, [sys.executable, "-B", str(script), *command[1:]] if str(script).endswith(".py") else command
    if "known" in marks:
        note = lines[number - 2].strip() if number > 1 else ""
        reviews[check[2]] = dict(listing=listing.name, name=check[2], kind="hint" if "hint" in marks else "must",
                                 note=note[1:].strip() if note.startswith("#") else "", command=command)
if not checks: stop(f"{args.list}: no checks in it")
folder = pathlib.Path(args.out or listing.parent / "checks-out").resolve()
review_root = listing.parent / "checks-known"
accepted = review_root / f"{listing.name}.reviews"

def lock_folder(path):
    lock = open(path / ".lock", "a")
    try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: stop(f"another run is writing to {path}; wait until it is finished")
    return lock

for name in args.accept:
    if name not in reviews: stop(f"--accept {name}: there is no line with known before the name {name} in {args.list}")
    if not reviews[name]["note"]: stop(f"--accept {name}: put the version, scope and reason on a # line immediately above the check")
if folder in (review_root.resolve(), accepted.resolve()): stop("keep checks-known separate from the output folder")
folder.mkdir(parents=True, exist_ok=True)
output_lock = lock_folder(folder)
if reviews:
    accepted.mkdir(parents=True, exist_ok=True)
    review_lock = lock_folder(accepted)  # --out can differ between two runs of the same list

def matches_review(name, output):
    """Only a result with something to review can be accepted. Leave older text records alone."""
    try:
        report = output.read_bytes().decode("utf-8")
        if not report.strip(): return False
        record = json.dumps(dict(reviews[name], output=report), ensure_ascii=False, indent=2) + "\n"
        kept = accepted / f"{name}.json"
        if name in args.accept:
            with tempfile.TemporaryDirectory(dir=accepted) as staging:
                pending = pathlib.Path(staging) / kept.name
                pending.write_text(record, encoding="utf-8")
                pending.replace(kept)
        return kept.is_file() and kept.read_bytes() == record.encode("utf-8")
    except (OSError, UnicodeError) as error:
        stop(f"cannot compare the review of {name}: {error}")

def run(name):
    begun = time.time()
    with open(folder / f"{name}.txt", "w", encoding="utf-8") as out:
        try: status = subprocess.run(checks[name][1], cwd=listing.parent, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, env={**os.environ, "CHECK_WORKERS": str(EACH)}).returncode
        except OSError as error: out.write(str(error)); status = 2
    return status if status in (0, 1) else 2, time.time() - begun

with ThreadPoolExecutor(max(1, ((os.cpu_count() or 4) - 2) // EACH)) as pool: results = dict(zip(checks, pool.map(run, checks)))
worst, heard = [], 0
for name, (status, seconds) in results.items():
    known, output, kept = checks[name][0], folder / f"{name}.txt", accepted / f"{name}.json"; text = output.read_text("utf-8", "replace").strip().splitlines()
    new = status == 1 and not (known and matches_review(name, output))
    worst.append(2 if status == 2 else int(new)); heard += new and name in hints
    word = "could not measure" if status == 2 else ("NOT AS ACCEPTED" if known and kept.is_file() else "not accepted yet" if known else "to listen to" if name in hints else "FOUND") if new else "known" if status else "pass, no longer needs known" if known else "pass"
    print(f"{status} {word:18s} {seconds:4.0f} s  {name:24s} {text[-1][:110] if text else ''}")
found = f"{worst.count(1) - heard} wrong, {heard} to listen to" if marked else f"{worst.count(1)} found something"
print(f"{len(worst)} checks, {found}, {worst.count(2)} could not measure; outputs in {folder}")
raise SystemExit(max(worst))
