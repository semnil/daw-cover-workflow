"""The text of the skill, what holds for every script, and that no text is made for one DAW"""
import ast, concurrent.futures, pathlib, re, shlex, subprocess, sys, tempfile, unittest
from made import ROOT, SCRIPTS, SKILL, noise, write

SHARED = "midi_notes.py", "sound.py", "equal_loud.py"         # used by the others, no commands of their own
TEXTS, ALL = [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))], sorted(SCRIPTS.glob("*.py")); COMMANDS = [path for path in ALL if path.name not in SHARED]
# the common documents, without the lists of sources: the title of a source can hold the name of a DAW
DOCUMENTS = [*sorted(ROOT.glob("README*.md")), ROOT / "AGENTS.md", *(path for path in sorted((ROOT / "docs").rglob("*.md")) if path.name != "sources.md")]
PRODUCTS = r"\bLogic\b|\.logicx|GarageBand|Pro Tools|Cubase|Nuendo|Ableton|(?i:\breaper\b)|Studio (?:One|Pro)\b|FL Studio|Bitwig|Cakewalk|Digital Performer|Performer Lite"
# what one of them calls its functions, files and instruments, and the shape of a menu path
NAMES = r"ProjectData|_bip|Stereo Out\b|Flex Pitch|Smart Tempo|Track Stack|Summing Stack|Stem Splitter|Smart Control|Channel EQ|Stereo Delay|\bES2\b|Alchemy|Retro Synth|Kontakt"
ON_SCREEN = r"\bSampler\b|` → `|`[MS]`"


def anchors(path): return {re.sub(r"[^\w\- ]", "", line.lstrip("#").strip().lower()).replace(" ", "-") for line in path.read_text().splitlines() if re.match(r"#+ ", line)}
def found(words, path): return [part[0] for part in re.finditer(rf".{{0,40}}(?:{words}).{{0,40}}", common(path), re.ASCII)]
def common(path): return re.sub(r"(?ms)^- \*\*[^*\n]+:\*\* \[`daws/.*?^  ```bash\n.*?^  ```\n", "", path.read_text()) if path.parent == ROOT else path.read_text()      # without the list of parts in the README


