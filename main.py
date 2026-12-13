#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry."""
import os

LINE = (
    "At 3 a.m. I lit you eating the last foil-wrapped meatloaf slice, "
    "calling it 'evening it out,' then rehearsing how your brother "
    "stole it at breakfast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
