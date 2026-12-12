#!/usr/bin/env python3
"""BTC Tomorrow round 3: record weekly-loss streak meets the BOJ Tankan.

Facts checked 2026-12-12:
- BTC has closed lower nine straight weeks; a Sunday Dec 13 close below
  $46,492 sets a record 10th straight weekly loss (CoinDesk via CryptoNews).
- Bank of Japan release schedule: December Tankan summary Dec 14 08:50 JST,
  which is Dec 13 23:50 UTC, ten minutes before Sunday's weekly close.
"""

import os

LINE = (
    "BTC closes at $46,150 tomorrow, under the $46,492 line for a record "
    "10th straight weekly loss, as the BOJ Tankan hits 10 minutes before "
    "Sunday's weekly close."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry gate is 1-160 chars, got {len(LINE)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
