#!/usr/bin/env python3
"""Entry program for make.fun: writes exactly one text to /output/entry.txt.

Runs with the Python 3.13 runtime, standard library only, no network.
The output path defaults to /output/entry.txt (the harness path) and can be
overridden with the OUTPUT_PATH environment variable for local testing.
"""
import os

# The entry itself: one original office joke in a single sentence. The humour
# comes from the meeting's own name — a "quick sync" that lasts two hours and
# synchronises nothing except everyone's regret — so the setup and the
# punchline are the same corporate promise, turned against itself.
ENTRY_TEXT = "Our manager calls the weekly meeting a quick sync, which is why it lasts two hours and syncs nothing except everyone's regret."

def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
