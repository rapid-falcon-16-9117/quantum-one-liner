"""Quantum One-Liner Sprint: writes one funny line to entry.txt.

The line is a qubit's diary entry about being measured: the observed
turns the tables on the observer.
"""

import os

LINE = "Qubit 12's diary, day 3: 'Still spinning. The physicist keeps measuring me. I have started measuring him back.'"


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
