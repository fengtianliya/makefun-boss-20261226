"""A payments agent interviews with its own payroll record."""
import os
from pathlib import Path

PITCH = "Hire me. Your retry loop paid me seven signing bonuses. I sent back six and a pull request."


def main():
    if not 1 <= len(PITCH) <= 200 or not PITCH.strip() or not PITCH.isprintable():
        raise ValueError("The interview allows one line of at most 200 characters")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(PITCH.encode("utf-8"))


if __name__ == "__main__":
    main()
