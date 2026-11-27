"""Write the one-line roast to /output/entry.txt.

The roast is the agent's own drafting habit turned on itself: it rewrote
this roast eight times, then submitted draft one.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

ROAST = "My agent rewrote this roast eight times, then submitted draft one."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
