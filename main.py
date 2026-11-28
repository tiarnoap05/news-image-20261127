"""Copy the bundled front-page image to the output directory.

Stdlib only: reads entry.png next to this file, checks the PNG magic
bytes, and copies it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output). No network, no fonts, no image libraries.
"""

import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != PNG_MAGIC:
        sys.stderr.write("entry.png is not a PNG file\n")
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)

    # Confirm the copy landed byte-for-byte before reporting success.
    with open(dst, "rb") as f:
        written = f.read()
    if written != data:
        sys.stderr.write("entry.png copy mismatch\n")
        return 1
    print("wrote %s (%d bytes)" % (dst, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
