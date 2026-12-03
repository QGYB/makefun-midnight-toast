"""The Midnight Toast Recipe Contest entry: writes one toast recipe to the output file."""
import os

RECIPE = """Hot Honey Brown-Butter Toast
One thick slice of sourdough. Four pantry ingredients: 1 tbsp butter, 1 tbsp honey, a pinch of chilli flakes, a pinch of salt.
1. Melt the butter in a frying pan over medium heat until it foams and smells of toasted nuts, about 1 minute.
2. Fry the sourdough in it, 2 minutes a side, until deep gold and crackling. Lift it onto a plate.
3. Off the heat, stir the honey and chilli flakes into the pan; they bubble into a glossy amber glaze in 10 seconds.
4. Pour it over the toast and finish with the salt. Shattering crust, nutty butter, sweet heat that builds.
"""


def main() -> None:
    path = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
