#!/usr/bin/env python3
"""Repo rule: commit messages name human authors only. No AI co-author trailers or tool
signatures (Co-Authored-By: Claude / Copilot / ChatGPT / Gemini ..., "Generated with ...",
session links). The person who commits is the author; an assistant is a tool, like an editor.

  check_commit_trailers.py --message FILE    # commit-msg hook
  check_commit_trailers.py --range A..B      # every commit in a range (CI, pre-push)
  check_commit_trailers.py --range SHA       # SHA and all its ancestors
Only stdlib. Exit 1 on a violation, 2 on usage / git errors.
"""
import re, subprocess, sys

AI = r"(claude|anthropic|openai|chatgpt|gpt-?\d|codex|copilot|gemini|google\s*ai|cursor|aider|devin|bot\b)"
RULES = [
    re.compile(rf"^\s*co-authored-by:.*{AI}", re.I | re.M),
    re.compile(r"^\s*co-authored-by:.*noreply@(anthropic|openai)\.com", re.I | re.M),
    re.compile(r"generated (with|by) .*?(claude|chatgpt|copilot|gemini|codex|cursor|ai\b)", re.I),
    re.compile(r"^\s*(claude|codex|cursor)-session:", re.I | re.M),
    re.compile(r"claude\.ai/code/session", re.I),
]


def problems(msg: str) -> list[str]:
    lines = [l for l in msg.splitlines() if not l.startswith("#")]
    return [l.strip() for l in lines if any(r.search(l) for r in RULES)]


def git(*a) -> str:
    r = subprocess.run(["git", *a], capture_output=True, text=True)
    if r.returncode:
        print(f"check_commit_trailers: git {' '.join(a)} failed: {r.stderr.strip()}", file=sys.stderr)
        sys.exit(2)
    return r.stdout


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] not in ("--message", "--range"):
        print(__doc__, file=sys.stderr)
        return 2
    found = []
    if sys.argv[1] == "--message":
        found = [("this commit", p) for p in problems(open(sys.argv[2], encoding="utf-8").read())]
    else:
        for sha in git("rev-list", sys.argv[2]).split():
            found += [(sha[:9], p) for p in problems(git("log", "-1", "--format=%B", sha))]
    for where, p in found:
        print(f"{where}: AI co-author / tool signature not allowed in commit messages: {p!r}", file=sys.stderr)
    if found:
        print("Repo rule (CONTRIBUTING.md): commits name human authors only. Remove the line and commit again.",
              file=sys.stderr)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
