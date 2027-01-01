"""Run many checks side by side and give one line for each and one answer for all. Needs Python 3.

usage: run_checks.py checks.txt [--out FOLDER] [--accept NAME[,NAME] --review ID]
checks.txt has one check on each line:
  NAME: command              any command that ends with 0 (pass), 1 (something found) or 2 (could not measure). A command
                             that begins with the name of a script in this folder needs no path and no python3
  known NAME: command        a check that is expected to find something, because every finding was looked at and accepted.
                             Put the version, scope and reason on a # line immediately above it. Inspect the full reports, then use
                             --accept NAME --review ID with the printed review ID to record a finding (status 1) without
                             executing any commands. Use the same list and output folder. Each run replaces review.json.
                             Later a 1 counts as known only for the same list, name, mark, note, expanded command and output.
                             Records live in checks-known/LIST.reviews/NAME.json beside checks.txt. Review old records again.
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
not measure, or the list itself is wrong. In acceptance mode 0 only means the selected findings were recorded.
"""
import argparse, fcntl, hashlib, json, os, pathlib, re, shlex, string, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from midi_notes import stop

HERE, EACH = pathlib.Path(__file__).resolve().parent, 2       # processor cores for one check
parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("list"); parser.add_argument("--out")
parser.add_argument("--accept", type=lambda text: text.split(","), default=[])
parser.add_argument("--review", metavar="ID")
args = parser.parse_args()
if bool(args.accept) != (args.review is not None): parser.error("give --accept and --review together")
if len(set(args.accept)) != len(args.accept): parser.error("specify each check once")
listing = pathlib.Path(args.list).resolve(); listing.is_file() or stop(f"{args.list}: no such file")
checks, words, hints, marked = {}, {}, set(), False
reviews = {}
source = listing.read_bytes()
lines = source.decode("utf-8").splitlines()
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
                                 note=note[1:].strip() if note.startswith("#") else "", command=checks[check[2]][1], status=1)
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

def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def finding(name, output):
    report = output.decode("utf-8")
    return encode(dict(reviews[name], output=report)) if report.strip() else None

snapshot = folder / "review.json"
context = dict(listing=str(listing), source=digest(source), folder=str(folder))
if listing in (snapshot, *(folder / f"{name}.txt" for name in checks)): stop("keep the list separate from reports")
if args.accept:
    if not snapshot.is_file(): stop("no saved review in this output folder")
    saved = snapshot.read_bytes()
    if digest(saved) != args.review: stop("review ID does not match the saved run")
    run_data = json.loads(saved)
    if run_data["context"] != context: stop("the list or folder changed since review")
    with tempfile.TemporaryDirectory(dir=accepted) as staging:
        pending = []
        for name in args.accept:
            expected = run_data["findings"].get(name)
            if not expected: stop(f"{name}: no eligible finding in this run")
            record = finding(name, (folder / f"{name}.txt").read_bytes())
            if not record or digest(record) != expected: stop(f"{name}: report or command changed since review")
            path = pathlib.Path(staging) / f"{name}.json"
            path.write_bytes(record)
            pending.append(path)
        for path in pending: path.replace(accepted / path.name)
    print(f"recorded {', '.join(args.accept)} only, no checks run")
    raise SystemExit(0)

def save_run(findings):
    data = encode(dict(context=context, run=os.urandom(16).hex(), findings=findings))
    with tempfile.TemporaryDirectory(dir=folder) as staging:
        path = pathlib.Path(staging) / snapshot.name
        path.write_bytes(data)
        path.replace(snapshot)
    if findings: print(f"review {digest(data)}")

def run(name):
    begun = time.time()
    with open(folder / f"{name}.txt", "w", encoding="utf-8") as out:
        try: status = subprocess.run(checks[name][1], cwd=listing.parent, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, env={**os.environ, "CHECK_WORKERS": str(EACH)}).returncode
        except OSError as error: out.write(str(error)); status = 2
    return status if status in (0, 1) else 2, time.time() - begun

# Retire the previous ID before even the first output can change.
if snapshot.exists():
    previous = json.loads(snapshot.read_bytes())
    if not isinstance(previous, dict) or not {"context", "run", "findings"} <= previous.keys():
        stop("unrelated review.json, choose a separate output folder")
    save_run({})
with ThreadPoolExecutor(max(1, ((os.cpu_count() or 4) - 2) // EACH)) as pool: results = dict(zip(checks, pool.map(run, checks)))
worst, heard, findings = [], 0, {}
for name, (status, seconds) in results.items():
    known, output, kept = checks[name][0], folder / f"{name}.txt", accepted / f"{name}.json"
    raw = output.read_bytes()
    text = raw.decode("utf-8", "replace").strip().splitlines()
    record = finding(name, raw) if known and status == 1 and reviews[name]["note"] else None
    if record: findings[name] = digest(record)
    new = status == 1 and not (record and kept.is_file() and kept.read_bytes() == record)
    worst.append(2 if status == 2 else int(new)); heard += new and name in hints
    word = "could not measure" if status == 2 else ("NOT AS ACCEPTED" if known and kept.is_file() else "not accepted yet" if known else "to listen to" if name in hints else "FOUND") if new else "known" if status else "pass, no longer needs known" if known else "pass"
    print(f"{status} {word:18s} {seconds:4.0f} s  {name:24s} {text[-1][:110] if text else ''}")
if findings: save_run(findings)
found = f"{worst.count(1) - heard} wrong, {heard} to listen to" if marked else f"{worst.count(1)} found something"
print(f"{len(worst)} checks, {found}, {worst.count(2)} could not measure; outputs in {folder}")
raise SystemExit(max(worst))
