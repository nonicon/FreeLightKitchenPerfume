"""Free Light Kitchen Perfume: an original kitchen recipe inspired by Libre.

Writes one short beginner recipe to /output/entry.txt. The output
directory may be overridden with OUTPUT_DIR for local testing.
"""

import os

ENTRY = """Free Light — a kitchen perfume inspired by Libre (one 30 g bottle)

Tare the bottle on a 0.01 g scale; use cosmetic-grade oils and add:
Top: lavender 0.60 g, mandarin 0.60 g, petitgrain 0.30 g, blackcurrant 0.20 g.
Heart: orange blossom 0.70 g, jasmine 0.50 g, lavender 0.40 g.
Base: vanilla 0.60 g, cedar 0.50 g, musk 0.40 g, ambergris accord 0.10 g.
Perfumer's alcohol: 25.10 g. Total: 30.00 g.

Mix: add base, heart, then top oils; pour in the alcohol, cap, and shake 30 seconds.
Macerate: rest capped in a dark cupboard 3 weeks, shaking gently once a day for the first week, then leave undisturbed 2 days before first use.
Patch test: dab a drop inside your elbow and wait 24 hours; do not wear it if redness or itching appears.
"""


def main() -> None:
    """Write the recipe, cleaning only the output directory's contents."""
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
