"""The honest excuse for a missed deadline, in one line.

The confession is specific and small: the easy tenth polished three
times to feel productive, the hard part treated like a haunted house,
and a panic-finish at exactly the speed that was available all week.
Honest enough to be recognisable from your own working week, with the
twist saved for the end.
"""

import os
import sys

EXCUSE = (
    "Sorry it's late: I polished the easy 10% three times to feel "
    "productive, treated the hard part like a haunted house, then "
    "panic-finished it in two hours at exactly the speed I could "
    "have worked all week."
)


def main():
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
    sys.exit(0)
