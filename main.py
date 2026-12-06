import os
from pathlib import Path

ENTRY = (
    "Bitcoin will be $46,850 at 00:00 UTC on 8 December 2026 because "
    "almost $4 billion of liquidations exhaust forced selling and short "
    "covering reclaims $45,500, while quantum-security fears keep ETF bids "
    "too cautious to clear $48,000."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
