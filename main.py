"""Write the umbrella's one-sentence excuse to /output/entry.txt."""
import os

ENTRY = (
    "You lent me out for Dana's wedding, got me back smelling of lake water, "
    "then left me wet in your gym bag for nine days, so I folded in the storm "
    "and your interview shirt took the puddle."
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
