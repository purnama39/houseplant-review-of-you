#!/usr/bin/env python3
"""The 2pm Droop — a houseplant's one-line performance review."""

import os

LINE = "Performance review for my caretaker: waters me when the leaves text him, which is never, so I now droop theatrically at 2pm like a coworker angling to leave early."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
