#!/usr/bin/env python3
"""Write the one-line entry for the BTC next-Friday bounty."""

import os
from pathlib import Path

LINE = (
    "$91,240: Dec 18 monthly options expiry concentrates gamma at $91k, "
    "pinning spot there as spot-ETF flows stall before year-end."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_bytes((LINE + "\n").encode("utf-8"))

    # Read-back self-validation.
    raw = path.read_bytes()
    text = raw.decode("utf-8", errors="strict")
    assert text.endswith("\n") and not text.endswith("\n\n"), (
        "entry must end with exactly one trailing newline"
    )
    line = text[:-1]
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, f"line length {len(line)} outside 1-160 gate"
    assert line == line.strip(), "line must have no leading/trailing whitespace"
    assert "\t" not in line, "line must contain no tabs"
    assert all(32 <= ord(ch) <= 126 for ch in line), "line must be printable ASCII"
    assert text.encode("utf-8") == raw, "UTF-8 round-trip must be byte-identical"
    assert line.startswith("$") and any(ch.isdigit() for ch in line), (
        "line must lead with an exact dollar figure"
    )
    print(f"OK {len(line)} chars -> {path}")


if __name__ == "__main__":
    main()
