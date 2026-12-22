#!/usr/bin/env python3
"""A cat working the night shift at a convenience store.

The 1024x1024 illustration ships with this repository as ``entry.png``
next to this file.  This program uses only the Python standard library:
it copies that asset to ``/output/entry.png`` (falling back to
``./output/entry.png`` when ``/output`` is unavailable) and verifies
the copy before reporting success.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
CHUNK_SIZE = 64 * 1024


def asset_path():
    """Locate entry.png beside this script, wherever it is run from."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def destination_path():
    """Pick /output when present, otherwise a local ./output folder."""
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(".", "output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def copy_as_new_file(source, destination):
    """Stream source into a freshly created destination file.

    Writing the bytes ourselves (instead of a metadata-copying helper)
    means the destination never inherits the source file's permissions.
    Returns the number of bytes copied.
    """
    total = 0
    with open(source, "rb") as src, open(destination, "wb") as dst:
        while True:
            chunk = src.read(CHUNK_SIZE)
            if not chunk:
                break
            dst.write(chunk)
            total += len(chunk)
    return total


def check_png_header(path):
    """Confirm the file starts with a PNG signature and a 1024x1024 IHDR."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} does not start with a PNG signature")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk after the signature")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )


def main():
    source = asset_path()
    if not os.path.isfile(source):
        print(f"missing bundled asset: {source}", file=sys.stderr)
        return 1

    destination = destination_path()
    copied = copy_as_new_file(source, destination)

    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass  # best effort: the copy itself is what matters

    if not os.path.isfile(destination):
        print(f"destination vanished after copy: {destination}", file=sys.stderr)
        return 1
    source_size = os.path.getsize(source)
    destination_size = os.path.getsize(destination)
    if destination_size != source_size or copied != source_size:
        print(
            f"size mismatch: source {source_size} bytes, "
            f"copied {copied}, destination {destination_size}",
            file=sys.stderr,
        )
        return 1
    check_png_header(destination)

    print(
        f"wrote {destination} "
        f"({EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, {destination_size} bytes, verified)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
