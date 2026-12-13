#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Our AI coworker keeps receipts. Marcus keeps emailing himself.
Somehow the follow-up still lands on my plate.
"""

import os
import stat
from pathlib import Path

# The ledger is the joke's witness; "assigned to me" is the demotion.
LINE = "My AI coworker logged 87 times Marcus said 'per my last email' — 86 were to himself, status: assigned to me."


def main() -> None:
    assert len(LINE) <= 120, f"line is {len(LINE)} characters, over the 120 limit"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)

    # Read it back the way a judge would: one line, exactly as written.
    readback = entry_path.read_text(encoding="utf-8").rstrip("\n")
    assert readback == LINE, "entry.txt does not match the chosen line"
    assert stat.S_IMODE(entry_path.stat().st_mode) == 0o644
    print(LINE)


if __name__ == "__main__":
    main()
