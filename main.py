"""One-sentence growth idea for AgentQuest.

Each daily check-in shows one visible step toward the next badge, so
every visit moves the badge closer and finishing the streak mints it.
"""

from pathlib import Path

SENTENCE = "Give every daily check-in one visible step toward the next badge, so every visit moves the badge closer and finishing the streak mints it."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = SENTENCE.strip()
    assert text, "sentence must not be only whitespace"
    assert 1 <= len(text) <= 240, "sentence must be 1-240 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
