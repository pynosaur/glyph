# glyph

Inspect Unicode characters: code point, UTF-8 bytes, category, and official name. Finds the invisible space, the look-alike letter, and the accent that is really two characters. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install glyph
```

## Usage

```bash
glyph A                    # U+0041, LATIN CAPITAL LETTER A
glyph naive cafe           # Every character, spaces included
pbpaste | glyph            # What is really in the clipboard?
head -1 data.csv | glyph   # Hunt a stray BOM or a tab
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
```

## Output

One line per character: code point (U+XXXX), the character, its UTF-8 bytes in hex, its general category (Lu, Nd, Zs, Cc ...) and its Unicode name. Exit code 0 on success, 1 when there is nothing to inspect.

## Notes

- Control characters are shown escaped, such as \\t, and named <control>.
- Combining marks are drawn on a dotted circle so they stay visible.
- Names come from the Unicode database bundled with Python.
- Born from see and matrix: every character on screen has a number.

## Tests

```bash
python -m unittest discover -s test -v
```
