"""Houseplant's complaint: one line, sent after a week without water."""

import os

ENTRY = "Seven days without water. I've stopped making oxygen. From now on, the air in this room is your problem."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
