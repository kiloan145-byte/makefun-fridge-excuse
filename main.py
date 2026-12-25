"""The 2 AM Fridge Excuse: one funny line.

Writes a single line (14 words, 83 characters, under the 15-word cap) —
the excuse a smart fridge gives at 2 AM when all the snacks are gone — to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.
"""

import os

LINE = "Camera, 1:47 AM: you ate everything, thanked me, framed Dave. Footage sent to Dave."


def main() -> None:
    assert 1 <= len(LINE) <= 100 and LINE.strip()
    assert len(LINE.split()) < 15
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
