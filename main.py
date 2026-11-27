"""A quiet thank-you on the long way home.

A passenger is reading aloud in the back of a taxi, and the driver
takes the longer route on purpose so the chapter can be finished.
The heater hums, the radio goes down, and at the lights the driver
says the thing out loud: nobody ever reads to him. The detour is
not a delay at all -- it is exactly long enough, and the gratitude
runs both ways between the reader and the man at the wheel. He
chooses the long way round because the story matters more than the
fare, and the thank-you spoken aloud at the second set of lights
is the whole point of the ride.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

TEXT = (
    "Your taxi driver takes the long way home so you can finish the chapter. "
    "The heater hums, the streets empty out, and he turns the radio down "
    "without being asked. \"Thank you for reading it out loud,\" he says at "
    "the second set of lights. \"Nobody ever reads to me.\" He takes the "
    "next turn slow, past the park where the swings hang still, and the "
    "long way round is exactly long enough."
)


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
