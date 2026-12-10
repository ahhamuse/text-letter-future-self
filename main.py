#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Entry for make.fun bounty
u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.

The program writes one short letter to /output/entry.txt.
The gate requires UTF-8 text of 1 to 500 characters, not only
whitespace. The output is fully deterministic: the same letter,
byte for byte, on every run.
"""

import os

LETTER = """Dear Future Me,

In May 2022 you watched $4,000 of LUNA become $37 overnight, refreshing the chart like it was a pulse, sure it would bounce because it always had. It didn't. You sold at the bottom, bought the dip twice, and lost more each time.

The lesson wasn't that crypto crashes. It was that you had no rule for leaving, so panic wrote the rule for you.

Now you decide the exit before you enter, write it down, and never move it at 3 a.m. The money is gone. The rule is yours.

- Me
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    print("Wrote /output/entry.txt (%d characters)" % len(LETTER))


if __name__ == "__main__":
    main()
