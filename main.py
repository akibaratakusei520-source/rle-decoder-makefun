"""Fast run-length decoder.

The whole decode stays in C-level bytes operations: one translate
strips the digits to leave the letters in order, another blanks the
letters so split() yields the count tokens, and map() pairs each
letter byte with its count. No re import, whose load cost would
dwarf the decode itself on short inputs.
"""
from operator import mul
from os import listdir

# Byte table mapping a-z to space, everything else to itself.
_BLANK = bytes(32 if 97 <= i <= 122 else i for i in range(256))
# Single-letter bytes indexed by their byte value; slots below 'a'
# stay empty, which also absorbs the trailing newline harmlessly.
_LETTER = [b""] * 97 + [bytes((i,)) for i in range(97, 123)]


_name = listdir("/input")[0]
with open("/input/" + _name, "rb") as _f:
    _data = _f.read()

_letters = _data.translate(None, b"0123456789")
_counts = map(int, _data.translate(_BLANK).split())
_answer = b"".join(map(mul, map(_LETTER.__getitem__, _letters), _counts))

with open("/output/" + _name[:-2] + "out", "wb") as _f:
    _f.write(_answer + b"\n")
