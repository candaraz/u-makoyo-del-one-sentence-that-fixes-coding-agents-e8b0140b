from pathlib import Path

ENTRY = (
    "After your last edit, run the narrowest relevant test command; "
    "if it fails, fix and rerun it, and report the exact result"
)
ENTRY += "—or what remains unverified—before calling the work done."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
