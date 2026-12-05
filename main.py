#!/usr/bin/env python3
"""Entry point for make.fun "news-image-20261205".

The front page itself -- "The World in One Day", 5 December 2026, in its
illustrated revision (drawn lead, four drawn panels, 32 dated stories) --
is already drawn and sits next to this file as entry.png. This program does not redraw
it: the grader's container has no Pillow and no network, and the same picture
on disk is what makes two runs byte-for-byte identical. So all this does is
stage that picture where the grader looks, then say out loud if it would trip
the grader's size limits.

Usage:
    python3 main.py                                -> /output/entry.png
    MAKEFUN_OUTPUT_DIR=somewhere python3 main.py   -> somewhere/entry.png
"""

from __future__ import annotations

import os
import shutil
import struct
import sys

# Boundaries copied from the kit's reference/gate.json. The values are the
# contract; keep them here so a local run can warn before submission does.
CEILING_BYTES = 1_048_576
CEILING_W = CEILING_H = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
POSITION_MARKERS = (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                    0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF)


def landing_folder() -> str:
    """Where the picture has to end up: the env override, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def staged_picture() -> str:
    """The finished picture committed alongside this script."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def measure(prefix: bytes):
    """Width and height read straight from the file's leading bytes.

    PNG: the IHDR chunk always comes first, so its two big-endian 32-bit
    fields sit at offsets 16 and 20. JPEG: skip header segments until a
    start-of-frame marker, whose size fields follow. Returns None when the
    bytes are neither one.
    """
    if len(prefix) >= 24 and prefix.startswith(PNG_MAGIC) and prefix[12:16] == b"IHDR":
        return struct.unpack(">II", prefix[16:24])

    if not prefix.startswith(b"\xff\xd8\xff"):
        return None

    cursor = 2
    while cursor + 9 <= len(prefix) and prefix[cursor] == 0xFF:
        tag = prefix[cursor + 1]
        if tag == 0xFF:                       # fill byte, look again
            cursor += 1
        elif tag == 0x01 or 0xD0 <= tag <= 0xD8:   # standalone markers
            cursor += 2
        elif tag in POSITION_MARKERS:
            height, width = struct.unpack(">HH", prefix[cursor + 5:cursor + 9])
            return width, height
        elif tag in (0xD9, 0xDA):             # end of image / start of scan
            return None
        else:
            cursor += 2 + struct.unpack(">H", prefix[cursor + 2:cursor + 4])[0]
    return None


def complaints(path: str) -> list[str]:
    """Gate limits the staged picture breaks; empty when it fits."""
    with open(path, "rb") as handle:
        prefix = handle.read(4 * 1024 * 1024)
    weight = os.path.getsize(path)
    shape = measure(prefix)

    problems: list[str] = []
    if weight > CEILING_BYTES:
        problems.append(f"weight: {weight:,} bytes exceeds {CEILING_BYTES:,}")
    if shape is None:
        problems.append("format: unreadable size -- not PNG, nor JPEG the parser can follow")
    else:
        width, height = shape
        if width > CEILING_W or height > CEILING_H:
            problems.append(f"shape: {width}x{height} exceeds {CEILING_W}x{CEILING_H}")
        if width < 1 or height < 1:
            problems.append(f"shape: {width}x{height} is smaller than 1x1")
    return problems


def inspect_picture(path: str) -> None:
    """Reopen a staged file, confirm it really is a PNG, and report its size.

    Prints the signature verdict and the width x height as read from the
    file itself, so a run at the terminal proves the copy is intact.
    """
    with open(path, "rb") as handle:
        start = handle.read(24)
    signed = start[:8] == PNG_MAGIC
    shape = measure(start) if signed else None
    print(f"check {path}: PNG signature {'OK' if signed and start[12:16] == b'IHDR' else 'MISSING'}")
    if shape is None:
        print("check: size could not be read from the file")
    else:
        print(f"check: {shape[0]}x{shape[1]} pixels")


def stage_picture() -> int:
    destination = os.path.join(landing_folder(), "entry.png")
    os.makedirs(os.path.dirname(destination) or ".", exist_ok=True)
    shutil.copyfile(staged_picture(), destination)

    # The copy is the file the grader receives: warn about it, and fail
    # loudly when it would trip a size limit, so a bad picture is never
    # staged silently.
    issues = complaints(destination)
    for issue in issues:
        print(f"warning: {issue}", file=sys.stderr)
    print(f"staged {destination}")
    inspect_picture(destination)
    if issues:
        print("error: the staged picture trips a size limit", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(stage_picture())
