#!/usr/bin/env python3
"""One Word for Your Wi-Fi — the entry writes its single word.

The word is "Gaslight": Wi-Fi that shows full bars while nothing
loads, gaslighting you into doubting your own phone.
"""

import os

WORD = "Gaslight"

out_path = "/output/entry.txt"
os.makedirs(os.path.dirname(out_path), exist_ok=True)
with open(out_path, "w", encoding="utf-8", newline="") as f:
    f.write(WORD)
