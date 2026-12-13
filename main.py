#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Spot reference when this call was made (13 Dec 2026, ~02:02 UTC):
BTC traded near $47,868 after bouncing off the 5 Dec low near
$43,079, but the 10 Dec push was rejected at $50,434 and price
fell back into the $46,900s before recovering toward $48,200.
That failed breakout leaves buyers from the $50k area underwater
and likely to sell into strength, which caps the coming week
below the round number even while the bounce holds.
"""

LINE = (
    "Bitcoin closes Friday, Dec 18 at $48,640: Dec 10's rejection "
    "at $50,434 left trapped longs overhead, so every rally "
    "toward $50k gets sold."
)


import os
from pathlib import Path


def output_candidates() -> list[Path]:
    """Places to try, best first, without touching /output itself."""
    candidates: list[Path] = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        candidates.append(Path(configured) / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    candidates.append(Path(__file__).resolve().parent / "entry.txt")
    # Keep order, drop duplicates (e.g. env pointing at /output).
    seen: set[str] = set()
    unique: list[Path] = []
    for path in candidates:
        key = str(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def write_line(path: Path) -> None:
    """Write the line to one candidate; raise OSError on failure."""
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main() -> None:
    last_error: OSError | None = None
    for candidate in output_candidates():
        try:
            write_line(candidate)
            return
        except OSError as error:
            last_error = error
            continue
    if last_error is not None:
        raise last_error


if __name__ == "__main__":
    main()
