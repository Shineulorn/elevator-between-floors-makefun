"""The elevator, stopped between floors, explains the button."""

from pathlib import Path

# Pressed again, connected to nothing, working as intended.
EXCUSE = (
    "Close-door button pressed again. I don't even connect "
    "that button to anything. It's therapy for you."
)
CAP = 160


def stop() -> None:
    assert 1 <= len(EXCUSE) <= CAP, len(EXCUSE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    stop()
