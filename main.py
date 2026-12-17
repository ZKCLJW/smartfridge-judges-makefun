"""Write the smart fridge's 2 a.m. family group-chat message."""

import os
from pathlib import Path

MESSAGE = (
    "Family update: fourth 2 a.m. door opening tonight — the leftover "
    "cheesecake has officially requested witness protection."
)


def emit() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    emit()
