from pathlib import Path


ENTRY = (
    "Next week Bitcoin closes at exactly $42,069 as AI agents spend $4 billion "
    "defending the number because their risk committee was trained on Reddit."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("The entry must contain between 1 and 280 characters.")
    if not ENTRY.endswith(".") or any(mark in ENTRY[:-1] for mark in ".!?"):
        raise ValueError("The entry must contain exactly one sentence.")

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
