"""Entry program: writes the judged candle recipe to /output/entry.txt."""
from pathlib import Path

ENTRY = """Inspired-by Mahogany Teakwood candle (one 220 g jar): soy wax 190 g; fragrance blend 19 g (10% load): mahogany-type wood accord 7 g, black teakwood accord 5 g, dark oak accord 4 g, frosted lavender 3 g; cotton wick for a 7-8 cm jar, about 1.5 g.
1. Fix the wick in the centre of the jar.
2. Melt wax to 75 C in a double boiler; remove from heat.
3. At 65 C stir in the fragrance blend for 2 minutes.
4. Pour slowly at 55-60 C; keep the wick centred with a clip.
5. Cool undisturbed 24 hours, trim wick to 5 mm, cure 7 days before first burn.
Safety: burn on a heatproof surface, never leave unattended, and stop with 1 cm wax left."""


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
