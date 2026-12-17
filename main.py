#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe - make.fun bounty entry.

Craft choices:
- A stovetop simmer pot, not a spray: water is the only carrier, so there
  are no flammable solvents and nothing is meant for skin.
- Balance is engineered, not hoped for: whole beans (half lightly crushed)
  release coffee slowly, while a split vanilla pod infuses at the same
  pace, so neither note shouts. Toasting the beans first deepens them
  without bitterness from ground coffee.
- Small original lifts from an ordinary kitchen: cocoa for depth, dark
  brown sugar for caramel roundness, orange peel and one cardamom pod for
  a bright top note, and a pinch of salt to make the vanilla read sweeter.
- Every quantity, time and refresh step is exact enough to reproduce,
  and the safety line keeps it room-only.
"""

import os

ENTRY = """Vanilla-Coffee Hearth Simmer

Toast 30 g whole coffee beans in a dry pan 2 min until glossy; lightly crush half. Put in a small pot with 500 ml water, 1 split vanilla pod (or 2 tsp extract, added later), 1 tsp cocoa, 2 tsp dark brown sugar, 1 orange-peel strip (5 cm), 1 crushed cardamom pod and 1 g sea salt. Simmer uncovered on lowest heat (barely steaming, ~85°C), never boil, 20-30 min; top up with 100 ml hot water as needed. Stir extract in off heat, if using. Strain into a warm bowl, or keep simmering. Refresh next day with 250 ml water, 10 min gentle heat; discard after 2 uses.

Scent: velvet vanilla over toasted espresso, cocoa depth, faint orange-cardamom lift — a quiet luxury café at dusk. Room only; never on skin or ingest; keep from children, pets, flames."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry must be 1-800 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
