"""A tiny late-arrival excuse, served warm."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my toddler hid my keys in his toy oven, "
    "then charged me one biscuit to reopen his restaurant."
)


def main() -> None:
    print(EXCUSE)
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()

# Entry for the late-excuse contest.
