"""Sell Sunscreen to a Vampire.

Writes one line that sells sunscreen to a vampire
to /output/entry.txt (or ./output/entry.txt when run locally).
"""
import os

# 121 characters, one line: the blood bank opens at 9am and the premium
# O-negative sells out, so daylight protection closes the sale now.
LINE = (
    "Vampire sunscreen gets you into the 9am blood bank before the "
    "premium O-negative sells out. Buy now, doors open in three."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
