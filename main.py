#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe to /output/entry.txt:
one pound each of flour, butter, sugar, eggs and very ripe bananas,
amounts in pounds and grams, mixing and baking steps with times and
temperatures, two variation ideas and three fail-proof tips.
Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "ONE-POUND BANANA CAKE: 1 lb (454 g) each self-raising flour, soft butter, "
    "caster sugar, eggs (about 8), very ripe bananas. Heat oven to 180C (160C fan); "
    "grease and line a 23 cm round tin. Beat butter and sugar until pale and fluffy, "
    "about 4 minutes. Beat in eggs one at a time, then fold in mashed bananas. "
    "Fold in flour gently until just combined. Spoon into tin; bake 50-55 minutes "
    "until golden and a skewer comes out clean. Cool 10 minutes in tin, then on a "
    "rack. The crumb is soft, buttery and golden, smelling of caramelised banana. "
    "VARIATIONS: fold in 100 g dark chocolate chips; or add 1 tsp cinnamon "
    "and a handful of chopped walnuts. TIPS: use bananas black-spotted and soft, "
    "that is where the flavour lives; do not overmix once the flour is in, or the "
    "crumb turns tough; bake low and slow so the centre rises evenly instead of "
    "doming and cracking, and check at 50 minutes, a skewer should come out with "
    "just a few moist crumbs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
