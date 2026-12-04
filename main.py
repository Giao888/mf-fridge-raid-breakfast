"""A $5 student fridge-raid breakfast recipe — a make.fun entry.

Writes the recipe to entry.txt.
"""
import os

TEXT = 'The 10-Minute Fridge-Raid Power Scramble\nIngredients (1 serving): 3 eggs; 150g Greek yogurt; 40g oats; 1 slice bread; 80g frozen peas; pinch of salt, pepper and chili flakes.\nSteps: 1) Toast the bread. 2) Microwave the peas for 2 minutes. 3) Whisk the eggs with salt; scramble in a non-stick pan over medium heat for 3-4 minutes, folding the peas in at the end. 4) Stir the oats into the yogurt. 5) Pile the eggs on the toast, serve the yogurt-oats alongside, chili on top.\nProtein: about 31g per serving.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
