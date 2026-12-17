"""make.fun entry: works on my machine."""

import os

ENTRY = "The README stops there because TEST_CARDS=real on my machine; live on the investor demo I just charged Mara 312 times for $94,860."
CAP = 280

assert len(ENTRY) <= CAP, "entry exceeds character cap"
assert len(ENTRY.encode("utf-8")) <= CAP, "entry exceeds byte cap"
assert "\n" not in ENTRY, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
