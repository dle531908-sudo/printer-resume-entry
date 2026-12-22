import os
from pathlib import Path

ENTRY_TEXT = "I jammed on your resume, page one. Even I refuse to be associated with that job history."


def resolve_entry_path():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    dir_path = Path(env_dir) if env_dir else Path(__file__).resolve().parent / "output"
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path / "entry.txt"


def main():
    """Write the entry text to entry.txt and print it."""
    out = resolve_entry_path()
    out.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
