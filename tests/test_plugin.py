"""The files that make this repository a marketplace, the plugins that it lists, and the lines of the README files that install them"""
import json, re, unittest
from made import ROOT, SKILL

COMMON, MARKET = SKILL.name, json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
FOLDERS = {entry["name"]: ROOT / entry["source"] for entry in MARKET["plugins"]}; PLUGINS = {name: json.loads((folder / ".claude-plugin" / "plugin.json").read_text()) for name, folder in FOLDERS.items()}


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

    def test_a_part_brings_the_common_skill_with_it(self):
        for name, plugin in PLUGINS.items(): self.assertEqual(plugin.get("dependencies", []), [] if name == COMMON else [COMMON], name)

    def test_every_commit_is_a_new_version(self):
        for part in *PLUGINS.values(), *MARKET["plugins"]: self.assertNotIn("version", part)

    def test_each_plugin_carries_the_licence(self):
        for name, folder in FOLDERS.items(): self.assertEqual((folder / "LICENSE").read_text(), (ROOT / "LICENSE").read_text()); self.assertEqual(PLUGINS[name]["license"], "MIT")

    def test_the_readme_files_install_them(self):
        def lines(path): return re.findall(r"(?m)^ *(claude plugin .*)$", path.read_text())
        wanted = {name: f"claude plugin install {name} --marketplace semnil/daw-cover-workflow" for name in FOLDERS}
        for readme in "README.md", "README.ja.md":
            self.assertEqual(lines(ROOT / readme), list(wanted.values()))
            for name, folder in FOLDERS.items():
                if name != COMMON: self.assertEqual(lines(folder / readme), [wanted[name]])


if __name__ == "__main__": unittest.main()
