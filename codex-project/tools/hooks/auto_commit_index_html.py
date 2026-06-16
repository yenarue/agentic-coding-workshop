#!/usr/bin/env python3
"""Stop hook wrapper that auto-commits index.html only when it changed."""

from __future__ import annotations

import importlib.util
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def run_git(args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        text=True,
        capture_output=True,
    )


def main() -> int:
    script_path = Path(__file__).resolve()
    script_dir = script_path.parent

    repo_root = None
    repo_probe = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        cwd=str(script_dir),
        text=True,
        capture_output=True,
    )
    if repo_probe.returncode == 0:
        repo_root = Path(repo_probe.stdout.strip())
    else:
        fallback_root = script_path.parents[2]
        repo_root = fallback_root

    log_path = repo_root / ".codex" / "logs" / "auto_commit_index_html.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)

    def log(status: str, message: str = "") -> None:
        line = f"{now_iso()} {status}"
        if message:
            line = f"{line} {message}"
        with log_path.open("a", encoding="utf-8") as handle:
            handle.write(line + "\n")

    def emit(status: str, message: str = "") -> None:
        if message:
            print(f"{status} {message}")
        else:
            print(status)
        log(status, message)

    emit(
        "START",
        f"repo_root={repo_root} python={sys.executable} os={platform.system()}",
    )

    python_ok = bool(sys.executable) and Path(sys.executable).exists()
    git_path = shutil.which("git")
    git_ok = bool(git_path)
    repo_ok = repo_probe.returncode == 0
    index_html = repo_root / "index.html"
    index_html_exists = index_html.exists()
    git_user_name = ""
    git_user_email = ""
    index_lock = repo_root / ".git" / "index.lock"
    index_lock_exists = index_lock.exists()

    if repo_ok and git_ok:
        name_proc = run_git(["config", "--get", "user.name"], repo_root)
        email_proc = run_git(["config", "--get", "user.email"], repo_root)
        git_user_name = name_proc.stdout.strip()
        git_user_email = email_proc.stdout.strip()
    else:
        git_user_name = ""
        git_user_email = ""

    emit(
        "ENV_CHECK_OK",
        (
            f"python_ok={python_ok} git_ok={git_ok} repo_ok={repo_ok} "
            f"index_html_exists={index_html_exists} git_user_name={git_user_name!r} "
            f"git_user_email={git_user_email!r} index_lock_exists={index_lock_exists}"
        ),
    )

    if not python_ok:
        emit("GIT_COMMIT_FAILED", "python executable unavailable")
        return 1

    if not git_ok:
        emit("GIT_COMMIT_FAILED", "git executable unavailable")
        return 1

    if not repo_ok:
        emit("GIT_COMMIT_FAILED", "not a git repository")
        return 1

    if not index_html_exists:
        emit("INDEX_HTML_NOT_FOUND", "index.html is missing")
        return 0

    if index_lock_exists:
        emit("GIT_COMMIT_FAILED", ".git/index.lock exists")
        return 1

    status_proc = run_git(["status", "--porcelain", "--", "index.html"], repo_root)
    if status_proc.returncode != 0:
        emit("GIT_COMMIT_FAILED", status_proc.stderr.strip() or "git status failed")
        return 1

    if not status_proc.stdout.strip():
        emit("NO_INDEX_HTML_CHANGE")
        return 0

    emit("INDEX_HTML_CHANGED")

    add_proc = run_git(["add", "--", "index.html"], repo_root)
    if add_proc.returncode != 0:
        emit("GIT_COMMIT_FAILED", add_proc.stderr.strip() or "git add failed")
        return 1

    pre_commit_spec = importlib.util.find_spec("pre_commit")
    if pre_commit_spec is None:
        emit("PRE_COMMIT_NOT_INSTALLED_SKIP")
    else:
        pre_commit_proc = subprocess.run(
            [
                sys.executable,
                "-m",
                "pre_commit",
                "run",
                "--files",
                "index.html",
            ],
            cwd=str(repo_root),
            text=True,
            capture_output=True,
        )
        if pre_commit_proc.returncode != 0:
            emit(
                "PRE_COMMIT_FAILED",
                pre_commit_proc.stderr.strip() or pre_commit_proc.stdout.strip() or "pre-commit failed",
            )
            return 1

    add_after_pre_commit = run_git(["add", "--", "index.html"], repo_root)
    if add_after_pre_commit.returncode != 0:
        emit(
            "GIT_COMMIT_FAILED",
            add_after_pre_commit.stderr.strip() or "git add after pre-commit failed",
        )
        return 1

    diff_proc = run_git(["diff", "--cached", "--quiet", "--", "index.html"], repo_root)
    if diff_proc.returncode == 0:
        emit("NO_STAGED_INDEX_HTML_CHANGE")
        return 0
    if diff_proc.returncode not in (0, 1):
        emit("GIT_COMMIT_FAILED", diff_proc.stderr.strip() or "git diff --cached failed")
        return 1

    commit_proc = run_git(["commit", "-m", "auto: update index.html"], repo_root)
    if commit_proc.returncode != 0:
        emit(
            "GIT_COMMIT_FAILED",
            commit_proc.stderr.strip() or commit_proc.stdout.strip() or "git commit failed",
        )
        return 1

    hash_proc = run_git(["rev-parse", "HEAD"], repo_root)
    commit_hash = hash_proc.stdout.strip() if hash_proc.returncode == 0 else "unknown"
    emit("COMMIT_SUCCESS", commit_hash)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
