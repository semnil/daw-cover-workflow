"""The check for a forgotten version, on small repositories that are made here"""
import json, pathlib, shutil, subprocess, sys, tempfile, unittest
from made import ROOT

CHECK, MANIFEST = ROOT / "tests" / "version_raised.py", ".claude-plugin/plugin.json"


class Version(unittest.TestCase):
    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, self.d); self.git("init", "-q", "-b", "main")
        self.save({"skills/one/SKILL.md": "a", "daws/x/skills/two/SKILL.md": "a", "docs/a.md": "a", "tests/skills/a.py": "a"}, "1.9.0"); self.git("switch", "-qc", "work")

    def git(self, *words):
        return subprocess.run(["git", "-C", self.d, "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *words], check=True, capture_output=True, text=True).stdout

    def save(self, files, version=None):
        """Commits the files. A text of None removes the file; version writes the manifest, False without a number"""
        if version is not None: files = {**files, MANIFEST: json.dumps({"name": "one", **({"version": version} if version else {})})}
        for name, text in files.items():
            path = self.d / name; path.parent.mkdir(parents=True, exist_ok=True)
            if text is None: path.unlink()
            else: path.write_text(text)
        self.git("add", "-A"); self.git("commit", "-qm", "x")

    def expect(self, status, says, base="main"):
        done = subprocess.run([sys.executable, "-B", CHECK, base, "--repo", self.d], capture_output=True, text=True)
        self.assertEqual(done.returncode, status, done.stdout + done.stderr); self.assertIn(says, done.stdout)

    def test_a_changed_skill_with_a_higher_number(self): self.save({"skills/one/SKILL.md": "b"}, "1.10.0"); self.expect(0, "version 1.10.0: raised")

    def test_every_kind_of_change_under_the_old_number(self):
        for files in {"skills/one/SKILL.md": "b"}, {"daws/x/skills/two/SKILL.md": "b"}, {"skills/one/SKILL.md": None}, {"skills/one/ü.py": "b"}, {"daws/x/.claude-plugin/plugin.json": "{}"}, {"daws/x/.grok-plugin/plugin.json": "{}"}, {".cursor-plugin/plugin.json": "{}"}:
            with self.subTest(files=files): self.git("switch", "-qC", "work", "main"); self.save(files); self.expect(1, f"NOT RAISED (it was 1.9.0), but these files changed:\n  {next(iter(files))}")

    def test_a_skill_moved_away(self): self.git("mv", "skills/one", "docs/one"); self.git("commit", "-qm", "x"); self.expect(1, "skills/one/SKILL.md")
    def test_a_lower_number(self): self.save({"skills/one/SKILL.md": "b"}, "1.8.9"); self.expect(1, "version 1.8.9: NOT RAISED")
    def test_nothing_that_users_receive(self): self.save({"docs/a.md": "b", "tests/skills/a.py": "b"}); self.expect(0, "no skill")
    def test_the_first_number(self): self.git("switch", "-q", "main"); self.save({}, False); self.git("switch", "-qC", "work"); self.save({}, "1.0.0"); self.expect(0, "version 1.0.0: raised")

    def test_only_what_changed_since_the_branch_left(self):
        self.git("switch", "-q", "main"); self.save({"skills/one/SKILL.md": "c"}, "1.9.1"); self.git("switch", "-q", "work"); self.save({"docs/a.md": "b"}); self.expect(0, "no skill")

    def test_what_cannot_be_checked(self):
        self.expect(2, "could not check", base="0" * 40)
        for version in False, "1.9", "v2.0.0", "2.0.0-beta": self.git("switch", "-qC", "work", "main"); self.save({"skills/one/SKILL.md": "b"}, version); self.expect(2, "could not check")


if __name__ == "__main__": unittest.main()
