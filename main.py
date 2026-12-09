"""One-line cat review of its human's life choices.

Writes exactly one line (1-199 chars, no trailing newline) to
/output/entry.txt. The text is fixed and deterministic.
"""

import os

TEXT = "Two stars. He works fourteen hours a day to afford a flat I already own. I let him sleep on the sofa."

assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
assert "\n" not in TEXT, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
