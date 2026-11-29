#!/usr/bin/env python3
"""Put the finished 28 November 2026 front page where the grader looks.

The scoring container has no network and installs nothing, so this
script sticks to the standard library. It takes the PNG this repository
already holds, drops it into the output folder, and double-checks the
result before it exits.

Usage:
    python3 main.py                          -> writes /output/entry.png
    OUTPUT_DIR=/tmp/out python3 main.py      -> writes elsewhere
"""
from os import environ
from pathlib import Path
from shutil import copyfile

IMAGE_NAME = "entry.png"
MAX_IMAGE_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def locate():
    """Return the finished image in this repo and the folder to fill."""
    here = Path(__file__).resolve().parent
    folder = Path(environ.get("OUTPUT_DIR", "/output"))
    return here / IMAGE_NAME, folder


def place(finished, folder):
    """Copy the image into folder.

    The output folder itself is never chmod'ed: the grader collects the
    file as a different user (uid 65534) from a mount owned by someone
    else, and touching the directory's mode fails the run after the
    file is already written. The file's own mode is best-effort only:
    if that chmod is refused, the copy still stands.
    """
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / IMAGE_NAME
    copyfile(finished, target)
    try:
        target.chmod(0o644)
    except OSError:
        pass
    return target


def gate(finished, target):
    """Check the copy the way the scorer will: PNG, small, identical."""
    data = target.read_bytes()
    if len(data) > MAX_IMAGE_BYTES:
        return "image too big: {} bytes".format(len(data))
    if not data.startswith(PNG_MAGIC):
        return "image is not a PNG file"
    if data != finished.read_bytes():
        return "copy differs from the repository image"
    return ""


def run():
    finished, folder = locate()
    if not finished.is_file():
        raise SystemExit("missing image: {}".format(finished))
    target = place(finished, folder)
    problem = gate(finished, target)
    if problem:
        raise SystemExit(problem)
    print("placed {} ({} bytes)".format(target, target.stat().st_size))


if __name__ == "__main__":
    raise SystemExit(run())
