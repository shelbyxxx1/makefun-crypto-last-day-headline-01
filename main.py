import os
from pathlib import Path


ENTRY = "LAST BLOCK MINED; MINER'S MOTHER REMINDS HIM THE ELECTRIC BILL IS STILL DUE IN DOLLARS"


def validate_entry(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must contain exactly one line without LF or CR characters")
    if not entry:
        raise ValueError("ENTRY must contain at least 1 character")
    if len(entry) > 200:
        raise ValueError(f"ENTRY exceeds the 200-character limit: {len(entry)} characters")
    if not entry.strip():
        raise ValueError("ENTRY must not be whitespace-only")


def get_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = get_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
