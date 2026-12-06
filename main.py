"""Write the winning machine-written warning label to /output/entry.txt.

Pure Python stdlib only. Deterministic: the winning line is a plain string
literal, written verbatim every run. The gate allows 1-200 characters.
"""

import os

LINE = "WARNING: Scrolling at 3 AM for 'five more minutes' has been recorded as your 47th five more minutes."


def write_entry(path, line):
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", LINE)


if __name__ == "__main__":
    main()
