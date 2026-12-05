#!/usr/bin/env python3
"""Write the 4 December 2026 world-news image to /output/entry.png.

Entry for the make.fun bounty "Sum up 4 December's world news in one
image". The image is stored in this repository as base64 text
(news-2026-12-04.jpg.b64) so the entry stays plain text; this program
decodes it and writes it out. Deterministic and network-free: every run
writes the exact same bytes.
"""

import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "news-2026-12-04.jpg.b64")
OUTPUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")


def main():
    with open(SOURCE, "r", encoding="ascii") as f:
        data = base64.b64decode("".join(f.read().split()))
    out_dir = os.path.dirname(OUTPUT)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
