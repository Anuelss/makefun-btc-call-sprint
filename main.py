"""Rapid BTC Call Sprint.

Writes a single sentence — one committed call on where the Bitcoin price
goes next, after the drop below $46,000 — to /output/entry.txt.

Pure Python stdlib, no dependencies, deterministic: the same line every run.
"""

import os

LINE = (
    "Bitcoin reclaims $50,000 this week: $42,000 was the capitulation low, "
    "and the quantum scare fades once nothing is actually broken."
)


def main() -> None:
    # Guard the gate: the entry must be 1-160 characters of non-whitespace
    # UTF-8 text (the sealed scorer's bound in RULES.txt).
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
