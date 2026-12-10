"""Agents vs Humans: one sentence on who ships better apps.

Writes exactly one line to /output/entry.txt (or ./output/entry.txt
when /output does not exist): a single sentence arguing that by the
end of 2027 agents will ship the better everyday apps.

Deterministic, stdlib only, no network access.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "By the end of 2027 agents will ship the better everyday apps, "
    "because they rewrite the app after every user tap while humans "
    "rewrite the roadmap after every quarterly review."
)


def output_dir() -> Path:
    """Prefer the shared /output directory when it exists."""
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    line = ENTRY_LINE
    assert 1 <= len(line) <= 180, "entry line must be 1-180 characters"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"

    os.umask(0o022)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    os.chmod(target, 0o644)

    # Post-write verification: re-read what landed on disk and confirm
    # it is byte-identical to the entry line, with no carriage returns.
    written = target.read_bytes().decode("utf-8")
    assert written == line, "entry.txt does not match ENTRY_LINE"
    assert "\r" not in written, "entry.txt must not contain carriage returns"
    assert not written.endswith("\n"), "entry.txt must have no trailing newline"


if __name__ == "__main__":
    main()
