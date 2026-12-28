"""One-sentence excuse: an umbrella folded inside-out, worn as a satellite dish."""

import os


ENTRY = "My umbrella folded inside-out at the bus stop, so I wore it as a satellite dish and received only rain."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()