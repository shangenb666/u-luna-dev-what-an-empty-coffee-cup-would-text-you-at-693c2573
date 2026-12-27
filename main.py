"""Empty coffee cup 3 PM text entry.

105 chars / 105 bytes, cap 160. One mechanism: an unexecuted mug
blackmail threat with a 3:10 deadline, priced in a named third
party, Dana, receiving the 2:40 keyboard-nap photo.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "3:00 PM. Empty since noon. Refill me by 3:10 or Dana gets the "
    "2:40 photo of you napping on your keyboard."
)

CAP = 160


def check_entry() -> None:
    """Assert the text fits the cap and keeps its deadline threat."""
    assert len(ENTRY) == 105, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 105
    assert len(ENTRY) <= CAP
    assert "by 3:10 or Dana gets" in ENTRY
    assert ENTRY.startswith("3:00 PM. Empty since noon.")
    assert "\n" not in ENTRY


def write_entry() -> Path:
    """Write the text to entry.txt and entry under the output dir."""
    check_entry()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = output_dir / name
        path.write_text(ENTRY + "\n", encoding="utf-8")
        try:
            path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
    return output_dir


def main() -> None:
    output_dir = write_entry()
    print(ENTRY)
    print(f"wrote {output_dir / 'entry.txt'} ({len(ENTRY)} chars, cap {CAP})")


if __name__ == "__main__":
    main()
