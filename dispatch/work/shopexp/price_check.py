"""price_check.py - stdlib. Recomputes the fee table in first-listings-draft.md.
Fees as the draft states them (not re-read here):
  Fourthwall physical item: 0% platform + card 2.9% + $0.30 on item + shipping
  Etsy US: $0.20 listing + 6.5% transaction on item + shipping + 3% + $0.25 processing on item + shipping
Postage is passed through at the stated estimate. Sales tax left out (both platforms collect it).
Run: python3 -I price_check.py   (prints one line per item; compare to the draft table)
"""
from decimal import Decimal as D, ROUND_HALF_UP

ITEMS = [  # id, price, shipping estimate, blank cost or None
    ("mug-7", "24.00", "10.00", "3.42"),
    ("mug-17", "24.00", "10.00", "3.42"),
    ("glass-8", "22.00", "10.00", None),
    ("sticker-7", "4.00", "1.50", None),
    ("sticker-17", "4.00", "1.50", None),
    ("sticker-11", "4.00", "1.50", None),
    ("sticker-15", "4.00", "1.50", None),
]
C = D("0.01")


def fees(price, ship):
    total = price + ship
    fw = (D("0.029") * total + D("0.30")).quantize(C, ROUND_HALF_UP)
    etsy = (D("0.20") + D("0.065") * total + D("0.03") * total + D("0.25")).quantize(C, ROUND_HALF_UP)
    return fw, etsy


for item, p, s, blank in ITEMS:
    price, ship = D(p), D(s)
    fw, etsy = fees(price, ship)
    after = "" if blank is None else f" | FW minus blank {price - fw - D(blank)} | Etsy minus blank {price - etsy - D(blank)}"
    print(f"{item} | price {price} | ship {ship} | FW fee {fw} keep {price - fw} | Etsy fee {etsy} keep {price - etsy}{after}")
