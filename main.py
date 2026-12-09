"""One Instant Noodle Pack, One Genius Upgrade.

Writes one mouth-watering sentence describing the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only.
"""

import os

ENTRY = (
    "Swirl one spoonful of peanut butter into the steaming broth until it "
    "turns silky, nutty and golden, coating every noodle in a rich, "
    "restaurant-style satay soup."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
