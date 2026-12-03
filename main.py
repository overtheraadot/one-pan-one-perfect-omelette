#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — classic French omelette entry.

Writes the complete recipe to entry.txt in $MAKEFUN_OUTPUT_DIR if set,
else /output if it exists, else ./out. Pure stdlib, deterministic, no I/O
outside the output directory.
"""

import os

RECIPE = (
    "Classic French Omelette\n"
    "Serves 1. You need: 3 large eggs, 1 tbsp (15g) unsalted butter, 1 tbsp chopped chives, 1/4 tsp fine salt, pinch of white pepper, 1 tbsp grated Gruyere (optional).\n"
    "1. Whisk eggs, salt and pepper 20 seconds until just blended, streaked not frothy.\n"
    "2. Melt butter in a nonstick pan over medium heat, 30 seconds, foaming not brown.\n"
    "3. Pour in eggs. Stir gently with a fork 20 seconds, then shake pan 10 seconds as soft curds form.\n"
    "4. At about 60 seconds total, when mostly set but still glossy, sprinkle chives and cheese, if using.\n"
    "5. Tilt pan, fold omelette in thirds, slide onto a warm plate seam down. Serve at once.\n"
    "Variations: (1) Herb Garden — use parsley, tarragon and chervil, 1 tsp each, instead of chives. (2) Gruyere & Mushroom — add 2 tbsp sauteed mushrooms with the cheese.\n"
    "Tips: (1) Keep medium heat — high heat makes rubber. (2) Stop while the top still looks wet; it finishes on the plate. (3) Cold butter, warm plate: it stays golden and soft.\n"
)


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return "./out"


def main():
    text = RECIPE
    # Gate (RULES.txt): /output/entry.txt must be UTF-8 text, 1-1000 chars,
    # not only whitespace. Assert before writing so a bad recipe never lands.
    assert text.strip(), "recipe must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"recipe must be 1-1000 chars, got {len(text)}"
    text.encode("utf-8")  # confirms UTF-8 encodability
    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
