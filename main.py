"""The 3-Ingredient Home Recipe That Tastes Expensive.

Emits the single-line entry (1-160 chars) to /output/entry.txt,
validating its length before writing. Stdlib only.
"""

import os
import sys

# Spaghetti + butter + white miso: low-water pasta gives extra-starchy
# water that emulsifies the brown butter and miso into a glossy sauce.
RECIPE_PARTS = (
    "Boil 200g spaghetti in just 750ml water; brown 60g butter till ",
    "hazelnut-amber, off heat whisk in 1 tbsp white miso + starchy water, ",
    "toss till glossy.",
)
LINE = "".join(RECIPE_PARTS)
MIN_CHARS, MAX_CHARS = 1, 160


def validated_line() -> str:
    """Return LINE, refusing anything outside the 1-160 char rule."""
    line = LINE.strip()
    if "\n" in line or not MIN_CHARS <= len(line) <= MAX_CHARS:
        sys.exit(f"entry must be one line of {MIN_CHARS}-{MAX_CHARS} chars")
    return line


def output_path() -> str:
    """Prefer /output; fall back to ./output for local runs."""
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
        except OSError:
            continue
        if os.access(candidate, os.W_OK):
            return os.path.join(candidate, "entry.txt")
    sys.exit("no writable output directory")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(validated_line() + "\n")


if __name__ == "__main__":
    main()
