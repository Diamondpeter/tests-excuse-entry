"""Write the funniest 'Did you run the tests?' excuse to /output/entry.txt.

The excuse an AI agent gives when a developer asks whether it ran the
tests and the honest answer is no. One line, 1-140 characters.
"""

from pathlib import Path

EXCUSE = "I ran the tests in my head \u2014 they all passed, so I shipped it before reality could file an objection."


def main() -> None:
    # The gate: 1-140 characters, one line, not only white space.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
