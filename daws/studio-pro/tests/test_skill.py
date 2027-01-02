"""The text of the skill. The names of the operations, the links to the general skill and the calls of its scripts
are checked against that skill, at the root of this repository."""
import pathlib, re, unittest
from made import ROOT, SKILL

TEXTS = [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))]
WEB, GENERAL = "https://github.com/semnil/daw-cover-workflow/blob/main/", ROOT.parents[1]; THERE = GENERAL / "skills" / "daw-cover-workflow"


def anchors(path): return {re.sub(r"[^\w\- ]", "", line.lstrip("#").strip().lower()).replace(" ", "-") for line in path.read_text().splitlines() if re.match(r"#+ ", line)}
def links(path): return re.findall(r"\]\(([^)]+)\)", path.read_text())
def blocks(path): return re.findall(r"```(?:bash|text)\n(.*?)```", path.read_text(), re.S)
def calls(path): return [(line.strip(), *call) for block in blocks(path) for line in block.splitlines() for call in re.findall(r"python3 (\S+?)(\w+\.py)\"? (.*)", line)]
def options(words): return re.findall(r"(?<!\S)--[a-z][a-z0-9-]*", words)


class Texts(unittest.TestCase):
    def test_shared_exports_and_cleanup(self):
        ops = (SKILL / "references/operations.md").read_text()
        for term in ("shared origin", "pickup", "missing stems", "one presentation save", "same full MIDI export"):
            self.assertIn(term, ops)
        self.assertNotIn("cut its start at the playhead", ops)
        tidy = ops.split("## Tidy the project", 1)[1].split("\n## ", 1)[0]
        self.assertLess(tidy.index("verify the copy"), tidy.index("step 3"))
        self.assertIn("only the affected", tidy)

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

    def test_no_command_of_its_own(self):
        """This part has no script: a command without the folder of the general skill would lead nowhere"""
        self.assertFalse((SKILL / "scripts").exists()); self.assertEqual([call[0] for path in TEXTS for call in calls(path) if "$general" not in call[1]], [])

    def test_every_command_of_the_general_skill_in_an_example_exists(self):
        others = [call for path in TEXTS for call in calls(path) if "$general" in call[1]]; self.assertTrue(others)
        for line, folder, name, words in others:
            with self.subTest(line=line):
                self.assertEqual(folder, '"$general/scripts/'); script = THERE / "scripts" / name; self.assertTrue(script.exists())
                for option in options(words): self.assertIn(f'"{option}"', script.read_text())

    def test_every_script_that_is_named_exists(self):
        """in the general skill, with the options that stand beside its name"""
        for path in TEXTS:
            for name, words in set(re.findall(r"\b(\w+\.py)\b([^`\n]*)", path.read_text())):
                if name == "NAME.py": continue
                with self.subTest(text=path.name, script=name):
                    script = THERE / "scripts" / name; self.assertTrue(script.exists())
                    for option in options(words): self.assertIn(f'"{option}"', script.read_text())

    def test_each_block_of_commands_stands_alone(self):
        """A shell forgets a variable from one call to the next, and .. of an installed skill can lead elsewhere"""
        for path in TEXTS:
            self.assertNotIn("../daw-cover-workflow", path.read_text())
            for block in blocks(path):
                for name in set(re.findall(r"\$\{?(\w+)", block)):
                    with self.subTest(text=path.name, variable=name): self.assertRegex(block.partition("$" + name)[0], rf"(?m)(?:^|[ ;]){name}=\S")

    def test_english_only(self):
        for path in [*TEXTS, *pathlib.Path(__file__).parent.glob("*.py")]:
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
        midi = text.split("**As a new session:**", 1)[1].split("\n", 1)[0]
        self.assertIn(decision, midi.split("open the MIDI file", 1)[0])

        setup = text.split("## Set up a project", 1)[1].split("\n## ", 1)[0]
        self.assertIn(WEB + "skills/daw-cover-workflow/references/start.md#use-the-daw-for-conversion", setup)
        self.assertIn("`Convert Files`", setup)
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
        for rule in ("event mute", "Shift+M", "Main Out", "Dim Solo", "parent", "guide", "full mix alone"):
            with self.subTest(rule=rule):
                self.assertIn(rule, draft)
        self.assertLess(draft.index("track mute"), draft.index("event mute"))
        self.assertIn("track mute returns", draft.split("full mix alone", 1)[1])

    def test_measure_the_draft_at_playback_level_and_restore_the_switch(self):
        text = (SKILL / "references" / "operations.md").read_text()
        draft = text.split("## Switch between rows\n", 1)[1].split("**For later comparisons:**", 1)[0]
        self.assertIn(WEB + "skills/daw-cover-workflow/references/mix.md#match-playback-loudness", draft)
        for step in ("restore the output fader", "integrated LUFS", "true peak", "`Between Loop`",
                     "`Adjust Loudness` off", "original track fader", "residual", "all `S` buttons are off"):
            self.assertIn(step, draft)
            draft = draft.split(step, 1)[1]

    def test_pan_trials_distinguish_instrument_depth_from_channel_width(self):
        text = (SKILL / "references" / "operations.md").read_text()
        check = text.partition("### Trace left-right movement\n")[2].split("\n## ", 1)[0]
        for item in ("`Presence`", "`FX B`", "`Pan`", "`Sync`", "`Speed`", "`Depth`",
                     "Chorus Lfo Width", "instance", "depth alone", "export",
                     "only if", "affected stereo channel", "`Binaural`", "new channels",
                     "center", "export", "retune", "after saving", "`Channels`", "`Main Out`",
                     "same windows", "restore"):
            self.assertIn(item, check)
            check = check.split(item, 1)[1]

    def test_stereo_movement_requires_a_controlled_render(self):
        text = (SKILL / "references" / "operations.md").read_text()
        check = text.partition("## Set fader and pan\n")[2].split("\n## ", 1)[0]
        self.assertIn(WEB + "skills/daw-cover-workflow/references/mix.md#check-left-right-movement", check)
        for item in ("`Channels`", "`Main Out`", "automation", "MIDI pan", "instrument modulation",
                     "`Inserts`", "one control", "restore", "render again"):
            with self.subTest(item=item):
                self.assertIn(item, check)

    def test_guide_edit_verifies_untouched_midi_and_every_rendered_note(self):
        text = (SKILL / "references" / "operations.md").read_text()
        draft = text.split("## Turn sound into notes\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn(WEB + "skills/daw-cover-workflow/references/melody.md#check-the-guide-across-the-whole-song", draft)
        for step in ("#save-and-go-back", "cursor", "event origin", "record enable", "monitoring",
                     "`Convert To`", "untouched tracks", "`Channels`", "every guide note",
                     "`Main Out`", "restore the cursor"):
            self.assertIn(step, draft)
            draft = draft.split(step, 1)[1]

    def test_guide_repeats_use_the_session_timeline_and_actual_output(self):
        text = (SKILL / "references" / "operations.md").read_text()
        draft = text.split("## Turn sound into notes\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn(WEB + "skills/daw-cover-workflow/references/melody.md#compare-repeated-sections-of-the-guide", draft)
        for item in ("#export-the-notes", "#export-the-parts", "#transpose-the-notes", "pickup",
                     "transport time", "guide channel", "vocal attack", "unchanged"):
            with self.subTest(item=item):
                self.assertIn(item, draft)

    def test_chord_rewrite_checks_the_render_and_the_import(self):
        text = (SKILL / "references" / "operations.md").read_text()
        draft = text.partition("## Turn sound into notes\n")[2].split("\n## ", 1)[0]
        self.assertLess(draft.index("#verify-a-chord-rewrite"), draft.index("#split-a-mixed-part"))
        check = text.partition("### Verify a chord rewrite\n")[2].split("\n### ", 1)[0]
        self.assertIn(WEB + "skills/daw-cover-workflow/references/chords.md#test-a-rewrite-before-extending-it", check)
        for step in ("backup", "#export-the-notes", "instrument instance", "program", "release",
                     "reverb", "Channels", "Main Out", "song origin", "tails", "silence",
                     "both passages", "once", "#export-the-notes", "opening", "unchanged",
                     "#switch-between-rows", "monitor"):
            self.assertIn(step, check)
            check = check.split(step, 1)[1]

    def test_chord_sources_are_traced_before_duplicate(self):
        text = (SKILL / "references" / "operations.md").read_text()
        link = WEB + "skills/daw-cover-workflow/references/chords.md#trace-a-chord-across-stems"
        draft = text.partition("## Turn sound into notes\n")[2].split("\n## ", 1)[0]
        self.assertLess(draft.index(link), draft.index("#split-a-mixed-part"))
        check = text.partition("### Split a mixed part\n")[2].split("`Duplicate (Complete)`", 1)[0]
        for item in ("#export-the-notes", "related tracks", "instrument", "patch", "`Channels`",
                     "`Main Out`", "their sum", "decay", "next attack", "same patch", "delay"):
            with self.subTest(item=item):
                self.assertIn(item, check)

    def test_split_mixed_part_is_checked_in_midi_channels_and_main_output(self):
        text = (SKILL / "references" / "operations.md").read_text()
        draft = text.split("## Turn sound into notes\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("#split-a-mixed-part", draft)
        split = text.partition("### Split a mixed part\n")[2].split("\n## ", 1)[0]
        for item in ("`Duplicate (Complete)`", "independent instrument", "copied events",
                     "previous event", "record enable", "monitoring", "#export-the-notes",
                     "same_midi.py", "count", "pitch", "start", "end", "velocity",
                     "fresh prefix", "`Channels`", "#export-the-whole-song", "`Main Out`",
                     "`Adjust Loudness` off", "#switch-between-rows",
                     WEB + "skills/daw-cover-workflow/references/chords.md#compare-revisions-at-the-same-positions"):
            with self.subTest(item=item):
                self.assertIn(item, split)

    def test_listening_markers_use_a_separate_track_and_check_jumps(self):
        text = (SKILL / "references" / "operations.md").read_text()
        section = text.split("## Mark passages for listening\n", 1)[1].split("\n## ", 1)[0]
        draft = text.split("## Turn sound into notes\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("](#mark-passages-for-listening)", draft.split("](#save-and-go-back)", 1)[0])
        self.assertIn("references/operations.md#mark-passages-for-listening", links(SKILL / "SKILL.md"))
        self.assertIn(WEB + "skills/daw-cover-workflow/SKILL.md#identify-passages-to-revisit", section)
        for item in ("Add Marker Track", "Inspector", "Start", "End", "left of the name", "After saving", "not verified"):
            with self.subTest(item=item):
                self.assertIn(item, section)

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


class Names(unittest.TestCase):
    """The tables that lead from the names of the skill to those on the Japanese screen"""
    def rows(self, language): return re.findall(r"(?m)^\| (`.+?) \| (`.+?) \|$", (ROOT / "docs" / language / "names-and-limits.md").read_text())

    def test_the_same_table_in_both_languages(self): self.assertGreater(len(self.rows("en")), 20); self.assertEqual(self.rows("en"), self.rows("ja"))

    def test_every_name_of_the_table_is_used_in_the_skill(self):
        """and has as many names beside it. A name that the skill gave up would stay in the table without a use"""
        text = "".join(path.read_text() for path in TEXTS)
        for left, right in self.rows("en"):
            with self.subTest(row=left):
                self.assertEqual(left.count("` / `"), right.count("` / `"))
                for name in re.findall(r"`([^`]+)`", left): self.assertIn(f"`{name}`", text)
