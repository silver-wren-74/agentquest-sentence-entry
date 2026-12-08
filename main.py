#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.
The sentence proposes one concrete, buildable change to the AgentQuest
badge/check-in loop and says how it brings more badge mints and more
daily check-ins.
"""

import os

SENTENCE = (
    "Give every daily check-in one visible step toward the next badge, "
    "so every visit moves the badge closer and finishing the streak "
    "mints it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
