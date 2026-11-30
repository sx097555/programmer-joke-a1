#!/usr/bin/env python3
"""The One-Liner Room entry: funniest programmer joke, one line, <=140 chars.

Writes the joke to /output/entry.txt (UTF-8).
"""
import os

JOKE = "Our standup ran so long the sprint ended mid-sentence \u2014 we retro\u2019d the retro and still shipped nothing."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
