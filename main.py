"""One-line entry: Houseplant's One-Line Complaint (make.fun)."""

import os

LINE = "Day 7 without water: I've updated my will, the cactus gets everything, and honestly he's earned it."


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
