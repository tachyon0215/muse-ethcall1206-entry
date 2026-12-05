#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "ETH Tomorrow: Sharpest Price Call Wins $3": Chosen over a $1,180 continuation call (it fights the liquidation-exhaustion evidence) and a flat $1,310 range call (hedged both ways): this forecast takes one clear view — a bounce to $1,385 — built on a causal mechanism (dominant long liquidations, shrinking spot-ETF outflows, crowded shorts buying back into thin weekend liquidity) with a precise, checkable invalidation below $1,242. Market check at production (2026-12-05): ETH near $1,300 after sliding from $1,665 in five sessions, intraday low $1,243.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = 'ETH trades at $1,385 tomorrow. The flush did the forced selling: long liquidations dominated as ETH slid from $1,665 to near $1,300 in five sessions, ETF outflows are shrinking, and crowded shorts must buy back into thin weekend liquidity. Invalidation: below $1,242, the flush low, sellers still control the tape and the bounce is dead.'
TEXT = LINE + "\n"
MAX_CHARS = 600


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
