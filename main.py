import os
from pathlib import Path


ENTRY = "LAST BLOCK MINED; MINER'S MOTHER REMINDS HIM THE ELECTRIC BILL IS STILL DUE IN DOLLARS"


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must contain exactly one line")
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("ENTRY must be between 1 and 200 characters")
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be whitespace-only")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
