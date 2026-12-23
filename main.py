"""An empty mug sends a 3 PM text it has been drafting since morning.

The mug keeps receipts: hours of neglect, one act of betrayal
involving water, and a threat it fully intends to carry out.
"""

import os

HOUR_OF_DESPERATION = "3 PM"
TEXT_LIMIT = 160


def draft_text() -> str:
    """The mug's message, typed with whatever thumbs mugs have."""
    return (
        f"hey. it's your mug. {HOUR_OF_DESPERATION}, empty since morning, "
        "watching you drink water like a traitor. refill me or I tell "
        "the kettle everything."
    )


def send(text: str) -> None:
    if len(text) > TEXT_LIMIT:
        raise ValueError("mug text is too long to send")
    if "\n" in text or not text.endswith("."):
        raise ValueError("one text, one line, properly punctuated")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as outbox:
        outbox.write(text + "\n")
    print(text)


if __name__ == "__main__":
    send(draft_text())
