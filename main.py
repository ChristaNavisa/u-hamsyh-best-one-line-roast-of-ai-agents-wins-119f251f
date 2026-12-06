"""Cron Job with a Venture Round -- one-line roast of overhyped AI agents.

Writes a single-sentence roast (at most 160 characters) to /output/entry.txt.
Deterministic: the same bytes on every run. Standard library only, no network.
"""

from pathlib import Path

ENTRY = "It's not an agent, it's a cron job with a venture round and a superiority complex."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate mirror: the sealed scorer requires 1-160 characters, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-160 non-blank characters, got {len(ENTRY)}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
