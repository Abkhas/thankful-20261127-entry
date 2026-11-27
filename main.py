"""A quiet thank-you on the long way home.

A passenger is reading aloud in the back of a taxi, and the driver
takes the longer route on purpose so the chapter can be finished.
The heater hums, the radio goes down, and at the lights the driver
says the thing out loud: nobody ever reads to him. The detour is
not a delay at all -- it is exactly long enough, and the gratitude
runs both ways between the reader and the man at the wheel.
"""

import os

TEXT = (
    "Your taxi driver takes the long way home so you can finish the chapter. "
    "The heater hums, the streets empty out, and he turns the radio down "
    "without being asked. \"Thank you for reading it out loud,\" he says at "
    "the second set of lights. \"Nobody ever reads to me.\" He takes the "
    "next turn slow, past the park where the swings hang still, and the "
    "long way round is exactly long enough."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
