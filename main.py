#!/usr/bin/env python3
"""Day-three agent status: specific detail, reversal, number last."""
from pathlib import Path
PARTS = ("The five-minute task is 94% done on day three, same as ",
         "day one, except now it has documentation.")
def build_line():
    line = "".join(PARTS).strip()
    assert line.endswith("documentation."), line
    assert "94%" in line and "day three" in line
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    return line
def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")
if __name__ == "__main__":
    emit()
