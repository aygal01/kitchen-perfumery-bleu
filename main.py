import os

ENTRY = """Blue Kitchen Perfume, 30 g (inspired-by, not the original)
Top: lemon oil 0.8 g, mint oil 0.3 g.
Heart: grapefruit oil 0.7 g, ginger oil 0.5 g.
Base: cedarwood oil 0.9 g, sandalwood oil 0.6 g, incense oil 0.3 g.
Carrier: perfumer's alcohol 25.9 g. Total: 30.0 g.
Mix: On a 0.1 g scale, weigh base oils into a clean glass bottle, add
heart oils, then top oils. Pour in alcohol, cap, shake 30 seconds.
Macerate: Keep sealed in a cool, dark cupboard 14 days, shaking daily
the first week. Rest 2 days; if cloudy, filter into a spray bottle.
Safety: Patch test first - dab a drop of the diluted blend on your
inner elbow, wait 24 hours, and skip it if skin reddens or itches.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
