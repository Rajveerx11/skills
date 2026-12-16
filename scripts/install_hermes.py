#!/usr/bin/env python3
"""Preview, install, or verify this complete portfolio for Hermes Agent."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

IGNORED_NAMES = {"__pycache__", ".pytest_cache", ".mypy_cache"}
IGNORED_SUFFIXES = {".pyc", ".pyo"}


def default_hermes_home() -> Path:
    configured = os.environ.get("HERMES_HOME", "").strip()
    if configured:
        return Path(configured).expanduser()
    if sys.platform == "win32":
        local_appdata = os.environ.get("LOCALAPPDATA", "").strip()
        base = Path(local_appdata) if local_appdata else Path.home() / "AppData" / "Local"
        return base / "hermes"
    return Path.home() / ".hermes"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", type=Path, default=Path.cwd())
    parser.add_argument(
        "--dest",
        type=Path,
        default=default_hermes_home() / "skills" / "rajveer-skills",
        help="Dedicated Hermes destination for this portfolio",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--verify-only", action="store_true")
    return parser.parse_args()


def skill_dirs(repo: Path) -> list[Path]:
    skills_root = repo / "skills"
    if not skills_root.is_dir():
        raise ValueError(f"Missing canonical skills directory: {skills_root}")
    found = sorted(path.parent for path in skills_root.glob("*/*/SKILL.md"))
    if not found:
        raise ValueError(f"No skills found under: {skills_root}")
    names = [path.name for path in found]
    duplicates = sorted({name for name in names if names.count(name) > 1})
    if duplicates:
        raise ValueError(f"Duplicate skill names: {', '.join(duplicates)}")
    return found


def included_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if any(part in IGNORED_NAMES for part in relative.parts):
            continue
        if path.is_symlink() or path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example"):
            raise ValueError("Refusing private state or symlinks in a Hermes bulk install. Reconcile files individually.")
        if path.is_file() and path.suffix not in IGNORED_SUFFIXES:
            files.append(path)
    return sorted(files, key=lambda path: path.relative_to(root).as_posix())


def tree_hash(root: Path) -> str:
    digest = hashlib.sha256()
    for path in included_files(root):
        relative = path.relative_to(root).as_posix().encode("utf-8")
        digest.update(relative)
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def portfolio_hash(repo: Path) -> str:
    digest = hashlib.sha256()
    for source in skill_dirs(repo):
        relative = source.relative_to(repo / "skills").as_posix().encode("utf-8")
        digest.update(relative)
        digest.update(b"\0")
        digest.update(tree_hash(source).encode("ascii"))
        digest.update(b"\0")
    return digest.hexdigest()


def destination_hash(dest: Path) -> str:
    if not dest.is_dir():
        raise ValueError(f"Hermes portfolio is not installed: {dest}")
    digest = hashlib.sha256()
    found = sorted(path.parent for path in dest.glob("*/*/SKILL.md"))
    for installed in found:
        relative = installed.relative_to(dest).as_posix().encode("utf-8")
        digest.update(relative)
        digest.update(b"\0")
        digest.update(tree_hash(installed).encode("ascii"))
        digest.update(b"\0")
    return digest.hexdigest()


def verify(repo: Path, dest: Path) -> bool:
    source_skills = skill_dirs(repo)
    installed_skills = (
        sorted(path.parent for path in dest.glob("*/*/SKILL.md"))
        if dest.is_dir()
        else []
    )
    source_names = [path.name for path in source_skills]
    installed_names = [path.name for path in installed_skills]
    hashes_match = dest.is_dir() and portfolio_hash(repo) == destination_hash(dest)
    ok = source_names == installed_names and hashes_match
    print(
        f"Hermes verification: skills={len(installed_names)}/{len(source_names)} "
        f"hashes={'match' if hashes_match else 'differ'}"
    )
    if not ok:
        missing = sorted(set(source_names) - set(installed_names))
        extra = sorted(set(installed_names) - set(source_names))
        if missing:
            print(f"Missing: {', '.join(missing)}")
        if extra:
            print(f"Extra: {', '.join(extra)}")
    return ok


def copy_portfolio(repo: Path, stage: Path) -> None:
    for source in skill_dirs(repo):
        category = source.parent.name
        destination = stage / category / source.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(
            source,
            destination,
            ignore=shutil.ignore_patterns(
                "__pycache__", "*.pyc", "*.pyo", ".pytest_cache", ".mypy_cache"
            ),
        )


def install(repo: Path, dest: Path) -> Path:
    repo = repo.resolve()
    if dest.expanduser().is_symlink():
        raise ValueError("Refusing to replace a linked Hermes root.")
    dest = dest.expanduser().resolve()
    if dest.name != "rajveer-skills":
        raise ValueError(
            "Refusing broad replacement: --dest must end with 'rajveer-skills'"
        )
    dest.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".rajveer-skills-stage-", dir=dest.parent))
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    backup_base = (
        dest.parent.parent / "skill-backups"
        if dest.parent.name == "skills"
        else dest.parent / ".skill-backups"
    )
    backup_root = backup_base / timestamp
    backup = backup_root / "rajveer-skills"
    moved_existing = False
    installed_new = False
    try:
        if dest.exists():
            # A whole-tree swap would discard external links and local extensions.
            if any(p.is_symlink() for p in dest.rglob("*")):
                raise ValueError("Existing Hermes tree has links. Preserve it and reconcile files individually.")
            installed_dirs = {p.parent for p in dest.glob("*/*/SKILL.md")}
            if any(not installed_dirs.intersection(file.parents) for file in included_files(dest)):
                raise ValueError("Unexpected files outside installed skill directories. Reconcile before updating.")
            prior = []
            for record in backup_base.glob("*/receipt.json"):
                data = json.loads(record.read_text(encoding="utf-8"))
                if data.get("destination") == str(dest):
                    prior.append((record, data["portfolio_sha256"]))
            if not prior or max(prior)[1] != destination_hash(dest):
                raise ValueError("Existing Hermes installation is untracked or has local edits. Reconcile before replacing it.")
        source_hash = portfolio_hash(repo)
        copy_portfolio(repo, stage)
        if source_hash != destination_hash(stage):
            raise RuntimeError("Staged portfolio hash differs from canonical repository")
        if dest.exists():
            backup_root.mkdir(parents=True, exist_ok=True)
            shutil.move(str(dest), str(backup))
            moved_existing = True
        os.replace(stage, dest)
        installed_new = True
        if not verify(repo, dest):
            raise RuntimeError("Installed portfolio verification failed")
    except Exception:
        if stage.exists():
            shutil.rmtree(stage, ignore_errors=True)
        if installed_new and dest.exists():
            shutil.rmtree(dest)
        if moved_existing and backup.exists():
            shutil.move(str(backup), str(dest))
        raise

    backup_root.mkdir(parents=True, exist_ok=True)
    receipt = {
        "installed_at": datetime.now(timezone.utc).isoformat(),
        "source": str(repo),
        "destination": str(dest),
        "skills": len(skill_dirs(repo)),
        "portfolio_sha256": portfolio_hash(repo),
        "previous_install_backup": str(backup) if moved_existing else None,
    }
    (backup_root / "receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )
    return backup_root


def main() -> int:
    args = parse_args()
    repo = args.repo.resolve()
    dest = args.dest.expanduser().absolute()
    try:
        count = len(skill_dirs(repo))
        if args.verify_only:
            return 0 if verify(repo, dest) else 1
        if not args.apply:
            state = "replace with backup" if dest.exists() else "create"
            print(f"Dry run: install {count} skills to {dest} ({state})")
            print("Run again with --apply to install.")
            return 0
        backup_root = install(repo, dest)
        print(f"Installed {count} skills to {dest}")
        print(f"Receipt and optional backup: {backup_root}")
        return 0
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
