"""Cold email subject line formula entry."""

from pathlib import Path

FORMULA = (
    "Formula: [Added capacity] at [Company]: fill "
    "[number + unfilled slots] in [days] without [expensive workaround]?"
)
EXAMPLE = (
    "Example: 2 new chairs at BrightSmile Dental: fill 18 hygiene gaps "
    "in 14 days without agency fees?"
)
ENTRY = FORMULA + "\n" + EXAMPLE


def validate(entry: str) -> None:
    if len(entry.split()) >= 40 or len(entry) > 280:
        raise ValueError("Formula and example must stay under 40 words and 280 characters")
    if not entry.startswith("Formula:") or "\nExample:" not in entry:
        raise ValueError("Entry needs a formula line and an example line")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY.split()), len(ENTRY))


if __name__ == "__main__":
    main()
