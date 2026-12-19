import os

LINES = [
    "Midnight Chickpea-Coconut Curry, Lemon Couscous",
    "Serves 1 hungry · 15 min · one pan + one bowl",
    "Core ratio: 2 tsp curry powder : 1 tbsp tomato paste : 200 ml coconut milk.",
    "Need: 1 tbsp oil; 400 g chickpeas, drained; 200 ml coconut milk; 80 g frozen peas; 1/2 tsp each garlic powder, chilli flakes, fine salt; 75 g couscous; 95 ml boiling water; 1 tbsp lemon juice (or 2 tsp vinegar).",
    "1. Couscous + boiling water + pinch of salt in a bowl; cover 5 min. (75:95 = separate grains, not porridge.)",
    "2. Medium heat: oil, curry powder, tomato paste, garlic, chilli; fry 30 sec until brick-red. Blooming is the flavour.",
    "3. Chickpeas + coconut milk in; simmer 6 min. Mash 1/4 of chickpeas against the pan: sauce thickens, no flour/cream.",
    "4. Peas + rest of salt; 2 min more. Off heat, stir in lemon.",
    "5. Fork-fluff couscous, spoon curry over.",
    "Pro tip: flat? Add acid before salt. 1 tsp more lemon lifts coconut fat faster than seasoning; never boil after lemon.",
]
ENTRY = "\n".join(LINES) + "\n"
assert 600 <= len(ENTRY.rstrip("\n")) <= 950  # card target; gate cap is 1000


def main():
    out_dir = (
        os.environ.get("ENTRY_OUT")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
