"""Emit the GPS time-travel excuse for the make.fun late-excuse bounty.

The joke lives in entry.txt next to this file. The script reads it,
strips the trailing newline, insists it is still one line of at most
120 characters, and hands it to the grader's output folder.
"""

import os

ENTRY = "entry.txt"
OUT_NAME = "entry.txt"
MAX_CHARS = 120


def _here():
    return os.path.dirname(os.path.abspath(__file__))


def _load_excuse():
    with open(os.path.join(_here(), ENTRY), "r", encoding="utf-8") as handle:
        text = handle.read().strip()
    if not text or "\n" in text:
        raise ValueError("entry.txt must hold exactly one line of text")
    if len(text) > MAX_CHARS:
        raise ValueError("excuse is %d characters, over the 120 limit" % len(text))
    return text


def _emit(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUT_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    with open(target, "r", encoding="utf-8") as handle:
        if handle.read().strip() != text:
            raise ValueError("written excuse does not match entry.txt")


if __name__ == "__main__":
    _emit(_load_excuse())
