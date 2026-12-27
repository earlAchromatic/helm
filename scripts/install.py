#!/usr/bin/env python3
"""Stage a fresh copy of this skill. Use --github SHA or --github main to refresh judgement."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/earlAchromatic/judgement.git"
DEFAULT_PIN = "5b190fd1a6ce39daadbb9a0a5cd3e52e7a66e135"
PAGES = ("principles.md", "frontend.md")


def fetch(folder, checkout, ref):
    """Export both pages from the same Git object without running repository code."""
    if ref != "main" and not re.fullmatch("[0-9a-f]{40}", ref):
        raise ValueError("Expected main or a full commit SHA")

    def git(*args):
        return subprocess.check_output(
            ["git", "-c", "credential.helper=", *args], cwd=checkout,
            env=dict(os.environ, GIT_TERMINAL_PROMPT="0"), timeout=45,
        )

    git("init", "--bare", "--quiet")
    git("fetch", "--quiet", "--no-tags", "--depth=1", REPO,
        "refs/heads/main" if ref == "main" else ref)
    commit = git("rev-parse", "--verify", "FETCH_HEAD^{commit}").decode().strip()
    if ref != "main" and commit != ref:
        raise ValueError("Unexpected judgement revision")
    folder.mkdir(parents=True, exist_ok=True)
    for page in PAGES:
        if not git("ls-tree", commit, "--", page).startswith(b"100644 blob "):
            raise ValueError(f"Missing regular guide {page}")
        content = git("show", f"{commit}:{page}")
        if not content.decode("utf-8").strip():
            raise ValueError(f"Empty guide {page}")
        (folder / page).write_bytes(content)
    (folder / "REVISION").write_text(commit + "\n")


def stage(destination, ref=None):
    if destination.exists() or destination.is_symlink() or destination.resolve().is_relative_to(ROOT):
        raise ValueError("Choose a new skill directory outside the source tree")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        prepared = Path(tmp) / "skill"
        shutil.copytree(ROOT, prepared, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
        guides = prepared / "references/judgement"
        pin = guides / "REVISION"
        current = pin.read_text().strip() if pin.is_file() else ""
        if ref or not current or not all((guides / p).is_file() and
                                         (guides / p).read_text().strip() for p in PAGES):
            fetch(guides, tmp, ref or current or DEFAULT_PIN)
        if not re.fullmatch("[0-9a-f]{40}", pin.read_text().strip()):
            raise ValueError("Invalid judgement revision")
        prepared.rename(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New directory for this role")
    parser.add_argument("--github", metavar="REV", help="Refresh both guides from a commit or main")
    args = parser.parse_args()
    try:
        stage(args.destination.expanduser().absolute(), args.github)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Cannot stage skill. {error}\n")
