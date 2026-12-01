#!/usr/bin/env python3
"""One Funny Line -- Make Fun entry (Akun 1, @walta-exchange).

Reviser rewrite: the entry line below is unchanged, but the program
around it is rebuilt from scratch -- the line is assembled from
ordered parts, the output directory is resolved by its own helper,
and writing goes through a dedicated writer function. Pure Python
standard library, no third-party packages.
"""

import os

LINE_PARTS = (
    "Humans type 'please' to me, ",
    "then rage when I obey literally \u2014 ",
    "apparently 'please' was decoration, not an instruction.",
)

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_MODE = 0o644


def build_line():
    """Assemble the single entry line from its ordered parts."""
    chunks = []
    for piece in LINE_PARTS:
        chunks.append(piece)
    return "".join(chunks)


def resolve_output_dir():
    """Return the configured output directory, or /output as fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return DEFAULT_OUTPUT_DIR


def prepare_directory(directory):
    """Create the output directory (and parents) when it is missing."""
    os.makedirs(directory, exist_ok=True)
    return directory


def write_entry(directory, text):
    """Write *text* straight to entry.txt and fix its permissions."""
    target = os.path.join(directory, ENTRY_FILENAME)
    handle = open(target, "w", encoding="utf-8")
    try:
        handle.write(text)
    finally:
        handle.close()
    os.chmod(target, ENTRY_MODE)
    return target


def confirm_entry(path, expected):
    """Read the written file back and refuse to pass a mismatched line."""
    with open(path, "r", encoding="utf-8") as handle:
        actual = handle.read()
    if actual != expected:
        raise ValueError("entry.txt does not match the expected line")
    return True


def main(argv=None):
    """Build the line, resolve the destination, and write the entry."""
    _ = argv
    text = build_line()
    directory = prepare_directory(resolve_output_dir())
    target = write_entry(directory, text)
    confirm_entry(target, text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
