"""One-line late excuse entry (<= 160 chars), written to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my alarm and I are in a toxic relationship - "
    "it screams, I ignore it, then we both pretend nothing happened."
)
MAX_CHARS = 160


def check(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if not line.strip():
        raise ValueError("excuse must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> None:
    check(EXCUSE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_text(EXCUSE + "\n", encoding="utf-8")
    tmp.replace(out_dir / "entry.txt")  # atomic: never a half-written entry
    print(EXCUSE)


if __name__ == "__main__":
    main()
