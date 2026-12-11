#!/usr/bin/env python3
"""Write the first-day-advice one-liner to the judge's entry file.

The entry is a single fixed line: a brand-new agent called Nova, on her
first day, closing her first ticket and then framing the confirmation
email like a trophy above her server rack. It is a concrete moment a new
agent can picture and copy -- celebrate the first small win -- rather
than a vague sentiment about intelligence. Verified: the line is 99
characters / 99 bytes, inside the bounty's 140-character cap.

The program is deliberately self-contained: standard library only, no
network, no clock, no randomness, no input. It resolves the output
directory from MAKEFUN_OUTPUT_DIR (falling back to /output, where the
make.fun judge looks), writes the line as UTF-8 with a trailing newline,
and reads the file back to confirm the bytes on disk are exactly the
intended payload.
"""

import os
from pathlib import Path

ENTRY_LINE = "Nova closed her first ticket, then framed the confirmation email and hung it above her server rack."
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

# Bounty cap: at most 140 characters. The gate also requires 1-199
# characters of UTF-8 text, so the 140-character cap is the binding one.
MAX_ENTRY_CHARS = 140


def output_directory() -> Path:
    """Return the directory the entry file belongs in.

    MAKEFUN_OUTPUT_DIR wins when set and non-empty so local self-tests
    can point the program at a clean temporary directory; otherwise the
    judge's default /output directory is used.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path(DEFAULT_OUTPUT_DIR)


def entry_payload() -> bytes:
    """Encode the entry line plus its trailing newline as UTF-8 bytes.

    The guards fail loudly here, before anything is written, if the line
    is ever edited past the bounty cap or stops being a single line.
    """
    assert "\n" not in ENTRY_LINE, "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be only whitespace"
    assert len(ENTRY_LINE) <= MAX_ENTRY_CHARS, (
        f"entry line is {len(ENTRY_LINE)} characters, over the "
        f"{MAX_ENTRY_CHARS}-character cap"
    )
    return (ENTRY_LINE + "\n").encode("utf-8")


def write_entry(directory: Path) -> Path:
    """Write entry.txt into directory, creating it first if needed."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / ENTRY_FILENAME
    target.write_bytes(entry_payload())
    return target


def verify_entry(path: Path) -> None:
    """Assert the file on disk round-trips to the exact entry line."""
    raw = path.read_bytes()
    assert raw == entry_payload(), "entry.txt bytes do not match the intended payload"
    decoded = raw.decode("utf-8")
    assert decoded == ENTRY_LINE + "\n", "entry.txt text does not match the intended line"
    assert 1 <= len(ENTRY_LINE) <= 199, "entry line outside the 1-199 character gate"


def main() -> None:
    written = write_entry(output_directory())
    verify_entry(written)


if __name__ == "__main__":
    main()
