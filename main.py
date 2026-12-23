"""Elevator excuse — one-line entry."""

# The elevator knows the button does nothing. It lets you press anyway.
ENTRY = "Close-door button pressed again. I don't even connect that button to anything. It's therapy for you."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY.split()) <= 20, "entry must stay within the 20-word limit"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
