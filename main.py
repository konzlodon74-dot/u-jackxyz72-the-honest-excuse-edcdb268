from pathlib import Path

LINE = (
    "Sorry I missed the deadline: I opened the file, panicked at how "
    "little was done, renamed it FINAL_v7, and spent the evening "
    "polishing the title so it would look like a document a competent "
    "person had abandoned."
)


def main() -> None:
    out = Path("/output") if Path("/output").is_dir() else Path("output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
