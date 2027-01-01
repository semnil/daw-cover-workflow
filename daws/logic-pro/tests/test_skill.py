"""The text of the skill and what holds for its scripts. The names of the operations, the links to the general skill and the calls of its scripts
are checked against that skill, at the root of this repository."""
import ast, pathlib, re, shutil, subprocess, sys, tempfile, unittest
from made import ROOT, SCRIPTS, SKILL

SHARED = "ending.py",                        # used by the others, no command of its own
TEXTS, ALL = [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))], sorted(SCRIPTS.glob("*.py")); COMMANDS = [path for path in ALL if path.name not in SHARED]
WEB, GENERAL = "https://github.com/semnil/daw-cover-workflow/blob/main/", ROOT.parents[1]; THERE = GENERAL / "skills" / "daw-cover-workflow"


def anchors(path): return {re.sub(r"[^\w\- ]", "", line.lstrip("#").strip().lower()).replace(" ", "-") for line in path.read_text().splitlines() if re.match(r"#+ ", line)}
def links(path): return re.findall(r"\]\(([^)]+)\)", path.read_text())
def blocks(path): return re.findall(r"```(?:bash|text)\n(.*?)```", path.read_text(), re.S)
def calls(path): return [(line.strip(), *call) for block in blocks(path) for line in block.splitlines() for call in re.findall(r"python3 (\S+?)(\w+\.py)\"? (.*)", line)]
def options(words): return re.findall(r"(?<!\S)--[a-z][a-z0-9-]*", words)


class Texts(unittest.TestCase):
    def test_pickup_split_and_sampler_scope(self):
        ops = (SKILL / "references/operations.md").read_text()
        sounds = (SKILL / "references/instruments.md").read_text()
        for term in ("shared origin", "pickup", "missing stems", "one presentation save", "normal output level"):
            self.assertIn(term, ops)
        self.assertNotIn("controller 7 with 127", sounds)
        self.assertIn("last verified value", sounds)
        self.assertNotIn("minus the empty time before the first strong beat", ops)

    def test_echo_corrections_check_the_combined_return(self):
        page = (SKILL / "references" / "instruments.md").read_text()
        section = page.partition("## Delay left and right\n")[2].split("\n## ", 1)[0]
        self.assertIn("combined return", section)
        self.assertIn("shared delay twice", section)
        self.assertNotIn("both get the same delay", section)

    def leads(self, there, anchor):
        self.assertTrue(there.exists(), there)
        if anchor: self.assertIn(anchor, anchors(there))

    def test_the_head_of_the_skill(self):
        head = (SKILL / "SKILL.md").read_text().split("---")[1]; name = re.search(r"(?m)^name: *(.+)$", head)[1]; description = " ".join(head.partition("description: >-")[2].split())
        self.assertEqual(name, SKILL.name); self.assertGreater(len(description), 200); self.assertLessEqual(len(description), 1024)

    def test_every_link_leads_somewhere(self):
        """inside this skill, or in the repository by its address: this skill is installed without the rest"""
        for path in TEXTS:
            for target in links(path):
                if target.startswith("https://"): continue
                with self.subTest(text=path.name, link=target): name, _, anchor = target.partition("#"); there = (path.parent / name).resolve() if name else path; self.assertTrue(there.is_relative_to(SKILL)); self.leads(there, anchor)

    def test_every_link_by_address_leads_somewhere(self):
        targets = [(path, target) for path in TEXTS for target in links(path) if "/semnil/" in target]; self.assertGreater(len(targets), 10)
        for path, target in targets:
            with self.subTest(text=path.name, link=target): self.assertTrue(target.startswith(WEB)); name, _, anchor = target[len(WEB):].partition("#"); self.leads(GENERAL / name, anchor)

    def test_every_own_command_in_an_example_exists(self):
        own = [call for path in TEXTS for call in calls(path) if "$general" not in call[1]]; self.assertTrue(own)
        for line, folder, name, words in own:
            with self.subTest(line=line):
                self.assertEqual(folder, "scripts/"); self.assertTrue((SCRIPTS / name).exists())
                for option in options(words): self.assertIn(f'"{option}"', (SCRIPTS / name).read_text())

    def test_every_command_of_the_general_skill_in_an_example_exists(self):
        others = [call for path in TEXTS for call in calls(path) if "$general" in call[1]]; self.assertTrue(others)
        for line, folder, name, words in others:
            with self.subTest(line=line):
                self.assertEqual(folder, '"$general/scripts/'); script = THERE / "scripts" / name; self.assertTrue(script.exists())
                for option in options(words): self.assertIn(f'"{option}"', script.read_text())

    def test_every_script_that_is_named_exists(self):
        """here or in the general skill, with the options that stand beside its name"""
        for path in TEXTS:
            for name, words in set(re.findall(r"\b(\w+\.py)\b([^`\n]*)", path.read_text())):
                if name == "NAME.py": continue
                with self.subTest(text=path.name, script=name):
                    script = next((folder / name for folder in (SCRIPTS, THERE / "scripts") if (folder / name).exists()), None); self.assertIsNotNone(script)
                    for option in options(words): self.assertIn(f'"{option}"', script.read_text())

    def test_each_block_of_commands_stands_alone(self):
        """A shell forgets a variable from one call to the next, and .. of an installed skill can lead elsewhere"""
        for path in TEXTS:
            self.assertNotIn("../daw-cover-workflow", path.read_text())
            for block in blocks(path):
                for name in set(re.findall(r"\$\{?(\w+)", block)):
                    with self.subTest(text=path.name, variable=name): self.assertRegex(block.partition("$" + name)[0], rf"(?m)(?:^|[ ;]){name}=\S")

    def test_english_only(self):
        for path in [*TEXTS, *ALL, *pathlib.Path(__file__).parent.glob("*.py")]:
            with self.subTest(text=path.name): self.assertIsNone(re.search(r"[\u3040-\u30ff\u3400-\u9fff\uff00-\uffef]", path.read_text()))


