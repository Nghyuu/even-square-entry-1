# First-to-Pass Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Nghyuu/even-square-entry-1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Nghyuu/even-square-entry-1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
"First-to-Pass Even-Square Sum".

## What it does

`main.py` (Python 3.13, standard library only) reads the single input
file `<id>.in` from `$MAKEFUN_INPUT_DIR` (default `/input`). The file
holds one line of 1 to 500,000 whitespace-separated integers, each up
to 1,000 digits with an optional leading minus. It writes the exact sum
of the squares of the even integers (zero and negative evens count, odd
integers are ignored; no evens means `0`) as a decimal integer plus a
newline to `<id>.out` in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

Parity is read from each token's last byte, so odd integers are skipped
without an `int()` conversion; only evens are converted and squared,
using exact big-integer arithmetic. Squares of repeated long values are
memoised in a bounded cache.

## Run

```sh
mkdir -p /tmp/in /tmp/out
printf '1 2 3 4\n' > /tmp/in/demo.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out \
  python3 -P -s main.py
cat /tmp/out/demo.out   # 20
```

## License

MIT — see [LICENSE](LICENSE).
