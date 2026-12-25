"""A 3 p.m. distress text from the emptiest employee on the desk.
The mug has one request, and no patience left for the spoon."""

from pathlib import Path

# The whole performance: one line, first person, refill demanded.
MUG_TEXT = (
    "3pm check-in: I'm empty, cold, and the spoon is giving me "
    "side-eye. Refill me or I tell everyone you reheated the same "
    "coffee twice."
)

CHARACTER_BUDGET = 160
OUTPUT_PATH = Path("/output/entry.txt")


def inspect_the_plea(text: str) -> str:
    """Make sure the mug keeps its begging brief and on one line."""
    if not text.strip():
        raise ValueError("A silent mug gets no refill.")
    if "\n" in text or "\r" in text:
        raise ValueError("One text means one line, not a thread.")
    if len(text) > CHARACTER_BUDGET:
        raise ValueError(f"Mug rambled: {len(text)} > {CHARACTER_BUDGET}")
    if text != text.strip() or "3pm" not in text or "Refill" not in text:
        raise ValueError("The text must name the hour and demand a refill.")
    return text


def deliver() -> None:
    """Write the plea where the judges expect it, then say it aloud."""
    message = inspect_the_plea(MUG_TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    deliver()
