"""One Line: The Funniest Excuse for Being Late to Work.

Writes one excuse, at most 160 characters, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

The excuse escalates through three workplace disputes in one breath:
the alarm quits, the bus strikes, and the coffee is still negotiating
its contract. Each beat is a familiar late-morning failure recast as a
labour dispute, and the payoff lands on the final word.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my alarm quit, my bus went on strike, and my "
    "coffee is still negotiating its contract."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # The brief caps the excuse at 160 characters on a single line;
    # this one sits comfortably under it, as one sentence.
    assert len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.endswith(".")
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
