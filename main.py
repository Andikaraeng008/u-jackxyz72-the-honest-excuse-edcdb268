# The Honest Excuse, Pilihan 0 (89 chars, gate 1-280).
# The confession: I underestimated the work, then hoped the deadline
# would return the favour. Revised after transcript check.
from pathlib import Path

LINE = "I underestimated it, then spent two days hoping the deadline would underestimate me back."


def main() -> None:
    # Gate check: one honest line, 1-280 characters.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE and LINE.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
