import os
from pathlib import Path

ENTRY = (
    "I'm out for New Year's Day; my twins fine me $5 for each work "
    "email I send, and this auto-reply is buying them a pony."
)


def main() -> None:
    # The grader owns the output directory; only the file gets chmod.
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
