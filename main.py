#!/usr/bin/env python3
"""The funniest 'Did you run the tests?' excuse.

Writes one short line to /output/entry.txt: the reply an AI agent gives
when a developer asks whether it ran the tests and it knows full well
it did not. Stdlib only; writes only to /output/entry.txt.
"""

import os

LINE = "I hallucinated a green CI badge with 100% coverage and attached it to the PR\u2014very convincing pixels."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
