"""Writes this bounty's one-line late excuse to /output/entry.txt."""

import os

EXCUSE = "Sorry I'm late, I timed it perfectly and then the elevator disagreed with me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE + "\n")
