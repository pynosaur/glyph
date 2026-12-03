#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from app.core.codepoint import describe_text
from app.utils.doc_reader import format_help, read_app_doc

NAME = "glyph"
EXIT_ERROR = 1


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def _die(message: str) -> None:
    print(f"{NAME}: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)


def main() -> int:
    args = sys.argv[1:]

    if args and args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args and args[0] in ("-v", "--version"):
        print_version()
        return 0

    if args:
        text = " ".join(args)
    elif sys.stdin.isatty():
        print_help()
        return 0
    else:
        raw = sys.stdin.buffer.read()
        text = raw.decode("utf-8", errors="replace").rstrip("\n")

    if not text:
        _die("no characters given")

    for glyph in describe_text(text):
        print(
            f"{glyph.code:<8}  {glyph.display:<2}  {glyph.utf8:<11}  "
            f"{glyph.category}  {glyph.name}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
