"""Legally Binding Snooze: one line spoken by a guilty pillow."""
import os
from pathlib import Path

CONFESSION = "I only held your head until 8:47 because you called me 'comfy' at midnight"
PUNCHLINE = "flattery is a legally binding snooze button."
MAX_CHARS = 160


def build_line() -> str:
    line = f"{CONFESSION}\u2014{PUNCHLINE}"
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line != line.strip() or "  " in line or "\t" in line:
        raise ValueError("line has stray whitespace")
    return line


def main() -> None:
    line = build_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != line:
        raise RuntimeError("read-back verification failed")
    print(written)
    print(f"chars={len(written)} words={len(written.split())}")


if __name__ == "__main__":
    main()
