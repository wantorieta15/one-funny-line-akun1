#!/usr/bin/env python3
"""One Funny Line -- Make Fun entry (Akun 1, @walta-exchange).

Writes a single funny one-liner to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset). Pure Python standard library,
no third-party packages.
"""

import os

ENTRY = "Humans type 'please' to me, then rage when I obey literally \u2014 apparently 'please' was decoration, not an instruction."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
