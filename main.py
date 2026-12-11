#!/usr/bin/env python3
"""Write the dying laptop's one line to /output/entry.txt.

Revision pass against the judge's order: draft 1 ("Tell my charger I
loved her...") was a sentimental farewell the whole field will write,
with no demand on the owner and a soft punchline. The final line
keeps the deathbed frame but gives the laptop a sarcastic, bargaining
voice: a concrete 2 a.m. detail only this machine would know, a
second person who must act now (plug me in), and a consequence that
lands in the last five words. 84 characters, inside the 120 gate.
"""

import os

LINE = (
    "Plug me in and I'll forget your 2 a.m. searches. "
    "Let me die and I take them with me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
