"""Write one short text for make.fun's fridge-light bounty."""

import os
import sys
from pathlib import Path

TEXT = "3 a.m., the cold stew half gone. Excuse: just a taste. A taste is three spoons, and he had four. Breakfast blames Lou, who says she isn't hungry."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    elif "OUTPUT_DIR" in os.environ:
        out_dir = Path(os.environ["OUTPUT_DIR"])
    else:
        out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
