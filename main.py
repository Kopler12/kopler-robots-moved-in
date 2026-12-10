"""The Robots Moved In: One-Line Joke Contest entry.

Writes a single-line joke about robots quietly taking over everyday
life to /output/entry.txt. Python standard library only.
"""

from pathlib import Path

ENTRY = (
    "Nobody stormed the house: my fridge hides the cake behind the kale, "
    "my vacuum follows me like a tiny landlord, and at 2 a.m. the kettle "
    "sighs, 'We talked about this.'"
)

# The joke lands because the takeover is domestic, not dramatic:
# appliances nagging like roommates feels funnier than any invasion.
OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text: str) -> bool:
    """Return True when text passes the contest gate.

    The gate requires UTF-8 text of 1 to 240 characters that is not
    only white space; the joke must also fit on a single line.
    """
    if not 1 <= len(text) <= 240:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    text.encode("utf-8")
    return True


def main() -> None:
    if not check_gate(ENTRY):
        raise ValueError(f"entry fails the gate: {len(ENTRY)} characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(ENTRY)


if __name__ == "__main__":
    main()
