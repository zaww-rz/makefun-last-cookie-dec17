"""Write the one-line entry for the Last Cookie Excuse bounty."""

from pathlib import Path

ENTRY = (
    "We split the last Christmas cookie, but my brother's half had "
    "9 chips to my 4, so I ate his too — for fairness."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
