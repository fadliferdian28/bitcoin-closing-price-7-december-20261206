"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one text to <output>/entry.txt: one exact BTC price in USD for the
Binance BTC/USDT daily close on 7 December 2026, plus one sentence of
concrete reasoning naming the level behind that number.

Stdlib only. Reads MAKEFUN_OUTPUT_DIR (default /output) and writes the
entry file directly to that path — no temp files, no staging, and the
output directory itself is never removed.
"""

import os

ENTRY_TEXT = (
    "BTC closes 7 December at $42,000: the $41,334 two-day low holds as "
    "the flush from $53,677 exhausts and sellers run out of coins to dump."
)

# Market read behind the call (fresh CoinGecko, ~04:37 WIB Sun 06 Dec 2026):
# BTC $43,806, -9.0% in 24h, two-day range $41,334-$53,677. The call sits
# just above the two-day low: after a vertical flush with no bounce yet,
# the low is the level the close is most likely to rest on, not a fresh
# breakdown to $40,000 and not a bounce back to $45,000 — both need a
# catalyst the tape has not shown.


def entry_destination() -> str:
    """Resolve the output directory and return the entry file path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    dest = entry_destination()
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)
    print("chars:", len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
