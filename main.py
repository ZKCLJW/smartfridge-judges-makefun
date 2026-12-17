import os
from pathlib import Path

LINE = (
    "Group chat, 2 AM: fourth opening, same cold glow, same lasagna "
    "stare - propose to it or close my door and let us both sleep."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
