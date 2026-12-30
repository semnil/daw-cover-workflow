"""Where the skill is. This part has no script, so nothing is made for its tests."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "daw-cover-workflow-for-studio-pro"
