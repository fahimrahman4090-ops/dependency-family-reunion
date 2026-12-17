"""214 Relatives and a Build Tool.

One-line entry for the make.fun bounty: a tiny comma-formatting helper
that drags in an entire extended family of dependencies. The joke is
built in three beats -- small promise, absurd entourage, Bronze Age
punchline last -- so the twist lands at the very end of the line.
"""

from pathlib import Path

ENTRY = (
    "It's just a tiny helper that adds commas to numbers — it merely "
    "brings 214 relatives, a build tool, and one package last updated "
    "during the Bronze Age."
)
MAX_CHARS = 200
MIN_CHARS = 1
OUTPUT = Path("/output/entry.txt")
__all__ = ["ENTRY", "MAX_CHARS", "validate", "write_entry", "main"]


def validate(text: str) -> str:
    """Enforce the gate: exactly one non-blank line within the limit."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-blank line")
    return text


def write_entry(text: str, destination: Path = OUTPUT) -> Path:
    """Write the validated line and read it back to prove it landed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(text), encoding="utf-8")
    if destination.read_text(encoding="utf-8") != text:
        raise OSError("read-back mismatch after writing entry")
    return destination


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
