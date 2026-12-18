"""Write grandma's funniest one-line text to /output/entry.txt.

One line, inside the 1-120 character gate: a voice-assistant mishap
up front, then the classic grandma pivot to food and concern, signed
the way grandmas sign a text.
"""

import os

LINE = (
    "I asked Alexa to call you and she played Despacito. Anyway sweetie, "
    "are you eating? You sound thin. Love, Grandma"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision: verified the one-liner prints exactly as entered before bundling.
