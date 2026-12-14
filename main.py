"""Bitcoin Next Friday: One Number, One Reason.

Spot check on 2026-12-14: BTC traded near $47,395 after repeated
rejection near the recent highs, in a month down roughly a quarter.
The call is for a modest leg lower by Friday 2026-12-18 as trapped late
longs exit into thin pre-holiday liquidity, rather than a chase
through resistance with no fresh catalyst in sight.
"""

from pathlib import Path

PRICE = "$46,850"
WHEN = "next Friday"
REASON = (
    "repeated rejection at the highs trapped late longs, and thin "
    "pre-holiday liquidity lets their stops cascade before "
    "dip-buyers defend"
)
LIMIT = 160


def compose() -> str:
    """Assemble the single exact price and its one reason."""
    return f"{PRICE} {WHEN}: {REASON}."


def checked(line: str) -> str:
    """Enforce the gate: one line, non-empty, within the cap."""
    if "\n" in line or "$" not in line:
        raise ValueError("the call needs one price on one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"call is {len(line)} chars, limit {LIMIT}")
    return line


def main() -> None:
    line = checked(compose())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"{line} [{len(line)}/{LIMIT}]")


if __name__ == "__main__":
    main()
