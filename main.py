"""A tiny emitter for one sheepish boardroom apology.

The brief asks for a single clean excuse, blurted out by somebody who
has just surfaced from an accidental nap during a work meeting. This
script keeps that apology in one place, checks its size, and drops it
where the grader expects to find it.
"""

from pathlib import Path

# The whole performance: one groggy sentence, delivered with confidence.
APOLOGY = (
    "Sorry, I blinked in slow motion around slide 47 \u2014 can we rewind "
    "to where my nodding still passed for agreement, not a neck problem?"
)

MAX_CHARS = 160
DESTINATION = Path("/output/entry.txt")


def check_apology(line: str) -> str:
    """Return the line unchanged, provided it fits the contest cap."""
    assert line.strip(), "the excuse must not be blank"
    assert "\n" not in line, "one excuse, one line: no embedded newline allowed"
    assert len(line) <= MAX_CHARS, f"excuse runs {len(line)} chars, cap is {MAX_CHARS}"
    return line


def deliver(line: str) -> None:
    """Write the checked line, plus a trailing newline, to the output file."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    line = check_apology(APOLOGY)
    deliver(line)
    print(line)


if __name__ == "__main__":
    main()
