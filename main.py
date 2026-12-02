#!/usr/bin/env python3
"""Where the GPS Finally Gives Up - entry program.

Writes the winning one-liner to /output/entry.txt.
The line was picked by a two-stage proxy tournament (Groq round-robin,
then Z.ai GLM-4.7-Flash final) from 6 candidates.
"""
import os

ENTRY = "Your destination was demolished in 2019; I was too polite to mention it for 40 miles."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