class Operations(unittest.TestCase):
    """The names of references/daw.md of the general skill, under which its pages send the reader here"""
    def headings(self): return [name for page in ("operations.md", "instruments.md") for name in re.findall(r"(?m)^## (.+)$", (SKILL / "references" / page).read_text()) if name != "Where things are"]

    def test_the_same_names_in_the_same_order(self):
        wanted = re.findall(r"(?m)^### (.+)$", (THERE / "references" / "daw.md").read_text()); self.assertGreater(len(wanted), 20); self.assertEqual(self.headings(), wanted)

    def test_setup_and_split_use_the_common_rate_decision(self):
        text = (SKILL / "references" / "operations.md").read_text()
        decision = WEB + "skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate"
        with self.subTest(page="SKILL.md"):
            self.assertIn(decision, links(SKILL / "SKILL.md"))
        for heading in ("Set up a project", "Split a song", "Make a template"):
            with self.subTest(operation=heading):
                section = text.split("## " + heading, 1)[1].split("\n## ", 1)[0]
                self.assertIn(decision, section)

        setup = text.split("## Set up a project", 1)[1].split("\n## ", 1)[0]
        self.assertIn(WEB + "skills/daw-cover-workflow/references/start.md#use-the-daw-for-conversion", setup)
        self.assertIn("`Convert File`", setup)
        self.assertIn(WEB + "skills/daw-cover-workflow/references/start.md#verify-the-working-file", setup)

    def test_stems_lead_to_instruments_and_a_saved_draft(self):
        text = (SKILL / "references" / "operations.md").read_text()
        draft = WEB + "skills/daw-cover-workflow/SKILL.md#from-stems-to-a-playable-draft"
        for heading in ("Split a song", "Turn sound into notes"):
            section = text.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0]
            with self.subTest(operation=heading):
                self.assertIn(draft, section)
        notes = text.split("## Turn sound into notes\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("instruments.md#change-an-instrument", notes)
        self.assertIn("](#save-and-go-back)", notes)

    def test_draft_controls_are_separate_from_comparisons(self):
        text = (SKILL / "references" / "operations.md").read_text()
        target = WEB + "skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening"
        for heading in ("Turn sound into notes", "Group tracks", "Switch between rows"):
            section = text.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0]
            with self.subTest(operation=heading):
                self.assertIn(target, section)
        group = text.split("## Group tracks\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("](#hide-rows)", group)
        switch = text.split("## Switch between rows\n", 1)[1].split("\n## ", 1)[0]
        draft = next(line for line in switch.splitlines() if target in line)
        self.assertIn("`M`", draft)
        self.assertIn("`S`", draft)

    def test_full_mix_switch_uses_only_the_reference_track_solo(self):
        text = (SKILL / "references" / "operations.md").read_text()
        group = text.split("## Group tracks\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("full mix visible", group)
        draft = text.split("## Switch between rows\n", 1)[1].split("**For later comparisons:**", 1)[0]
        for rule in ("region mute", "region inspector", "Stereo Out", "one track", "parent", "guide", "full mix alone"):
            with self.subTest(rule=rule):
                self.assertIn(rule, draft)
        self.assertLess(draft.index("track mute"), draft.index("region mute"))
        self.assertIn("track mute returns", draft.split("full mix alone", 1)[1])

    def test_listening_markers_use_a_separate_set_and_check_jumps(self):
        text = (SKILL / "references" / "operations.md").read_text()
        section = text.split("## Mark passages for listening\n", 1)[1].split("\n## ", 1)[0]
        draft = text.split("## Turn sound into notes\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("](#mark-passages-for-listening)", draft.split("](#save-and-go-back)", 1)[0])
        self.assertIn("references/operations.md#mark-passages-for-listening", links(SKILL / "SKILL.md"))
        self.assertIn(WEB + "skills/daw-cover-workflow/SKILL.md#identify-passages-to-revisit", section)
        for item in ("New Set", "Marker List", "original set", "cycle", "click the name", "After saving", "not verified"):
            with self.subTest(item=item):
                self.assertIn(item, section)

    def test_listening_markers_keep_positions_inside_a_bar(self):
        text = (SKILL / "references" / "operations.md").read_text()
        section = text.split("## Mark passages for listening\n", 1)[1].split("\n## ", 1)[0]
        before, after = section.split("[Save]", 1)
        self.assertIn("`Options` → `Create Without Rounding`", before)
        self.assertNotIn("`Create`", before)
        self.assertIn("`Position`", before)
        self.assertIn("playhead position", after)

    def test_instruments_and_transposition_require_a_note_check(self):
        link = WEB + "skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio"
        for page, heading in (("instruments", "Change an instrument"), ("operations", "Transpose the notes")):
            with self.subTest(operation=heading):
                text = (SKILL / "references" / (page + ".md")).read_text()
                self.assertIn(link, text.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0])

    def test_entry_and_setup_refer_to_the_project_folder_check(self):
        link = WEB + "skills/daw-cover-workflow/references/start.md#choose-the-project-folder"
        self.assertIn(link, links(SKILL / "SKILL.md"))
        setup = (SKILL / "references" / "operations.md").read_text().split("## Set up a project", 1)[1].split("\n## ", 1)[0]
        self.assertIn(link, setup)
        self.assertNotIn("`Delete`", setup, "starting a song trial must not instruct the user to discard it")

    def test_comparison_and_bounce_refer_to_the_cleanup_rules(self):
        text = (SKILL / "references" / "operations.md").read_text()
        for heading in ("Switch between rows", "Bounce one track"):
            with self.subTest(operation=heading):
                section = text.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0]
                self.assertIn(WEB + "skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small", section)

    def test_every_operation_is_in_the_contents(self):
        """of its page, in the same order"""
        for page in ("operations.md", "instruments.md"):
            text = (SKILL / "references" / page).read_text(); line = next(line for line in text.splitlines() if line.startswith("Contents:")); self.assertEqual(re.findall(r"\]\(#([\w-]+)\)", line), [re.sub(r" ", "-", name.lower()) for name in re.findall(r"(?m)^## (.+)$", text)], page)

    def test_no_name_from_the_screen_is_in_the_general_skill(self):
        """Names in backticks that begin with a capital letter. Single letters are left out: scripts print L and R"""
        def names(paths): return {name for path in paths for name in re.findall(r"`([A-Z][^`\n]+)`", re.sub(r"```.*?```", "", path.read_text(), flags=re.S))}
        self.assertGreater(len(names(TEXTS)), 80); self.assertEqual(names([THERE / "SKILL.md", *(THERE / "references").glob("*.md")]) & names(TEXTS) - {"AXWindow"}, set())      # AXWindow is an answer of the tools


class Scripts(unittest.TestCase):
    def test_help_from_a_copy_of_the_folder(self):
        """The scripts need nothing outside their folder"""
        with tempfile.TemporaryDirectory(prefix="daw-cover-tests-") as folder:
            shutil.copytree(SCRIPTS, pathlib.Path(folder) / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
            for path in COMMANDS:
                done = subprocess.run([sys.executable, "-B", str(pathlib.Path(folder) / "scripts" / path.name), "--help"], capture_output=True, text=True)
                with self.subTest(script=path.name): self.assertEqual(done.returncode, 0, done.stderr); self.assertIn("usage", done.stdout)

    def test_every_script_is_tested_and_named(self):
        tests = "".join(path.read_text() for path in pathlib.Path(__file__).parent.glob("test_*.py") if path.name != pathlib.Path(__file__).name)
        for path in COMMANDS:
            with self.subTest(script=path.name): self.assertTrue(path.name in tests); self.assertIn(path.name, (SKILL / "SKILL.md").read_text())

    def test_a_script_that_writes_looks_for_an_older_file_first(self):
        for path in ALL:
            text = path.read_text()
            if re.search(r"\.write_bytes\(|copyfile\(|, \"wb\"\)", text): self.assertRegex(text, r"\bexists\(", path.name)

    @unittest.skipUnless(hasattr(sys, "stdlib_module_names"), "needs Python 3.10")
    def test_only_the_standard_library_is_used(self):
        own = {path.stem for path in ALL}
        for path in ALL:
            for part in ast.walk(ast.parse(path.read_text())):
                names = [one.name for one in part.names] if isinstance(part, ast.Import) else [part.module] if isinstance(part, ast.ImportFrom) else []
                for name in names:
                    with self.subTest(script=path.name, module=name): self.assertIn(name.split(".")[0], {*sys.stdlib_module_names, *own})
