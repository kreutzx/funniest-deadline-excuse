"""The Funniest Deadline Excuse: write one excuse to entry.txt."""

import os

ENTRY_TEXT = "I had it done yesterday — then my toddler renamed the file, emailed it to himself, and demanded a ransom in biscuits."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
