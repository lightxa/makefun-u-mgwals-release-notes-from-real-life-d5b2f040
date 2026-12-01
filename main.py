"""Release Notes From Real Life.

Writes one brutally honest changelog line, 160 characters at most, for an
everyday habit: the "quick 5-minute scroll" that eats the evening. Pure
stdlib, deterministic, no network. Output goes to /output/entry.txt.
"""

import os

ENTRY = (
    "v4.0.0: 'Quick 5-minute scroll' now logs 47 minutes. "
    "Added 12 new tabs. Closed none. Fix deferred to Monday. (BUG-2049)"
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the gate contract: UTF-8 text of 1 to 160 characters."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters, over the 160 cap")


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
