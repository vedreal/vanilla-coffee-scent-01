#!/usr/bin/env python3
"""Write the luxury vanilla-coffee room scent recipe to /output/entry.txt."""
import os

ENTRY = """Velvet Espresso Simmer (room scent only)
750 ml water; 18 g whole coffee beans, lightly cracked; 1/2 vanilla pod, split and scraped; 2 tsp dark brown sugar; 1 tsp cocoa powder; 2 orange-peel strips, 5 cm, no white pith; 1 cinnamon stick (5 cm); 3 green cardamom pods, cracked; pinch of salt.
Put all in a small pan, lid ajar. Hold at a bare simmer, 75-85C, never boiling, 25 minutes; top up with hot water to keep the level. If coffee turns bitter, drop the heat; if vanilla fades, add the pod's other half.
Cracked, not ground, beans keep coffee deep but soft, so neither note wins: first orange and cardamom, then vanilla and cafe crema, cocoa and caramel underneath, like a quiet luxury hotel cafe. Discard after use; do not apply to skin."""


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
