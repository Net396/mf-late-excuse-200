"""Funniest one-line excuse for being late (200 chars)."""

import os

EXCUSE = (
    "My neighbor's toddler hid my left shoe in the freezer, and I only "
    "found it because the bag of peas was wearing it better than I ever had."
)


def main() -> None:
    # One line only, 200 characters at most.
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
