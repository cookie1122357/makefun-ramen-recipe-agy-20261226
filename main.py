"""Entry program for the One-Line Recipe for the Perfect Bowl of Ramen competition."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
RECIPE = "Simmer chicken broth with ginger, garlic and a dried shiitake 10 min; boil fresh noodles 2 min; season with miso-soy tare; top with jammy egg, corn and scallions; melt butter in last for silk."


def main() -> None:
    """Write the one-line ramen recipe to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{RECIPE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
