#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That — make.fun one-liner entry."""
import os

LINE = "I called my cat Biscuit because on his first night home he fell asleep on my chest, warm and round as a biscuit out of the oven."

def main():
    text = LINE.strip()
    n = len(text)
    if n < 1 or n > 280:
        raise SystemExit("entry must be 1-280 non-blank characters, got %d" % n)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out_dir.endswith(".txt"):
        path = out_dir
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
