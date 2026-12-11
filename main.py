"""Write the entry line to entry.txt.

The joke gives the update dialog the honesty it never has: it admits the
timing is chosen for maximum damage (40 unsaved tabs, a download at 98%),
confesses the payoff is a redrawn settings icon, and then hides behind
the press-conference refusal to take questions. The line is kept verbatim
below; OUTPUT_DIR only changes where it is written.
"""
import os

LINE = "Restart required to update: yes, right now, with 40 unsaved tabs and your file at 98% — I'm installing a new settings icon and I will not be taking questions."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
