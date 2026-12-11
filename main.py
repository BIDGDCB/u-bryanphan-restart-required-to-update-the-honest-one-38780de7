"""Write the entry line to /output/entry.txt."""
import os

LINE = "Restart required to update: yes, right now, with 40 unsaved tabs and your file at 98% — I'm installing a new settings icon and I will not be taking questions."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