class Texts(unittest.TestCase):
    def test_preserve_pickups_and_identity_before_the_first_export(self):
        start = (SKILL / "references/start.md").read_text()
        for term in ("earliest intended sound", "downbeat", "shared origin", "verified silence"):
            self.assertIn(term, start)
        draft = (SKILL / "SKILL.md").read_text().split("## From stems to a playable draft", 1)[1]
        self.assertLess(draft.index("track and channel names"), draft.index("#check-every-midi-note-against-audio"))
        self.assertIn("one presentation save", draft)
        self.assertNotRegex(draft.lower(), r"with (the )?output muted")

    def test_no_unconditional_repairs_or_unmeasured_rankings(self):
        refs = SKILL / "references"
        tone = (refs / "tone.md").read_text()
        mix = (refs / "mix.md").read_text()
        self.assertNotRegex(tone, "controller 7 with 127|Correct only values|again at 1 after each|about ten versions")
        self.assertNotRegex(mix, "Ignore the exit code|5 cents down|measure whenever a part")
        self.assertIn("exit 2", mix)
        self.assertIn("do not rank", mix)
        chords = (refs / "chords.md").read_text()
        self.assertIn("only where the error exists", chords)
        self.assertIn("already correct", chords)
        self.assertIn("Without an independent check", chords)

    def test_delivery_keeps_the_reviewed_render_and_uses_a_track_inventory(self):
        finish = (SKILL / "references/finish.md").read_text()
        self.assertLess(finish.index("precision"), finish.index("python3 scripts/join_parts.py"))
        for term in ("--together", "only missing guides", "same_midi.py", "shared origin"):
            self.assertIn(term, finish)
        self.assertNotIn("add the guides afterwards when they were muted", finish)
        self.assertIn("--accept NAME --review ID", (SKILL / "references/export.md").read_text())

    def test_the_head_of_the_skill(self):
        head = (SKILL / "SKILL.md").read_text().split("---")[1]; name = re.search(r"(?m)^name: *(.+)$", head)[1]; description = " ".join(head.partition("description: >-")[2].split())
        self.assertEqual(name, SKILL.name); self.assertGreater(len(description), 200); self.assertLessEqual(len(description), 1024)

    def test_project_folder_precedes_work(self):
        stages = (SKILL / "SKILL.md").read_text().split("## Stages of a song", 1)[1].split("| 1 |", 1)[0]
        self.assertIn("references/start.md#choose-the-project-folder", stages)
        self.assertIn("check_project_folder.py", stages)
        folder = (SKILL / "references" / "start.md").read_text().split("## Choose the project folder", 1)[1].split("\n## ", 1)[0]
        calls = [line for line in folder.splitlines() if "python3 scripts/check_project_folder.py" in line]
        self.assertEqual(["--actual" in line for line in calls], [False, True])

    def test_project_rate_before_analysis_and_separation(self):
        steps = (SKILL / "SKILL.md").read_text().split("## Stages of a song", 1)[1]
        self.assertIn("references/start.md#choose-the-project-sample-rate", steps.split("| 2 |", 1)[0])
        start = (SKILL / "references" / "start.md").read_text()
        for heading in ("Set up", "Split a song"):
            section = start.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0]
            self.assertIn("#choose-the-project-sample-rate", section)
        rate = start.split("## Choose the project sample rate", 1)[1].split("\n## ", 1)[0]
        self.assertIn("48 kHz", rate)
        self.assertIn("ffprobe", rate)
        self.assertLess(rate.index("### Use the DAW for conversion"), rate.index("### Verify the working file"))
        self.assertIn("ffprobe", rate.split("### Verify the working file", 1)[1])

    def test_rate_in_all_delivery_examples(self):
        finish = (SKILL / "references" / "finish.md").read_text()
        examples = re.findall(r"python3 scripts/(?:join_parts|finish_exports)\.py .*", finish)
        self.assertTrue(examples)
        for command in examples:
            with self.subTest(command=command):
                self.assertIn("--rate", command)

    def test_choose_the_production_daw_between_analysis_and_the_guide(self):
        steps = (SKILL / "SKILL.md").read_text()
        stages = re.findall(r"^\| (\d+[a-z]?) \| (.*?) \|", steps, re.M)
        start = next(i for i, (number, _) in enumerate(stages) if number == "2")
        self.assertEqual([number for number, _ in stages[start:start + 3]], ["2", "2a", "3"])
        self.assertIn("references/start.md#choose-the-production-daw", stages[start + 1][1])
        for path in ROOT.glob("README*.md"):
            chart = path.read_text().split("```mermaid", 1)[1].split("```", 1)[0]
            with self.subTest(readme=path.name):
                self.assertRegex(chart, r'\["2\.[^"]+"\] --> \w+\["2a\.[^"]+"\] --> \w+\["3\.')

    def test_stem_draft_connects_production_and_separation_to_saved_work(self):
        skill = (SKILL / "SKILL.md").read_text()
        start = (SKILL / "references" / "start.md").read_text()
        anchor = "#from-stems-to-a-playable-draft"
        for heading in ("Choose the production DAW", "Split a song"):
            section = start.split("## " + heading + "\n", 1)[1].split("\n## ", 1)[0]
            with self.subTest(entry=heading):
                self.assertIn("../SKILL.md" + anchor, section)
        stages = skill.split("## Stages of a song", 1)[1].split("\n## ", 1)[0]
        self.assertIn(anchor, stages)
        operations = (SKILL / "references" / "daw.md").read_text()
        conversion = operations.split("### Turn sound into notes\n", 1)[1].split("\n### ", 1)[0]
        self.assertIn("../SKILL.md" + anchor, conversion)
        draft = skill.split("## From stems to a playable draft\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("without asking to proceed between steps or stems", draft)
        self.assertIn("explicit stop", draft)
        self.assertIn("Only the user can accept", draft)
        for link in ("#choose-the-production-daw", "screen.md#take-over-the-screen", "#avoid-repeating-work",
                     "#start-with-the-converter-of-the-daw", "daw.md#change-an-instrument", "daw.md#save-and-go-back",
                     "#prepare-a-listening-comparison"):
            self.assertIn(link, draft)
            draft = draft.split(link, 1)[1]
        for path in ROOT.glob("README*.md"):
            self.assertIn("skills/daw-cover-workflow/SKILL.md" + anchor, path.read_text())

    def test_draft_requires_corrections_and_a_separate_listening_decision(self):
        text = (SKILL / "SKILL.md").read_text()
        draft = text.split("## From stems to a playable draft\n", 1)[1].split("\n## ", 1)[0]
        steps = draft.split("\n### ", 1)[0]
        for step in ("#change-an-instrument", "#check-note-timing-and-overlaps", "#set-up-the-draft-for-listening",
                     "#save-and-go-back", "Stop before listening"):
            self.assertIn(step, steps)
            steps = steps.split(step, 1)[1]
        timing = draft.split("### Check note timing and overlaps\n", 1)[1].split("\n### ", 1)[0]
        self.assertIn("note_times.py", timing)
        self.assertIn("#look-for-clashes-before-anybody-listens", timing)
        self.assertIn("#scope-of-a-check-run", timing)
        setup = draft.split("### Set up the draft for listening\n", 1)[1]
        for required in ("Guide Melody", "#group-tracks", "#hide-rows", "#switch-between-rows",
                         "Clear all solos", "backing and guide together", "Mute the original and all stems"):
            with self.subTest(required=required):
                self.assertIn(required, setup)
        for path in ROOT.glob("README*.md"):
            self.assertIn("skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening", path.read_text())

    def test_full_mix_switch_preserves_the_draft_and_isolates_stems(self):
        text = (SKILL / "SKILL.md").read_text()
        draft = text.split("### Set up the draft for listening\n", 1)[1].split("\n## ", 1)[0]
        self.assertNotIn("original and all separated audio together", draft)
        for rule in ("one visible track", "full mix", "stem group", "track mute", "region mute",
                     "same position", "Mute only the guide", "restore the guide", "after saving"):
            with self.subTest(rule=rule):
                self.assertIn(rule, draft)
        operations = (SKILL / "references" / "daw.md").read_text()
        switch = operations.split("### Switch between rows\n", 1)[1].split("\n### ", 1)[0]
        for state in ("backing and guide", "full mix alone", "backing and guide again"):
            self.assertIn(state, switch)
            switch = switch.split(state, 1)[1]
        self.assertIn("incomplete", switch)

    def test_match_playback_loudness_before_listening(self):
        skill = (SKILL / "SKILL.md").read_text()
        draft = skill.split("### Set up the draft for listening\n", 1)[1].split("\n## ", 1)[0]
        link = "references/mix.md#match-playback-loudness"
        self.assertLess(draft.index(link), draft.index("after saving"))
        self.assertIn(link, skill.split("## Prepare a listening comparison\n", 1)[1].split("\n### ", 1)[0])
        mix = (SKILL / "references" / "mix.md").read_text()
        match = mix.split("## Match playback loudness\n", 1)[1].split("\n## ", 1)[0]
        for rule in ("same start and end", "Reset", "integrated loudness", "true peak",
                     "performance LUFS − original LUFS", "source file", "balance", "headroom",
                     "after switching", "residual", "guide muted", "incomplete"):
            with self.subTest(rule=rule):
                self.assertIn(rule, match)

    def test_loudness_example_detects_an_output_gain_error_and_silence(self):
        example = "ffmpeg -hide_banner -nostats -i comparison.wav -af ebur128=peak=true:framelog=verbose -f null -"
        self.assertIn(example, (SKILL / "references" / "mix.md").read_text())
        with tempfile.TemporaryDirectory() as directory:
            signal = noise(2, 0, rate=48000)

            def measure(level):
                write(pathlib.Path(directory) / "comparison.wav", [(0, signal, level, level)], seconds=2, rate=48000)
                result = subprocess.run(example.split(), cwd=directory, capture_output=True, text=True, check=True)
                summary = result.stderr.split("Summary:")[-1]
                self.assertIn("True peak:", summary)
                return tuple(float(re.search(label + r":\s*(\S+)", summary)[1]) for label in ("I", "Peak"))

            original = measure(.5)
            performance = measure(.25)
            for before, after in zip(original, performance):
                self.assertAlmostEqual(before - after, 6.02, delta=.15)
            adjusted = measure(.5 * 10 ** ((performance[0] - original[0]) / 20))
            for actual, expected in zip(adjusted, performance):
                self.assertAlmostEqual(actual, expected, delta=.15)
            self.assertEqual(measure(0)[1], float("-inf"))

    def test_check_each_midi_event_before_balancing_the_draft(self):
        skill = (SKILL / "SKILL.md").read_text()
        draft = skill.split("## From stems to a playable draft\n", 1)[1].split("\n## ", 1)[0]
        link = "export.md#check-every-midi-note-against-audio"
        self.assertLess(draft.index("#change-an-instrument"), draft.index(link))
        self.assertLess(draft.index(link), draft.index("#identify-passages-to-revisit"))
        checks = draft.split("### Identify passages to revisit\n", 1)[1].split("\n### ", 1)[0]
        self.assertLess(checks.index("neighbouring notes"), checks.index("timbre"))
        for page in ("daw", "mix", "tone", "key"):
            with self.subTest(page=page):
                self.assertIn(link, (SKILL / "references" / (page + ".md")).read_text())
        export = (SKILL / "references" / "export.md").read_text()
        notes = export.split("## Check every MIDI note against audio\n", 1)[1].split("\n## ", 1)[0]
        for item in ("whole song", "every instrument", "key map", "playable range", "transposition",
                     "routing", "each chord", "check_export.py", "check_notes.py", "check_hits.py",
                     "unverified", "re-export", "incomplete"):
            with self.subTest(item=item):
                self.assertIn(item, notes)

    def test_pan_trials_keep_the_same_windows_and_check_the_saved_render(self):
        text = (SKILL / "references" / "mix.md").read_text()
        check = text.partition("## Check left-right movement\n")[2].split("\n## ", 1)[0]
        for item in ("first isolated render", "final tail", "same windows", "dropouts",
                     "beat positions", "sine and cosine", "offset", "median absolute error",
                     "early and late", "depth alone", "width only", "center fixed", "retune",
                     "after saving", "isolated instrument and main output", "mono level",
                     "every note", "loudness", "true peak"):
            self.assertIn(item, check)
            check = check.split(item, 1)[1]

    def test_stereo_movement_is_measured_separately_from_width(self):
        self.assertIn("mix.md#check-left-right-movement", (SKILL / "SKILL.md").read_text())
        text = (SKILL / "references" / "mix.md").read_text()
        check = text.partition("## Check left-right movement\n")[2].split("\n## ", 1)[0]
        for item in ("full original", "separated stem", "isolated instrument", "main output",
                     "same positions", "right minus left", "absolute", "direction", "full cycle",
                     "second window length", "difference and sum", "one control at a time",
                     "restore", "mono"):
            with self.subTest(item=item):
                self.assertIn(item, check)

    def test_guide_review_covers_boundaries_and_preserves_the_comparison_set(self):
        skill = (SKILL / "SKILL.md").read_text()
        draft = skill.split("### Check note timing and overlaps\n", 1)[1].split("\n### ", 1)[0]
        self.assertIn("melody.md#check-the-guide-across-the-whole-song", draft)
        page = (SKILL / "references" / "melody.md").read_text()
        check = page.partition("## Check the guide across the whole song\n")[2].split("\n## ", 1)[0]
        for rule in ("instrumental breaks", "vocal tail", "pickup", "count each start once",
                     "unequal lengths", "unmatched remainder", "heard only once",
                     "#compare-repeated-sections-of-the-guide", "waveform", "delay", "level",
                     "same vocal intervals", "silence", "pitch errors", "coverage",
                     "export.md#check-every-midi-note-against-audio", "untouched tracks"):
            with self.subTest(rule=rule):
                self.assertIn(rule, check)
        self.assertLess(check.index("including echoes"), check.index("excluding echoes"))

    def test_guide_is_checked_against_the_original_voice(self):
        skill = (SKILL / "SKILL.md").read_text()
        guides = skill.split("### Guides\n", 1)[1].split("\n### ", 1)[0]
        notes, backing = guides.split("**To judge the sound or the level of the guide**", 1)
        for rule in ("switch between the original voice and the guide", "next to the guide",
                     "fader of the voice only", "voice alone, guide alone and both", "the voice is muted"):
            with self.subTest(rule=rule):
                self.assertIn(rule, notes)
        self.assertIn("Do not make song and guide equally loud", backing)
        setup = skill.split("### Set up the draft for listening\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("[next to the guide](#guides) stays muted", setup)

    def test_repeated_guide_sections_use_audio_before_accepting_differences(self):
        skill = (SKILL / "SKILL.md").read_text()
        draft = skill.split("### Check note timing and overlaps\n", 1)[1].split("\n### ", 1)[0]
        self.assertIn("melody.md#compare-repeated-sections-of-the-guide", draft)
        page = (SKILL / "references" / "melody.md").read_text()
        check = page.partition("## Compare repeated sections of the guide\n")[2].split("\n## ", 1)[0]
        for rule in ("pickup", "one to one", "without using pitch", "narrower", "guide_repeats.py",
                     "full original", "separated voice", "rendered guide", "third repeat",
                     "overlapping voices", "Never copy", "extra attacks", "guide gaps",
                     "#identify-passages-to-revisit"):
            with self.subTest(rule=rule):
                self.assertIn(rule, check)

    def test_echo_corrections_keep_the_original_attack(self):
        page = (SKILL / "references" / "tone.md").read_text()
        row = next(line for line in page.splitlines() if line.startswith("| Echo |"))
        self.assertIn("delayed copy", row)
        self.assertIn("fresh attack", row)
        self.assertNotIn("notes of the echo", row)
        effects = (SKILL / "references" / "effects.md").read_text()
        self.assertIn("Avoid doubling a shared delay", effects)

    def test_chord_rewrite_requires_a_separate_passage_before_expansion(self):
        chords = (SKILL / "references" / "chords.md").read_text()
        anchor = "#test-a-rewrite-before-extending-it"
        draft = (SKILL / "SKILL.md").read_text().partition("## From stems to a playable draft\n")[2]
        self.assertIn("chords.md" + anchor, draft.split("\n## ", 1)[0])
        self.assertIn(anchor, chords.split("only_one_sounds.py", 1)[0])
        check = chords.partition("## Test a rewrite before extending it\n")[2].split("\n## ", 1)[0]
        for step in ("original", "related stems", "criteria", "Reserve", "without tuning",
                     "simple delay", "same sound", "independent lengths", "attack levels",
                     "own attack", "fixed reference gain", "full mix", "both passages",
                     "Do not extend", "Preserve the checked opening", "each section",
                     "whole song", "quiet", "tails", "regressions"):
            self.assertIn(step, check)
            check = check.split(step, 1)[1]

    def test_chord_sources_are_checked_before_tracks_are_split(self):
        link = "chords.md#trace-a-chord-across-stems"
        main = (SKILL / "SKILL.md").read_text().split("## From stems to a playable draft\n")[1]
        self.assertIn(link, main.split("[Assign an instrument]", 1)[0])
        for page in ("effects", "start", "daw"):
            self.assertIn(link, (SKILL / "references" / (page + ".md")).read_text())
        chords = (SKILL / "references" / "chords.md").read_text()
        self.assertNotIn("give it a track or an effect of its own", chords)
        check = chords.partition("## Trace a chord across stems\n")[2].split("\n## ", 1)[0]
        for item in ("each related stem", "their sum", "original", "assigned instruments",
                     "same pitch", "simultaneous", "decay of the whole chord", "Duration alone",
                     "`only in`", "`echo`", "candidates", "waveform", "delay", "level",
                     "left and right", "window lengths", "next attack", "same sound", "delay effect",
                     "transcription and routing", "same passage", "candidate count"):
            with self.subTest(item=item):
                self.assertIn(item, check)

    def test_measurement_help_does_not_assign_instruments_or_choose_a_separation(self):
        for script, phrase in (("pitch_table", "track of their own"), ("step_levels", "is an echo"),
                               ("echo_sides", "counts as an echo"), ("compare_stems", "use that separation")):
            with self.subTest(script=script):
                result = subprocess.run([sys.executable, "-B", SCRIPTS / (script + ".py"), "--help"],
                                        capture_output=True, text=True, check=True)
                self.assertNotIn(phrase, result.stdout)
                self.assertIn("candidate", result.stdout)

    def test_mixed_stem_checks_go_beyond_whether_the_midi_plays(self):
        skill = (SKILL / "SKILL.md").read_text()
        draft = skill.split("### Check note timing and overlaps\n", 1)[1].split("\n### ", 1)[0]
        link = "chords.md#check-extra-notes-in-a-mixed-stem"
        self.assertIn("references/" + link, draft)
        for page in ("export", "tone"):
            with self.subTest(page=page):
                self.assertIn(link, (SKILL / "references" / (page + ".md")).read_text())
        chords = (SKILL / "references" / "chords.md").read_text()
        check = chords.split("## Check extra notes in a mixed stem\n", 1)[1].split("\n## ", 1)[0]
        for item in ("one sustained sound", "mix.md#match-playback-loudness", "full original",
                     "separated stem", "instrument alone", "whole performance", "independent attack",
                     "Overtone", "another part", "release", "gap", "project time", "action",
                     "A large difference alone never justifies deleting a note", "back to the original"):
            with self.subTest(item=item):
                self.assertIn(item, check)

    def test_mixed_stem_trials_protect_notes_independently_of_the_edited_midi(self):
        chords = (SKILL / "references" / "chords.md").read_text()
        check = chords.split("## Check extra notes in a mixed stem\n", 1)[1].split("\n## ", 1)[0]
        for step in ("required notes", "same unchanged version", "Thinning", "mute",
                     "Separate tracks", "short and sustained", "keep every note",
                     "Recheck", "required notes", "export.md#check-every-midi-note-against-audio",
                     "restore", "#identify-passages-to-revisit"):
            self.assertIn(step, check)
            check = check.split(step, 1)[1]

    def test_compare_mixed_stem_revisions_on_fixed_evidence(self):
        chords = (SKILL / "references" / "chords.md").read_text()
        anchor = "#compare-revisions-at-the-same-positions"
        self.assertIn(anchor, chords.split("### Compare revisions", 1)[0])
        self.assertIn("chords.md" + anchor, (SKILL / "references" / "mix.md").read_text())
        check = chords.partition("### Compare revisions at the same positions\n")[2]
        for rule in ("destination or omission", "omitted positions", "unchanged passages",
                     "reference gain", "pitch bands", "time windows", "decision rules",
                     "attack", "held level", "decay", "absolute errors", "medians",
                     "regressions", "both channels", "cancellation", "fresh mix",
                     "both versions", "saved listening level", "borderline"):
            with self.subTest(rule=rule):
                self.assertIn(rule, check)

    def test_listening_markers_follow_corrections_and_survive_the_save(self):
        text = (SKILL / "SKILL.md").read_text()
        draft = text.split("## From stems to a playable draft\n", 1)[1].split("\n## ", 1)[0]
        steps, details = draft.split("\n### ", 1)
        for action in ("#check-note-timing-and-overlaps", "#identify-passages-to-revisit",
                       "daw.md#mark-passages-for-listening", "#save-and-go-back", "verify each jump", "Stop before listening"):
            self.assertIn(action, steps)
            steps = steps.split(action, 1)[1]
        checks = details.split("### Identify passages to revisit\n", 1)[1].split("\n### ", 1)[0]
        for item in ("references/drums.md", "missing or extra hits", "clashes", "assigned instrument",
                     "original", "stem", "attack", "level", "suspected", "confirmed", "same position",
                     "mix.md#strength-of-one-drum-hit", "skip marker creation"):
            with self.subTest(item=item):
                self.assertIn(item, checks)
        mix = (SKILL / "references" / "mix.md").read_text()
        hits = mix.split("## Strength of one drum hit\n", 1)[1].split("\n## ", 1)[0]
        for item in ("hit_balance.py", "median across hits", "note_levels.py", "#identify-passages-to-revisit"):
            self.assertIn(item, hits)
        operation = (SKILL / "references" / "daw.md").read_text().split("### Mark passages for listening\n", 1)[1].split("\n### ", 1)[0]
        for item in ("existing markers", "ranges", "After saving", "incomplete"):
            self.assertIn(item, operation)

    def test_before_listening_only_before_and_after_are_told(self):
        skill = (SKILL / "SKILL.md").read_text(); request = skill.split("### The request and the answer\n", 1)[1].split("\n## ", 1)[0]
        before, after = request.split("**Right after the answer", 1)
        for item in ("tell only which sound is before", '"the same, or I cannot tell"', "Mark none as your suggestion", "With nothing to compare"): self.assertIn(item, before)
        for item in ("in a table", "differences from the original", "before the next stage begins", "for the user to decide"): self.assertIn(item, after)
        self.assertLess(request.index("**Right after the answer"), request.index("| Brightness |"))
        for path in [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md")), *sorted((ROOT / "daws").glob("*/skills/*/references/*.md"))]:
            with self.subTest(page=path.name): self.assertEqual(re.findall(r"`sound now`|`new sound`|[Ss]ay beforehand that", re.sub("Do not say beforehand that", "", path.read_text())), [])

    def test_the_tempo_is_measured_twice_and_the_drums_are_split_once(self):
        start = (SKILL / "references" / "start.md").read_text()
        tempo = start.split("### Measure the tempo in two ways\n", 1)[1].split("\n### ", 1)[0]
        for item in ("(daw.md#set-up-a-project)", "without looking at that result", "every beat", "Do not trust the average"): self.assertIn(item, tempo)
        beat = start.split("### When a beat stays undecided\n", 1)[1].split("\n## ", 1)[0]
        self.assertLess(beat.index("Do not say that beats are undecided"), beat.index("Ask whether to check with another tool"))
        self.assertIn("The sound does not leave this computer", beat)
        self.assertIn("kit pieces in this first pass", start.split("## Split a song\n", 1)[1].split("\n## ", 1)[0])
        for path in sorted((ROOT / "daws").glob("*/skills/*/references/operations.md")):
            with self.subTest(part=path.parts[-5]):
                for anchor in ("#measure-the-tempo-in-two-ways", "#keep-24-bits", "#split-a-song"): self.assertIn("references/start.md" + anchor, path.read_text())

    def test_the_24_bit_copy_holds_the_same_sound(self):
        section = (SKILL / "references" / "start.md").read_text().split("### Keep 24 bits\n", 1)[1].split("\n### ", 1)[0]
        copy, *sums = re.findall(r"^ *(ffmpeg .*)$", section, re.M); self.assertEqual(len(sums), 2)
        measure = re.search(r"^ffprobe .*bits_per_raw_sample.*$", (SKILL / "references" / "start.md").read_text(), re.M)[0].replace("/path/to/file/in/the/project", "working-24bit.wav")
        with tempfile.TemporaryDirectory() as directory:
            def run(line): return subprocess.run(shlex.split(line), cwd=directory, capture_output=True, text=True, check=True).stdout
            write(pathlib.Path(directory) / "source.wav", [(0, noise(1, 30, .5), .5, .5)], seconds=1, rate=48000)
            run("ffmpeg -v error -i source.wav source.flac"); run(copy); first, second = map(run, sums)
            self.assertRegex(first, r"^MD5=[0-9a-f]{32}$"); self.assertEqual(first, second); self.assertIn("bits_per_sample=24", run(measure))
            run("ffmpeg -v error -i source.wav -af volume=-1dB -c:a pcm_s24le other.wav"); self.assertNotEqual(first, run(sums[1].replace("working-24bit.wav", "other.wav")))

    def test_every_link_leads_somewhere(self):
        for path in TEXTS:
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if target.startswith("https://"): continue
                with self.subTest(text=path.name, link=target):
                    name, _, anchor = target.partition("#"); there = (path.parent / name).resolve() if name else path; self.assertTrue(there.is_relative_to(SKILL) and there.exists())
                    if anchor: self.assertIn(anchor, anchors(there))

    def test_every_script_that_is_named_exists(self):
        for path in TEXTS:
            for name in set(re.findall(r"\b\w+\.py\b", path.read_text())):
                with self.subTest(text=path.name, script=name): self.assertTrue((SCRIPTS / name).exists())

    def test_every_command_in_an_example_exists(self):
        """the script at the place that is written, and each of its options"""
        for path in TEXTS:
            for indent, kind, block in re.findall(r"^( *)```(bash|text)\n(.*?)^ *```", path.read_text(), re.M | re.S):
                prefix = r"python3 scripts/" if kind == "bash" else r"(?:(?:known|must|hint)\s+)*[\w.-]+:\s+"
                for line in block.splitlines():
                    if not line.strip(): continue
                    with self.subTest(text=path.name, line=line.strip()):
                        self.assertTrue(line.startswith(indent), "example breaks out of its list item")
                    if not re.search(r"\w+\.py\b", line): continue
                    with self.subTest(text=path.name, command=line.strip()):
                        call = re.fullmatch(prefix + r"(\w+\.py)\b(.*)", line.strip())
                        self.assertIsNotNone(call, "use a direct command in bash or a named check in a list")
                        script = SCRIPTS / call[1]
                        self.assertTrue(script.exists())
                        for option in re.findall(r"(?<!\S)--[a-z][a-z0-9-]*", call[2]): self.assertIn(f'"{option}"', script.read_text())

    def test_words_that_a_shell_would_change_are_quoted(self):
        """a->b would write into a file b, and kick*,hat* fails in zsh when no file has such a name"""
        texts = {path: path.read_text() for path in TEXTS}; texts.update({path: ast.get_docstring(ast.parse(path.read_text())) or "" for path in ALL})
        for path, text in texts.items():
            for word in re.findall(r"(?<!\S)\[?([^\s`]*(?:(?<!\*)\*,\S|\w->\w)[^\s`]*)", text): self.assertIn(word[0], "'\"", f"{path.name}: {word}")

    def test_english_only(self):
        for path in [*TEXTS, *ALL, *pathlib.Path(__file__).parent.glob("*.py")]:
            with self.subTest(text=path.name): self.assertIsNone(re.search(r"[\u3040-\u30ff\u3400-\u9fff\uff00-\uffef]", path.read_text()))


class AnyDaw(unittest.TestCase):
    """What is true of one DAW only stands in a skill of its own"""
    def test_the_skill_names_no_daw(self):
        for path in [*TEXTS, *ALL]:
            with self.subTest(text=path.name): self.assertEqual(found(f"{PRODUCTS}|{NAMES}|{ON_SCREEN}", path), [])

    def test_the_documents_name_no_daw(self):
        for path in DOCUMENTS:
            with self.subTest(text=str(path.relative_to(ROOT))): self.assertEqual(found(f"{PRODUCTS}|{NAMES}", path), [])

    def test_the_readme_lists_every_part(self):
        parts = sorted(path.name for path in (ROOT / "daws").iterdir() if path.is_dir()); self.assertTrue(parts)
        for path in ROOT.glob("README*.md"): self.assertEqual(sorted(re.findall(r"(?m)^- \*\*[^*\n]+:\*\* \[`daws/([\w-]+)/`\]", path.read_text())), parts); self.assertNotIn("](daws/", common(path))

    def test_the_words_are_found(self):
        """also beside letters that are not Latin, and not where they only look alike"""
        for text in ("In Logic Pro", "\u66f2\u306fLogic\u3067", "song.logicx", "REAPER", "Studio One", "Stereo Out", "ES2"): self.assertIsNotNone(re.search(f"{PRODUCTS}|{NAMES}", text, re.ASCII), text)
        for text in ("the logic of it", "daw-cover-workflow-for-logic-pro", "a studio"): self.assertIsNone(re.search(f"{PRODUCTS}|{NAMES}", text, re.ASCII), text)

    def test_the_rule_for_the_skill_of_a_daw(self):
        """SKILL.md sends the reader there before operating a DAW, and names the form of its name"""
        text = (SKILL / "SKILL.md").read_text(); self.assertIn("`daw-cover-workflow-for-`", text); self.assertIn("references/daw.md#skills-for-single-daws", text); self.assertEqual(text.count("tried in one DAW only"), 1)


class Scripts(unittest.TestCase):
    def test_help(self):
        with concurrent.futures.ThreadPoolExecutor(2) as pool: done = list(pool.map(lambda path: subprocess.run([sys.executable, "-B", str(path), "--help"], capture_output=True, text=True), COMMANDS))
        for path, one in zip(COMMANDS, done):
            with self.subTest(script=path.name): self.assertEqual(one.returncode, 0, one.stderr); self.assertIn("usage", one.stdout)

    def test_every_script_is_tested(self):
        tests = "".join(path.read_text() for path in pathlib.Path(__file__).parent.glob("test_*.py") if path.name != pathlib.Path(__file__).name)
        for path in COMMANDS:
            with self.subTest(script=path.name): self.assertTrue(path.name in tests)

    def test_a_script_that_writes_looks_for_an_older_file_first(self):
        for path in ALL:
            text = path.read_text()
            if re.search(r"\.write_bytes\(|, \"wb\"\)|\"-y\"", text): self.assertRegex(text, r"\bunused\(|\bexists\(", path.name)

    @unittest.skipUnless(hasattr(sys, "stdlib_module_names"), "needs Python 3.10")
    def test_only_the_standard_library_is_used(self):
        own = {path.stem for path in ALL}
        for path in ALL:
            for part in ast.walk(ast.parse(path.read_text())):
                names = [one.name for one in part.names] if isinstance(part, ast.Import) else [part.module] if isinstance(part, ast.ImportFrom) else []
                for name in names:
                    with self.subTest(script=path.name, module=name): self.assertIn(name.split(".")[0], {*sys.stdlib_module_names, *own})
