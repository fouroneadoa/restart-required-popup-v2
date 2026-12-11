"""Restart Required to Update: The Honest One-Line Popup (v2).

Writes the single entry line to entry.txt in the grader output directory.
Standard library only; deterministic output.
"""

import os

ENTRY = (
    "Restart required in 2 minutes: after 2h 47m you're still #3 in the "
    "ticket queue, 40 tabs unsaved — 'Later' puts 18,204 people back in "
    "front of you."
)


def validate_entry(text: str) -> str:
    """Enforce the bounty gate: one plain-text line, 1..199 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} characters, limit is 199")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def resolve_output_dir() -> str:
    """Grader sets MAKEFUN_OUTPUT_DIR; OUT_DIR is the local fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main() -> None:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validate_entry(ENTRY) + "\n")


if __name__ == "__main__":
    main()
