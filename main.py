from pathlib import Path

ENTRY = (
    "Sizzle one egg for breakfast in a spoonful of garlicky chili crisp "
    "until the edges turn golden, lacy, and crunchy while the yolk stays "
    "jammy, then spoon up each drop of spicy oil."
)

def main() -> None:
    output = Path(__file__).parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
