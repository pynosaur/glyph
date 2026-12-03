#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""What a Unicode character is made of."""

import unicodedata
from typing import List, NamedTuple

DOTTED_CIRCLE = "\u25cc"


class Glyph(NamedTuple):
    code: str       # U+0041
    display: str    # the character, made safe to print
    utf8: str       # 41, or f0 9f 98 80
    category: str   # Lu, Nd, Zs, ...
    name: str       # LATIN CAPITAL LETTER A


def _display(char: str, category: str) -> str:
    if category.startswith("M"):
        # Combining marks need a base character to sit on.
        return DOTTED_CIRCLE + char
    if char.isprintable():
        return char
    return repr(char)[1:-1]


def _utf8(char: str) -> str:
    try:
        return char.encode("utf-8").hex(" ")
    except UnicodeEncodeError:
        return "(none)"


def describe(char: str) -> Glyph:
    """Describe a single character."""
    if len(char) != 1:
        raise ValueError("describe takes exactly one character")
    category = unicodedata.category(char)
    fallback = "<control>" if category == "Cc" else "<unnamed>"
    return Glyph(
        code=f"U+{ord(char):04X}",
        display=_display(char, category),
        utf8=_utf8(char),
        category=category,
        name=unicodedata.name(char, fallback),
    )


def describe_text(text: str) -> List[Glyph]:
    """Describe every character of a text, in order."""
    return [describe(char) for char in text]
