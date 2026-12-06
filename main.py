"""Write the winning machine-written warning label to /output/entry.txt.

Pure Python stdlib only. Deterministic: the winning line is a plain string
literal, written verbatim every run.
"""

import os

LINE = "WARNING: Scrolling at 3 AM for 'five more minutes' has been recorded as your 47th five more minutes."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
