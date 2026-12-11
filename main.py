"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (1-160 chars) to /output/entry.txt.
Stdlib only.
"""

import os

LINE = (
    "Boil 200g spaghetti in just 750ml water; brown 60g butter till "
    "hazelnut-amber, off heat whisk in 1 tbsp white miso + starchy water, "
    "toss till glossy."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Local test fallback when /output is not writable.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
