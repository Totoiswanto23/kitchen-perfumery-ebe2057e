#!/usr/bin/env python3
"""Write a short inspired-by J'adore kitchen perfume recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = """Golden Pear at the Kitchen Table
Original inspired-by J'adore blend, one 10 ml spray. Use cosmetic fragrance oils unless marked EO (essential oil).
Base (drops): musk 3, vanilla 2, cedarwood EO 1, blackberry 1.
Heart (drops): jasmine 3, lily-of-the-valley 2, tuberose 2, freesia 1, rose 1, orchid 1, plum 1, violet 1.
Top (drops): pear 3, melon 1, magnolia 1, peach 2, mandarin EO 2, bergamot EO 2.
Carrier: perfumer's alcohol 8.5 ml.
Mix: Put the base in a 10 ml spray bottle and swirl, then add the heart and swirl again. Add the top, pour in the alcohol, cap and shake 20 seconds.
Macerate in a dark cupboard 10-14 days, shaking daily; settle 24 hours before wearing. Ripe pear and peach glow over golden jasmine, softened by vanilla-musk and cedar.
Patch test inside your elbow for 24 hours; skip it if itching or redness appears. Keep from eyes, broken skin and flames.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 900, len(text)
    assert text.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
