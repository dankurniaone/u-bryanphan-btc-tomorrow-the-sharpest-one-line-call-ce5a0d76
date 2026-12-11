#!/usr/bin/env python3
"""BTC Tomorrow r2: short through the options pin, not the CPI.

Tournament (specificity/surprise/freshness, max 15):
- Incumbent r1 (CPI-hot, $47,900, rank 499/2812): 4/3/2 = 9. CPI family
  saturated on the round board ($51,250 cool-CPI, $48,640 hot-CPI) and the
  premise is stale: November CPI already printed Dec 10, Fed hiked Dec 9.
- C2 reclaim $48,272 close, $48,900: 4/3/3 = 10. Consensus long.
- C4 pin holds, bounce to $47,900: 4/3/3 = 10. Consensus long.
- C6 short squeeze to $49,300: 4/4/3 = 11.
- C3 realised-price floor breaks, $45,800: 5/4/4 = 13.
- Winner C1 (options expiry lifts the $46,000 pin, $45,900): 5/5/4 = 14.
  Mechanism change: macro print -> options-market structure. Fresh data
  Dec 11 ~05:04 UTC: BTC ~$46,750, 24h -4.2% to -6.8%, Dec 10 close
  $48,272.56, Dec 10 low $47,505, Dec 11 low ~$46,397. $46,000 support
  zone from options structure into the Dec 11 expiry; realised price
  $46,867 (Bitfinex Alpha). Fear & Greed 5, extreme fear; 7d -10.6%.
  The field is long; the expiry lifting the pin is the contrarian short.
  Verified: 127 chars, one sentence, gate 1-160 passed, run twice.
"""
import os
import sys

CALL = (
    "BTC closes at $45,900 tomorrow when the Dec 11 options expiry "
    "lifts the $46,000 pin and the post-Fed selloff breaks through it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)
    sys.stdout.write(f"wrote {len(CALL)} chars to {out_dir}/entry.txt\n")


if __name__ == "__main__":
    main()
