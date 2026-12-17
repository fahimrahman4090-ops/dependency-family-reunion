"""214 Relatives and a Build Tool: specific scene, concrete detail, twist last."""

from pathlib import Path

ENTRY = "It's just a tiny helper that adds commas to numbers — it merely brings 214 relatives, a build tool, and one package last updated during the Bronze Age."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: one line, 1-200 characters, never blank.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
