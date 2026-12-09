#!/usr/bin/env python3
"""Writes one funny lazy one-liner to /output/entry.txt."""
import os

LINE = "I'm so lazy I hired my shadow to do the walking."

def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
