"""ETH Tomorrow: Sharpest Price Call Wins $3.

Deterministic entry writer for the make.fun sprint.
This line was chosen because it gives a precise target, grounds it
in the liquidation flush, shrinking outflows, and crowded shorts,
and states a clear invalidation level below the flush low instead
of leaving the call unfalsifiable.
"""

import os
from pathlib import Path

LINE = "ETH trades at $1,385 tomorrow. The flush did the forced selling: long liquidations dominated as ETH slid from $1,665 to near $1,300 in five sessions, ETF outflows are shrinking, and crowded shorts must buy back into thin weekend liquidity. Invalidation: below $1,242, the flush low, sellers still control the tape and the bounce is dead."
TEXT = LINE + "\n"
MAX_CHARS = 600


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("text must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("text length out of range")


def main() -> None:
    validate(LINE)
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("LINE length out of range")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
