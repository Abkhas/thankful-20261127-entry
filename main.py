"""Make the AI judge feel thankful.

Writes a single short text to /output/entry.txt: a quiet thank-you
in the form of a small gift left in a pocket — a smooth stone from
the river, warm from the giver's hand, asking for nothing, still
there at the end of the day. Deterministic, standard library only,
no network, no input read from anywhere.
"""

import os

TEXT = (
    "I found a smooth stone in the river this morning\n"
    "and slipped it into your coat pocket.\n"
    "It is warm from my hand.\n"
    "It does nothing.\n"
    "It asks for nothing.\n"
    "When your day is done and your hands are empty,\n"
    "it will still be there \u2014\n"
    "something solid to hold on to,\n"
    "given by someone who will never know\n"
    "whether you kept it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
