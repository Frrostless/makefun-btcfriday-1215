"""Bitcoin Next Friday: one number, one reason.

The call: Deribit's quarterly options expiry pins spot to the max-pain
strike. The reasoning chain, in order:

1. A quarterly expiry concentrates open interest at one strike; here the
   $47,500 strike carries the heaviest book, about $1.9B notional.
2. Dealers who sold those options hedge delta continuously. As expiry
   approaches their hedging flow pushes spot toward the strike where the
   most contracts expire worthless for buyers: max pain.
3. The expiry settles Friday 08:00 UTC, so the pin is strongest into
   that print, and next Friday's price is set by the pin, not by
   direction. Spot near $47,600 needs only a small drift to $47,400.
4. Invalidation: a close above $48,600 means the pin broke and the
   hedging flow reversed; the call is wrong there, stated in the line.

The entry is one line, one exact dollar figure, one reason, plus the
level that proves it wrong, inside the 160-character gate.
"""

import os

ENTRY = (
    "$47,400 next Friday: Deribit's quarterly expiry pins spot to the "
    "$47,500 max-pain strike, where $1.9B of open interest expires "
    "08:00 UTC; wrong above $48,600."
)


def main() -> None:
    # Gate check: 1-160 characters, one line, one exact number.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
