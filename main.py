"""One Packet, One Genius Upgrade - make.fun entry (participation 712).

The single upgrade: treat the packet like cacio e pepe. Finely grated
Parmesan, loosened with splashes of the hot seasoned broth, melts into a
glossy sauce that clings to the noodles instead of pooling as thin soup.
Writes one sentence of at most 180 characters to /output/entry.txt.
"""

import os

SENTENCE = (
    "Toss the drained noodles with a snowfall of finely grated Parmesan "
    "and cracked pepper, loosening with hot broth until glossy, salty "
    "and pepper-warm, clinging like cacio e pepe."
)


def validate(sentence: str) -> str:
    """Enforce the gate: one English sentence, 1-180 characters."""
    text = sentence.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"sentence is {len(text)} characters, limit is 180")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    entry = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"wrote {len(entry)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
