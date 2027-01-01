"""The files that make this repository a marketplace, the plugins that it lists, and the lines of the README files that install them"""
import json, re, unittest
from made import ROOT, SKILL

COMMON, MARKET = SKILL.name, json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
FOLDERS = {entry["name"]: ROOT / entry["source"] for entry in MARKET["plugins"]}; PLUGINS = {name: json.loads((folder / ".claude-plugin" / "plugin.json").read_text()) for name, folder in FOLDERS.items()}
GROK, CURSOR = json.loads((ROOT / ".grok-plugin" / "marketplace.json").read_text()), json.loads((ROOT / ".cursor-plugin" / "marketplace.json").read_text())
HOSTS = ".claude-plugin", ".grok-plugin", ".cursor-plugin"


class Plugin(unittest.TestCase):
    def test_the_common_skill_and_every_part_are_listed(self):
        self.assertEqual(MARKET["name"], COMMON); self.assertEqual([entry["source"] for entry in MARKET["plugins"]], ["./", *(f"./daws/{path.name}" for path in sorted((ROOT / "daws").iterdir()) if path.is_dir())])

    def test_one_name_and_one_description_everywhere(self):
        for entry in MARKET["plugins"]:
            name, plugin = entry["name"], PLUGINS[entry["name"]]
            with self.subTest(plugin=name):
                self.assertEqual((plugin["name"], plugin["description"]), (name, entry["description"])); self.assertEqual([path.parent.name for path in (FOLDERS[name] / "skills").glob("*/SKILL.md")], [name])
                self.assertTrue(name == COMMON or name == f"{COMMON}-for-{FOLDERS[name].name}"); self.assertEqual(plugin["repository"], "https://github.com/semnil/daw-cover-workflow")
        self.assertEqual(MARKET["description"], PLUGINS[COMMON]["description"])

    def test_a_part_declares_the_common_dependency_for_claude_code(self):
        for name, plugin in PLUGINS.items(): self.assertEqual(plugin.get("dependencies", []), [] if name == COMMON else [COMMON], name)

    def test_one_version_and_only_in_the_plugins(self):
        self.assertRegex(PLUGINS[COMMON]["version"], r"^\d+\.\d+\.\d+$"); self.assertEqual({plugin["version"] for plugin in PLUGINS.values()}, {PLUGINS[COMMON]["version"]})
        for part in MARKET, *MARKET["plugins"]: self.assertNotIn("version", part)

    def test_each_plugin_carries_the_licence(self):
        for name, folder in FOLDERS.items(): self.assertEqual((folder / "LICENSE").read_text(), (ROOT / "LICENSE").read_text()); self.assertEqual(PLUGINS[name]["license"], "MIT")

    def test_grok_and_the_agents_window_list_the_same_plugins(self):
        self.assertEqual(GROK, MARKET); self.assertEqual(CURSOR["name"], MARKET["name"]); self.assertEqual(CURSOR["owner"], MARKET["owner"])
        self.assertEqual(CURSOR["metadata"]["description"], MARKET["description"]); self.assertEqual(CURSOR["plugins"], MARKET["plugins"])
        for part in GROK, *GROK["plugins"], CURSOR, *CURSOR["plugins"]: self.assertNotIn("version", part)
        for name, folder in FOLDERS.items():
            for host in HOSTS:
                with self.subTest(plugin=name, host=host):
                    self.assertEqual(json.loads((folder / host / "plugin.json").read_text()), PLUGINS[name])

    def test_codex_installation_in_both_languages(self):
        register = "codex plugin marketplace add semnil/daw-cover-workflow"
        check = f"codex plugin list --marketplace {MARKET['name']}"
        install = {name: f"codex plugin add {name}@{MARKET['name']}" for name in FOLDERS}
        for name, folder in FOLDERS.items():
            if name == COMMON:
                expected = [register, install[COMMON], check, *(install[part] for part in FOLDERS if part != COMMON)]
            else:
                expected = [register, install[COMMON], install[name], check]
            for readme in "README.md", "README.ja.md":
                with self.subTest(plugin=name, readme=readme):
                    text = (folder / readme).read_text()
                    self.assertEqual(re.findall(r"(?m)^ *(codex plugin .*)$", text), expected)
                    self.assertIn(f"`{name}:{name}`", text)

    def test_grok_installation_in_both_languages(self):
        register = "grok plugin marketplace add semnil/daw-cover-workflow"
        check = "grok plugin list"
        install = {name: f"grok plugin install {name} --trust" for name in FOLDERS}
        for name, folder in FOLDERS.items():
            if name == COMMON:
                expected = [register, install[COMMON], check, *(install[part] for part in FOLDERS if part != COMMON)]
            else:
                expected = [register, install[COMMON], install[name], check]
            for readme in "README.md", "README.ja.md":
                with self.subTest(plugin=name, readme=readme):
                    text = (folder / readme).read_text()
                    self.assertEqual(re.findall(r"(?m)^ *(grok plugin .*)$", text), expected)
                    self.assertIn(f"`/{name}`" if name != COMMON else "`/daw-cover-workflow`", text)

    def test_the_readme_files_install_them(self):
        def lines(path): return re.findall(r"(?m)^ *(claude plugin .*)$", path.read_text())
        wanted = {name: f"claude plugin install {name} --marketplace semnil/daw-cover-workflow" for name in FOLDERS}
        for readme in "README.md", "README.ja.md":
            self.assertEqual(lines(ROOT / readme), list(wanted.values()))
            for name, folder in FOLDERS.items():
                if name != COMMON: self.assertEqual(lines(folder / readme), [wanted[name]])


if __name__ == "__main__": unittest.main()
