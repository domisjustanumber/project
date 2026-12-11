"""The agents and ADR kit: its decision log, its module template and its tools (skellytracker ADR-P3NK)."""
import importlib.util
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

KIT_ROOT = Path(__file__).resolve().parents[1] / "agents-and-adr-process" / "bootstrap"
MODULE_ROOT = KIT_ROOT.parent / "module"
RESEARCH_ROOT = KIT_ROOT.parent / "research"
# The kit tools import tools/kit_config.py. Each tool gives it its own root, so one copy serves all.
sys.path.insert(0, str(KIT_ROOT / "tools"))


def load(path, name):
    """Import a kit tool from its file, under a name of its own."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def keep_existing(src, dst):
    """Copy like `cp -n`: keep a file that is already there."""
    if not Path(dst).exists():
        shutil.copy2(src, dst)


class KitTests(unittest.TestCase):
    def test_kit_decision_log_passes_the_kit_check(self):
        cdl = load(KIT_ROOT / "tools" / "check_decision_log.py", "kit_check_decision_log")
        self.assertEqual(cdl.check(KIT_ROOT), [])

    def test_the_log_of_the_kit_itself_passes_the_kit_checks(self):
        """agents-and-adr-process/decisions/ holds the decisions of the kit (ADR-KAX0 of that log)."""
        cdl = load(KIT_ROOT / "tools" / "check_decision_log.py", "kit_check_decision_log_own")
        links = load(KIT_ROOT / "tools" / "check_links.py", "kit_check_links_own")
        self.assertEqual(cdl.check(KIT_ROOT.parent), [])
        files = sorted((KIT_ROOT.parent / "decisions").rglob("*.md"))
        self.assertTrue(files)
        self.assertEqual([e for f in files for e in links.check_file(f, KIT_ROOT.parents[1])], [])

    def test_kit_with_two_module_logs_passes_the_kit_checks(self):
        """A repo made from the kit with the filled-in module template in server/, ui/ and research/ passes."""
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree(KIT_ROOT, root, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
            # Guide step 2: research/ takes the research template, then the module template with `cp -n`.
            shutil.copytree(RESEARCH_ROOT, root / "research")
            for module in ("server", "ui", "research"):
                shutil.copytree(MODULE_ROOT, root / module, dirs_exist_ok=True, copy_function=keep_existing)
                # Fill in as guide step 2 says: each `...{{ROOT}}...` code span becomes a link, with {{ROOT}} = ../.
                for md in (root / module).rglob("*.md"):
                    text = re.sub(r"`([^`]*)\{\{ROOT\}\}([^`]*)`", r"[`\1../\2`](\1../\2)", md.read_text(encoding="utf-8"))
                    self.assertNotIn("{{ROOT}}", text)
                    md.write_text(text.replace("{{MODULE}}", module), encoding="utf-8")
            cdl = load(root / "tools" / "check_decision_log.py", "kit_check_decision_log_modules")
            links = load(root / "tools" / "check_links.py", "kit_check_links_modules")
            logs = (cdl.LOG_DIR, Path("server/decisions"), Path("ui/decisions"), Path("research/decisions"))
            with patch.object(cdl, "LOG_DIRS", logs):
                self.assertEqual(cdl.present_logs(root), list(logs))
                self.assertEqual(cdl.check(root), [])
            files = links.markdown_files(root)
            self.assertIn(root / "server" / "decisions" / "README.md", files)
            self.assertEqual([e for f in files for e in links.check_file(f, root)], [])

    def test_kit_tools_have_no_placeholders(self):
        tools = sorted((KIT_ROOT / "tools").rglob("*.py"))
        self.assertTrue(tools)
        for path in tools:
            self.assertNotIn("{{", path.read_text(encoding="utf-8"), path)

    def test_the_kit_version_is_one_semver_version_in_each_file(self):
        """The kit has its own version and kit-v tags (README.md of the kit, "Versions of the kit")."""
        release = load(KIT_ROOT / "tools" / "release.py", "kit_release")
        errors, notes = release.check(KIT_ROOT.parent, "release.toml")
        self.assertEqual(errors, [])
        self.assertTrue(notes[0].startswith("versioning: "), notes)
        self.assertEqual(release.settings(KIT_ROOT.parent, "release.toml")["tag_prefix"], "kit-v")

    def test_the_kit_changelog_uses_the_towncrier_config_of_the_kit_text(self):
        def body(path):
            return path.read_text(encoding="utf-8").split("[tool.towncrier]", 1)[1]

        self.assertEqual(body(KIT_ROOT.parent / "towncrier.toml"), body(KIT_ROOT / "towncrier.toml"))


if __name__ == "__main__":
    unittest.main()
