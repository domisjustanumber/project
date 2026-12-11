"""Working-branch creation checks with mocked Git; never mutate repository state."""
import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import test_workspace as fixtures

module = fixtures.module


class BranchTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.root.joinpath("repos.toml").write_text('''core = "core"
[[repos]]
name = "core"
path = "core"
url = "https://example.com/core"
branch = "development"
[[repos]]
name = "dep"
path = "dep"
source = "dep"
[[repos]]
name = "utility"
path = "utility"
source = "utility"
[[repos]]
name = "docs"
path = "docs"
url = "https://example.com/docs"
branch = "main"
''')
        (self.root / "core").mkdir()
        (self.root / "core" / "pyproject.toml").write_text('''[tool.uv.sources]
dep = {git = "https://example.com/dep", branch = "development"}
utility = {git = "https://example.com/utility"}
''')
        self.workspace = module.Workspace(self.root)
        self.calls = []
        self.dirty = None
        self.existing_refs = {
            ("core", "refs/heads/development"),
            ("core", "refs/heads/main"),
            ("dep", "refs/heads/development"),
            ("utility", "refs/heads/main"),
            ("docs", "refs/heads/main"),
        }
        self.current_branch = {
            "core": "development",
            "dep": "development",
            "utility": "main",
            "docs": "main",
        }
        self.git_patch = patch.object(module, "git", side_effect=self.git)
        self.git_patch.start()
        self.addCleanup(self.git_patch.stop)
        verify = patch.object(self.workspace, "verify")
        verify.start()
        self.addCleanup(verify.stop)

    def git(self, path, *args):
        self.calls.append((path.name, args))
        if args[0] == "rev-parse":
            return str(path / ".git" / args[-1])
        if args[0] == "status":
            return " M user-work" if path.name == self.dirty else ""
        if args[0] == "branch":
            return self.current_branch.get(path.name, "")
        if args[0] == "show-ref":
            if (path.name, args[-1]) not in self.existing_refs:
                raise ValueError("missing ref")
            return "sha"
        return ""

    def run_branch(self, name, repos=(), stack=False, all_repos=False, base=None, dry_run=False):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return self.workspace.branch(name, list(repos), stack=stack, all_repos=all_repos, base=base, dry_run=dry_run)

    def mutations(self):
        return [(name, args) for name, args in self.calls if args[0] == "switch"]

    def test_requires_exactly_one_target_selector(self):
        with self.assertRaises(ValueError):
            self.run_branch("development-cleanup")
        with self.assertRaises(ValueError):
            self.run_branch("development-cleanup", repos=["core"], stack=True)

    def test_stack_branches_core_and_pinned_deps_only(self):
        self.assertEqual(self.run_branch("development-cleanup", stack=True), 0)
        self.assertEqual(self.mutations(), [
            ("core", ("switch", "--no-overwrite-ignore", "--no-track", "-c", "development-cleanup", "development")),
            ("dep", ("switch", "--no-overwrite-ignore", "--no-track", "-c", "development-cleanup", "development")),
        ])

    def test_all_branches_each_repo_from_its_own_base(self):
        self.assertEqual(self.run_branch("development-cleanup", all_repos=True), 0)
        self.assertEqual(self.mutations(), [
            ("core", ("switch", "--no-overwrite-ignore", "--no-track", "-c", "development-cleanup", "development")),
            ("dep", ("switch", "--no-overwrite-ignore", "--no-track", "-c", "development-cleanup", "development")),
            ("utility", ("switch", "--no-overwrite-ignore", "--no-track", "-c", "development-cleanup", "main")),
            ("docs", ("switch", "--no-overwrite-ignore", "--no-track", "-c", "development-cleanup", "main")),
        ])

    def test_from_override_and_dry_run_do_not_mutate(self):
        self.assertEqual(self.run_branch("hotfix", repos=["core"], base="main", dry_run=True), 0)
        self.assertEqual(self.mutations(), [])
        self.assertEqual(self.run_branch("hotfix", repos=["core"], base="main"), 0)
        self.assertEqual(self.mutations(), [
            ("core", ("switch", "--no-overwrite-ignore", "--no-track", "-c", "hotfix", "main")),
        ])

    def test_existing_branch_or_ref_namespace_conflict_blocks_before_mutation(self):
        self.existing_refs.add(("dep", "refs/heads/development-cleanup"))
        with self.assertRaises(ValueError):
            self.run_branch("development-cleanup", stack=True)
        self.assertEqual(self.mutations(), [])

        with self.assertRaises(ValueError):
            self.run_branch("development/cleanup", repos=["core"])
        self.assertEqual(self.mutations(), [])

    def test_dirty_repo_blocks_all_selected_repos(self):
        self.dirty = "dep"
        with self.assertRaises(ValueError):
            self.run_branch("development-cleanup", stack=True)
        self.assertEqual(self.mutations(), [])


if __name__ == "__main__":
    unittest.main()
