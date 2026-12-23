"""Santa's backup reindeer: the one-line naming contest.

Writes one line naming the backup reindeer to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Gate: UTF-8 text of
1 to 160 characters.
"""

import os
from pathlib import Path

# The name is the whole joke: he is the understudy whose one talent is
# having already flown the route, which is exactly what a backup is for.
LINE = (
    "Santa's backup reindeer is Deja Vu: if tonight's route feels "
    "familiar, it's because he already flew it once while Rudolph rested."
)


def main() -> None:
    assert 1 <= len(LINE) + 1 <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.iterdir():
        if old.is_file():
            old.unlink()
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
