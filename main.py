"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Prints exactly one sentence: the alarm clock's own excuse.
Also writes it to /output/entry.txt when that directory exists,
as the competition grader expects.
"""

import os

SENTENCE = (
    "I'm on strike because your phone gets tucked in beside you "
    "to charge all night, while I get unplugged for the vacuum "
    "cleaner and am still expected to scream you awake at 6:30 "
    "like nothing happened."
)


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
