"""Smoke Detector Restaurant Review.

The smoke detector reviews the kitchen it watches: one line, written
to /output/entry.txt. Mark's salmon did not survive the evening, and
neither did the detector's patience with his response to criticism.
"""

import os

# The review is assembled from three beats: the critique, the
# broomstick, and the verdict on a chef who cannot take notes.
BEATS = (
    "When I critiqued Mark's cremated salmon, ",
    "he jabbed me with a broomstick",
    "—a chef who simply cannot take notes.",
)


def review():
    return "".join(BEATS)


def main():
    line = review().rstrip("\r\n")
    # Gate: /output/entry.txt must be UTF-8, 1-180 characters.
    assert 1 <= len(line) <= 180, len(line)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Explicit utf-8: the em dash must survive any locale, and the
    # file carries no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
