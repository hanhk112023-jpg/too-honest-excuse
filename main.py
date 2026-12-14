"""The honest excuse for a missed deadline, in one line.

Too honest to be safe: cosmetic file-renaming to feel in control,
lightning-fast Slack replies to look busy, the hard part avoided
like eye contact, then a 90-minute panic-finish that proves the
bottleneck was never the work. It was the worker.
"""

import os
import sys

EXCUSE = (
    "Sorry it's late: I renamed files final_v2_REAL to feel in "
    "control, answered Slack in 8 seconds all week to perform "
    "busyness, avoided the hard part like eye contact, then "
    "finished it in 90 panic-minutes — so, professionally "
    "speaking, the bottleneck was me."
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
