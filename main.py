"""One-sentence entry: an umbrella folded inside-out, enrolled itself in the PTA and became treasurer."""

import os


ENTRY = "At 6:40 by the school gate, my umbrella inverted and enrolled itself in the PTA; now it's treasurer and I'm banned from pickup."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()