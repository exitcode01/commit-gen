import re
import subprocess

from .config import get_max_diff_chars

EXCLUDE_PATTERNS = [
    r"package-lock\.json", r"yarn\.lock", r"pnpm-lock\.yaml",
    r"poetry\.lock", r"Cargo\.lock", r"go\.sum", r"Gemfile\.lock",
    r"composer\.lock", r"\.lock$", r"/dist/", r"/build/",
    r"__pycache__", r"\.pyc$",
]


def _run(cmd: list[str]) -> str:
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def _filter_diff(diff: str) -> str:
    lines, filtered, skip = diff.split("\n"), [], False
    for line in lines:
        if line.startswith("diff --git"):
            skip = any(re.search(p, line) for p in EXCLUDE_PATTERNS)
        if not skip:
            filtered.append(line)
    return "\n".join(filtered)


def get_staged_diff() -> str:
    """Return the filtered, truncated staged git diff."""
    diff = _run(["git", "diff", "--cached"])
    if not diff.strip():
        return "No staged changes."
    diff = _filter_diff(diff)
    limit = get_max_diff_chars()
    if len(diff) > limit:
        diff = diff[:limit] + "\n\n[diff truncated]"
    return diff


def get_recent_commits() -> str:
    """Return the last 10 commit messages to infer project style."""
    out = _run(["git", "log", "--oneline", "-10"])
    return out or "No commits yet."


def get_branch_name() -> str:
    """Return the current branch name for feature context."""
    return _run(["git", "branch", "--show-current"]).strip() or "unknown"
