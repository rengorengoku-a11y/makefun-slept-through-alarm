"""Write one short excuse for sleeping through an alarm.

The sealed scorer reads /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and checks that it is UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os
from pathlib import Path

ENTRY = (
    "I named my 7am alarm 'do not trust me', so the screenshot boss Priya "
    "opened at standup showed me snoozing it at 7:01, 7:10 and 7:19."
)


def main() -> None:
    # Guard the gate locally: fail loudly rather than write an invalid entry.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        raise ValueError("entry must be 1-140 non-whitespace characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
