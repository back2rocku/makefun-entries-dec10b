"""Donut Duel entry: golden yeast rings under a vanilla glaze cap."""

# A compact, beginner-clear fry-day formula for twelve pillowy rings.

glaze_drizzle_card = (
    "Golden Yeast Donuts (makes 12). Dough: 500g bread flour, 250ml warm milk (40°C), "
    "7g instant yeast, 50g sugar, 5g fine salt, 1 egg, 60g soft butter. "
    "1) Whisk milk, yeast, sugar; rest 5 min until foamy. "
    "2) Add flour, salt, egg; knead 8 min, then knead in butter 2 min more until smooth and elastic. "
    "3) Cover, rise 60 min until doubled. "
    "4) Roll 1.5cm thick, cut 8cm rounds with 3cm holes; rise 30 min until puffy. "
    "5) Fry in 175°C oil 60-90 sec per side until deep golden; press lightly - it should spring back, not stay dented; drain on rack 2 min. "
    "Glaze: whisk 200g icing sugar, 3-4 tbsp milk, 1 tsp vanilla; dip warm donuts, set 10 min."
)


def serve_ring_batch() -> str:
    """Return the duel-ready recipe text for the output file."""
    return glaze_drizzle_card


def main() -> None:
    recipe_payload = serve_ring_batch()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(recipe_payload)
    except OSError:
        import os

        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(recipe_payload)
    print(recipe_payload)


if __name__ == "__main__":
    main()
