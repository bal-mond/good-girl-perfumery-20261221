import os

TEXT = """Good Girl, Inspired: A Kitchen Perfumery Recipe (30g, ~19%)

Fragrance oils/extracts; 0.01g scale, glass beaker, amber spray bottle.
Almond oil 0.7g; coffee extract 0.8g; tuberose oil 1.2g; jasmine sambac oil 1.1g; tonka bean oil 0.7g; cacao oil 0.6g; vanilla oil 0.5g; perfumer's alcohol 24.4g. Fragrance 5.6g.

1. Base first: tonka, vanilla, almond in beaker; swirl.
2. Stir in cacao and coffee (warm dark middle), then tuberose and jasmine sambac (bright floral heart). Rest 30 min.
3. Add alcohol slowly, stir until clear. Funnel into bottle, cap.
4. Macerate dark/cool 2-4 weeks; shake gently daily week 1, then weekly. Longer curing smooths coffee/florals.
5. If cloudy, chill 24h, coffee-filter, rebottle; label/date.

Safety: patch-test inner elbow, wait 24h; stop if red/itchy. Avoid eyes, broken skin. Flammable: keep from flame/heat, children, pets. External use only.
Sweet almond, coffee-cacao warmth, luminous tuberose-jasmine, cozy tonka-vanilla drydown.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
