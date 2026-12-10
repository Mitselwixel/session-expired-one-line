import os
from pathlib import Path

ENTRY_TEXT = (
    "Your session has expired. Please log in again; "
    "your unsaved work is now folklore."
)


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(
        ENTRY_TEXT + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
