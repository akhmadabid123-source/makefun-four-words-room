"""Four Words, One Room entry: a line said out loud and instantly regretted.

Beats: the driving test sets the room, the examiner's stopped pen shows
what just happened, and "usually" turns a reassurance into a confession.
The regret is in the line itself, and it sounds said, not written.
"""

import os
from pathlib import Path

LINE = 'Driving test, the examiner\'s pen stopped. "Sorry — I usually stop at that one."'


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    target = entry_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
