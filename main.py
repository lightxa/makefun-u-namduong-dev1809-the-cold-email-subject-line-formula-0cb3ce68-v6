"""Write one reusable cold email subject line formula plus a filled example."""

import os

LINES = [
    "Formula: [Added capacity] at [Company]: fill [number + unfilled slots] in [days] without [expensive workaround]?",
    "Example: 2 new chairs at BrightSmile Dental: fill 18 hygiene gaps in 14 days without agency fees?",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    words = len(text.split())
    chars = len(text.rstrip("\n"))
    assert words < 40, f"Entry must be under 40 words, got {words}"
    assert chars <= 280, f"Entry must be at most 280 characters, got {chars}"

    if os.path.isdir("/output"):
        output_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)

    print(text, end="")
    print(f"Words: {words}")
    print(f"Characters: {chars}")


if __name__ == "__main__":
    main()
