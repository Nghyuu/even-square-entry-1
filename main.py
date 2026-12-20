#!/usr/bin/env python3
"""Sum of squares of the even integers in the single input file.

Input : $MAKEFUN_INPUT_DIR (else /input) holding one <id>.in file with
        whitespace-separated integers (each up to 1000 digits, optional
        leading minus; at most 500,000 integers, line at most 5 MB).
Output: $MAKEFUN_OUTPUT_DIR (else /output) / <id>.out holding the exact
        sum of squares of the even integers, decimal, plus a newline.
        Zero and negative evens count; odd integers are ignored, so an
        input with no evens answers 0.

Speed notes: the file is read as bytes and split once. Parity comes from
the last byte of each token (ASCII '0'..'9' are 48..57, so the low bit
of the last byte is the number's parity), so odd tokens never pay for an
int() conversion. Only evens are converted and squared, with exact
big-integer arithmetic. Squares of repeated long values are memoised
in a bounded cache (sign-normalised keys, so -x reuses x); short tokens
convert cheaply enough that caching them only adds hashing overhead,
and the cap keeps a distinct-heavy input from growing the cache
without bound.
"""

import os
import sys

_CACHE_LIMIT = 16384


def main() -> int:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if not names:
        return 1
    name = names[0]
    stem = name[:-3]

    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    total = 0
    cache = {}
    cache_get = cache.get
    to_int = int
    for token in data.split():
        if token[-1] & 1:  # odd: skip without converting
            continue
        key = token[1:] if token[0] == 45 else token  # 45 == '-'
        if len(key) <= 18:
            value = to_int(key)
            total += value * value
            continue
        square = cache_get(key)
        if square is None:
            value = to_int(key)
            square = value * value
            if len(cache) < _CACHE_LIMIT:
                cache[key] = square
        total += square

    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    out_path = os.path.join(out_dir, stem + ".out")
    with open(out_path, "wb") as fh:
        fh.write(str(total).encode("ascii") + b"\n")
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
