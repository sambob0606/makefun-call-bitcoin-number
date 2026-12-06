"""Deterministic entry for the Call the Bitcoin number bounty."""

import os
from pathlib import Path

PRICE_CALL = (
    "Bitcoin will be $87,450 at 00:00 UTC on 8 December 2026 because "
    "$1.4 billion of spot-ETF outflows and a 3.2% miner-reserve drawdown "
    "exhaust dip buyers below $90,000, while a $86,900 liquidation "
    "cluster drags price down and $92,300 resistance caps rebounds."
)


def build_call() -> str:
    text = PRICE_CALL.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry text must fit the 280-character gate")
    return text


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(build_call(), encoding="utf-8")


if __name__ == "__main__":
    main()
