"""The 2027 Chaos Forecast Open.

Writes one line -- a single forecast of how chaotic the 2027 economic
crisis will be -- to entry.txt inside the output folder.

The line is a trade-shock scene: 214 container ships anchored off the
coast, and the dock foreman's clipboard carrying a single word.
"""

import os

LINE = (
    "April 2027: 214 container ships sit anchored off the coast, and "
    "the dock foreman's clipboard has one word on it: waiting."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate_line(line):
    """Check the entry is one non-blank line within the 1-140 gate."""
    line = line.strip()
    if not line or len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise SystemExit("line must be 1 to 140 characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if "2027" not in line:
        raise SystemExit("line must forecast the 2027 crisis")
    return line


def write_entry(out_dir, line):
    """Write the line with no trailing newline, then read it back."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        if f.read() != line:
            raise SystemExit("verification failed: entry.txt mismatch")
    return path


def main():
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir, line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
