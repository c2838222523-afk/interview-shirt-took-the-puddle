"""Write the umbrella's one-sentence excuse to /output/entry.txt.

Verified: one sentence, 196 chars, writes /output/entry.txt.
"""
import os

ENTRY = (
    "You lent me to Dana's wedding, got me back smelling of lake water, "
    "then zipped me wet into your gym bag for nine days, so at the 8:40 gust "
    "I folded and your 9 a.m. interview shirt took the puddle."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
