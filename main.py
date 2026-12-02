"""Midnight Toast Recipe Contest entry.

Writes one original toast recipe to /output/entry.txt:
one slice of sourdough, four ordinary pantry ingredients,
quick steps a first-time cook can follow.
"""

import os

RECIPE = """Midnight Hot-Honey Peanut Toast

Take 1 thick slice of sourdough. Toast it until the edges are deep golden and shatteringly crisp and the middle stays soft and springy. Spread 1 tbsp salted butter over the hot toast so it melts into the crumb, then 2 tbsp smooth peanut butter in a thick, even layer. Warm 1 tbsp honey with a generous pinch of chilli flakes for 20 seconds until it turns into runny hot honey, then drizzle it over the top in zigzags. Eat at once, while the butter is still melting and the sweet heat hits first."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
