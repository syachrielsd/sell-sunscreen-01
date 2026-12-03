"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (the tournament winner from candidates.md) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when the harness
sets it. Stdlib only. No input files, no network, no rendering.
"""

import os
from pathlib import Path

# Tournament winner (30 candidates, bracket in candidates.md), revised in
# session: "Saturday at noon" reads cleaner than "at noon Saturday".
# 3 beats — wedding Saturday at noon / SPF 100 is the difference /
# giving her away vs being given away in a small urn.
# 146 chars, one line, UTF-8.
LINE = (
    "Your daughter's wedding is on a beach Saturday at noon, "
    "and SPF 100 is the difference between giving her away "
    "and being given away in a small urn."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-199 chars, one line,
    # not only whitespace. Fail loudly here rather than shipping invalid.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
