"""Was the version raised together with the files that users receive? Reads only the commits: commit first. Needs Python 3 and git.
usage: version_raised.py BASE [--repo FOLDER]        BASE: the commit or branch to compare HEAD with, such as origin/main

Claude Code updates an installed plugin only when its version changes. A skill that was changed under the old number stays with the
author. Counted are the changes since HEAD left BASE, in a skill folder or a plugin.json, of the common plugin and of every part.
Exit status: 0 raised, or nothing to raise it for; 1 not raised; 2 the commits or the version could not be read."""
import argparse, json, re, subprocess, sys

SENT = re.compile(r"(daws/[^/]+/)?(skills/|\.(?:claude|grok|cursor)-plugin/plugin\.json$)")   # what an installed plugin works with
HOLDS = ".claude-plugin/plugin.json"


def stop(why): print(f"could not check: {why}"); sys.exit(2)

def git(repo, *words):
    try: done = subprocess.run(["git", "-C", repo, *words], capture_output=True, text=True)
    except OSError as error: stop(error)
    if done.returncode: stop(done.stderr.strip() or f"git {words[0]} failed")
    return done.stdout

def version(repo, commit):
    """The number as three integers. None: the file has none, or is not there yet"""
    if not git(repo, "ls-tree", "--name-only", commit, "--", HOLDS): return None
    try: text = json.loads(git(repo, "show", f"{commit}:{HOLDS}")).get("version")
    except ValueError: stop(f"{HOLDS} is not JSON in {commit}")
    if text is None: return None
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(text)): stop(f"the version {text!r} in {commit} is not three numbers")
    return tuple(map(int, text.split(".")))

def main():
    order = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    order.add_argument("base"); order.add_argument("--repo", default="."); given = order.parse_args()
    start = git(given.repo, "merge-base", given.base, "HEAD").strip()
    changed = [name for name in git(given.repo, "diff", "--name-only", "--no-renames", "-z", start, "HEAD").split("\0") if SENT.match(name)]
    if not changed: print("no skill and no plugin.json changed"); return 0
    before, now = (version(given.repo, commit) for commit in (start, "HEAD"))
    if now is None: stop(f"{HOLDS} has no version")
    shown = ".".join(map(str, now))
    if before is None or now > before: print(f"version {shown}: raised, {len(changed)} changed file(s)"); return 0
    print(f"version {shown}: NOT RAISED (it was {'.'.join(map(str, before))}), but these files changed:", *changed, sep="\n  "); return 1


if __name__ == "__main__": sys.exit(main())
