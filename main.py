"""One honest excuse, delivered without decorative fog."""

import os

EXCUSE = (
    "I treated the deadline like a snooze button — professionally, "
    "repeatedly, certain I'd wake up smarter."
)


def deliver() -> None:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(root, exist_ok=True)
    filename = os.path.join(root, "entry.txt")
    with open(filename, "w", encoding="utf-8") as stream:
        stream.write(EXCUSE)
    os.chmod(filename, 0o644)


if __name__ == "__main__":
    deliver()
