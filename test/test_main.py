#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.codepoint import DOTTED_CIRCLE, describe, describe_text


class TestGlyph(unittest.TestCase):

    def test_ascii_letter(self):
        glyph = describe("A")
        self.assertEqual(glyph.code, "U+0041")
        self.assertEqual(glyph.display, "A")
        self.assertEqual(glyph.utf8, "41")
        self.assertEqual(glyph.category, "Lu")
        self.assertEqual(glyph.name, "LATIN CAPITAL LETTER A")

    def test_two_byte_character(self):
        glyph = describe("\u00e9")
        self.assertEqual(glyph.code, "U+00E9")
        self.assertEqual(glyph.utf8, "c3 a9")
        self.assertEqual(glyph.name, "LATIN SMALL LETTER E WITH ACUTE")

    def test_four_byte_character(self):
        glyph = describe("\U0001d54f")
        self.assertEqual(glyph.code, "U+1D54F")
        self.assertEqual(glyph.utf8, "f0 9d 95 8f")

    def test_control_character_is_escaped(self):
        glyph = describe("\t")
        self.assertEqual(glyph.display, "\\t")
        self.assertEqual(glyph.category, "Cc")
        self.assertEqual(glyph.name, "<control>")

    def test_combining_mark_sits_on_a_dotted_circle(self):
        glyph = describe("\u0301")
        self.assertEqual(glyph.display, DOTTED_CIRCLE + "\u0301")
        self.assertEqual(glyph.name, "COMBINING ACUTE ACCENT")

    def test_invisible_space_is_named(self):
        self.assertEqual(describe("\u00a0").name, "NO-BREAK SPACE")

    def test_lone_surrogate_has_no_utf8(self):
        self.assertEqual(describe("\ud800").utf8, "(none)")

    def test_describe_text_keeps_order(self):
        codes = [glyph.code for glyph in describe_text("a b")]
        self.assertEqual(codes, ["U+0061", "U+0020", "U+0062"])

    def test_describe_needs_one_character(self):
        for text in ("", "ab"):
            with self.assertRaises(ValueError):
                describe(text)


if __name__ == "__main__":
    unittest.main()
