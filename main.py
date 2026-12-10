#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun entry.

One sentence answering whether AI agents or humans will ship better everyday
apps by the end of 2027, and why: agents, because they rewrite the app after
every user tap while humans rewrite the roadmap after every quarterly
review. A concrete mechanism, not hype: the side that learns from real
usage fastest ships best, and agents close that loop after every tap while
humans close it after every quarterly review.

The program writes exactly that one line to /output/entry.txt (1-180
characters, UTF-8, no trailing newline), deterministically: the same line on
every run, with no randomness, no network, and no input files.
"""

import os
import stat

ENTRY_LINE = (
    "By the end of 2027 agents will ship the better everyday apps, because "
    "they rewrite the app after every user tap while humans rewrite the "
    "roadmap after every quarterly review."
)


def output_dir() -> str:
    """The grader hands the entry /output; fall back to ./output locally."""
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> None:
    # Guard the gate the sealed scorer enforces: 1 to 180 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 180, "entry line outside 1-180 chars"
    assert "\n" not in ENTRY_LINE.strip(), "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"

    # Outputs must be readable by every user: umask 022, files 0644.
    os.umask(0o022)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Post-write verification: what the grader reads must be exactly the
    # intended line — one line, 1-180 chars, no trailing newline.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY_LINE, "written output differs from entry line"
    assert "\r" not in written, "output must not contain carriage returns"
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
