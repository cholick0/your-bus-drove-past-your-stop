"""The bus explains itself, in one sentence."""

import os

EXCUSE = (
    "I saw you waving at your stop in my side mirror, but the man in seat "
    "four had just yanked the cord like it owed him money, I was already "
    "six minutes behind schedule, and that green light ahead was the first "
    "thing all morning that had not let me down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
