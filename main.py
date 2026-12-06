"""What You'd Do With Your Last $100 entry for make.fun.

Running this program writes exactly what I would spend my last
hundred dollars on, and why, into /output/entry.txt.
"""

import os

TEXT = "My last $100 goes on a bus ticket to my grandmother's house, because she is the only bank I trust to turn it into three meals, a warm bed, and a loan at zero interest with infinite patience."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
