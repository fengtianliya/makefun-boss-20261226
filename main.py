"""An agent interviews for a payments job."""
import os
from pathlib import Path

PITCH = "Hire me. When a $40,000 refund times out, I check the ledger before making the same customer happy twice."


def main():
    if not 1 <= len(PITCH) <= 200 or "\n" in PITCH or "\r" in PITCH:
        raise ValueError("The interview allows one line of at most 200 characters")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(PITCH.encode("utf-8"))


if __name__ == "__main__":
    main()
