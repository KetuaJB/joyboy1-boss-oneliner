"""Write the one line to /output/entry.txt."""

import os

LINE = (
    "My review said 'exceeds expectations,' my raise said 'no budget,' "
    "and then you threw a pizza party — honestly, that pizza now has a "
    "clearer promotion path than I do — and it arrived in 30 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
