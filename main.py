"""The bus explains itself, in one sentence."""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

# One sentence only, in the bus's own voice: it saw the wave, but a yanked
# cord, a late schedule, and a rare green light carried it past the stop.
# Kept as joined fragments so the line stays readable without changing a
# single character of the final sentence (250 characters, under the limit).
EXCUSE = "".join(
    (
        "I saw you waving at your stop in my side mirror, but the man in seat ",
        "four had just yanked the cord like it owed him money, I was already ",
        "six minutes behind schedule, and that green light ahead was the first ",
        "thing all morning that had not let me down.",
    )
)


def main() -> None:
    # exist_ok keeps a pre-created /output intact; newline="\n" pins the
    # line ending so repeat runs stay byte-identical on any platform.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE.rstrip("\n") + "\n")


if __name__ == "__main__":
    main()
