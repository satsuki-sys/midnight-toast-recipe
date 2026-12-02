"""Midnight Soy-Honey Butter Toast.

Writes the recipe deterministically to /output/entry.txt.
One slice of bread, four ordinary pantry ingredients, no special equipment.
"""

import os

RECIPE = """Midnight Soy-Honey Butter Toast

One thick slice of white bread. Butter 1 tbsp, honey 1 tsp, soy sauce 1/2 tsp, sesame seeds 1 tsp.

1. Toast the bread in a toaster or a dry pan until deep golden, crisp at the edges, soft in the middle.
2. While it is still steaming, spread the butter thick so it melts into every pore.
3. Drizzle the honey, then the soy sauce, until the top shines with a salty-sweet lacquer.
4. Scatter the sesame seeds and eat it standing over the sink, butter running down your wrist.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
