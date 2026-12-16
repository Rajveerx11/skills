from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("install_hermes.py")


class HermesInstallerTests(unittest.TestCase):
    def make_repo(self, root: Path, text: str = "body") -> Path:
        repo = root / "repo"
        skill = repo / "skills" / "building" / "sample"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text(
            f"---\nname: sample\ndescription: Sample skill\n---\n{text}\n",
            encoding="utf-8",
        )
        return repo

    def run_installer(self, repo: Path, dest: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(repo), "--dest", str(dest), *args],
            check=False,
            capture_output=True,
            text=True,
        )

    def test_dry_run_does_not_write(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = self.make_repo(root)
            dest = root / ".hermes" / "skills" / "rajveer-skills"
            result = self.run_installer(repo, dest)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(dest.exists())

    def test_apply_then_verify(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = self.make_repo(root)
            dest = root / ".hermes" / "skills" / "rajveer-skills"
            applied = self.run_installer(repo, dest, "--apply")
            self.assertEqual(applied.returncode, 0, applied.stderr)
            verified = self.run_installer(repo, dest, "--verify-only")
            self.assertEqual(verified.returncode, 0, verified.stdout + verified.stderr)
            self.assertTrue((dest / "building" / "sample" / "SKILL.md").is_file())

    def test_refuses_to_replace_live_local_edits_and_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = self.make_repo(root)
            dest = root / ".hermes" / "skills" / "rajveer-skills"
            self.assertEqual(self.run_installer(repo, dest, "--apply").returncode, 0)
            skill = dest / "building" / "sample"
            local = skill / "SKILL.md"
            local.write_text("local revision", encoding="utf-8")
            self.assertNotEqual(self.run_installer(repo, dest, "--apply").returncode, 0)
            self.assertEqual(local.read_text(encoding="utf-8"), "local revision")
            (skill / ".env").symlink_to(root / "private")
            self.assertNotEqual(self.run_installer(repo, dest, "--apply").returncode, 0)
            self.assertTrue((skill / ".env").is_symlink())
            self.assertTrue(local.exists())

    def test_verify_detects_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = self.make_repo(root)
            dest = root / ".hermes" / "skills" / "rajveer-skills"
            self.assertEqual(self.run_installer(repo, dest, "--apply").returncode, 0)
            installed = dest / "building" / "sample" / "SKILL.md"
            installed.write_text("changed", encoding="utf-8")
            verified = self.run_installer(repo, dest, "--verify-only")
            self.assertEqual(verified.returncode, 1)


if __name__ == "__main__":
    unittest.main()
