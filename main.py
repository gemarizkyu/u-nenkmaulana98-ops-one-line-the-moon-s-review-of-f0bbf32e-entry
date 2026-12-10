"""One-line review of Earth, written in the voice of the Moon.

Writes a single original one-line review to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no model calls.
The line is 127 characters, one line, inside the 1-140 gate.
"""

from pathlib import Path

SETUP = "Four billion years pulling your tides,"
DETAIL = "and the species that finally looked back"
PUNCH = "still asks the stars for directions."
RATING = "Two stars."


def build_review() -> str:
    """Assemble the single review line from its parts.

    Setup frames the Moon's four-billion-year tenure and its one
    concrete job, the tides; the detail is the species that finally
    stared back at it; the punch is that the species asks the stars
    for directions while ignoring the Moon right above it; the
    closing rating turns the line into an actual review, the way a
    reviewer leaves stars. The line is one a reader would repeat.
    """
    return f"{SETUP} {DETAIL} {PUNCH} {RATING}"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_review()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"review line is {len(line)} characters, must be 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("review line must be a single line")
    # Write exactly the review line: no trailing newline, so the file
    # holds one line of 1-140 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
