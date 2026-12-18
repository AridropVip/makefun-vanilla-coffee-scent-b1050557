import os

RECIPE = """VELVET ESPRESSO SIMMER (room scent only)
In a small saucepan: 500 ml water, 2 tbsp whole coffee beans, lightly cracked, 2 tsp vanilla sugar, 1 tsp cocoa powder, 2 wide strips orange peel, 1 cinnamon stick, 2 crushed cardamom pods, 1 pinch salt.
1. Toast the beans dry in the pan 60 seconds, shaking, until glossy and fragrant, not smoking.
2. Add everything else. Bring just to a simmer, then lowest heat, lid ajar, 20 minutes. Top up with 100 ml water if it drops by a third.
3. Strain into a heatproof bowl where air drifts through the room. Re-warm once next day; discard after 48 hours.
Scent: warm espresso in vanilla cream, dark cocoa beneath, bright orange-cardamom on top. Room only, never on skin; no flammable solvents, never leave unattended."""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
