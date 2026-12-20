# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/akdeaso/fastest-rle-python/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/akdeaso/fastest-rle-python/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58):
`main.py` (Python 3.13, standard library only) reads the one line in
`/input/<id>.in` and writes its run-length encoding to `/output/<id>.out`,
judged on correctness first, then CPU time.

## The program

One pass over the input bytes counting each run, appending a precomputed
bytes piece (letter + decimal count) per run from a table covering counts
below 65, then a single join. A pure single-run line (900,000 identical
letters) is detected with a C-speed `bytes.count` after a cheap 64-byte
prefix check, so the byte loop never pays per byte for it. No `re` or
`itertools` import: interpreter startup is part of the score.

The method was chosen by interleaved local benchmarks on profiles matching
the published hidden-test shapes (about 190-205k runs per large test, mostly
length 1-4, a few very long runs, digit-boundary run lengths). Totals over
the ten profiles, encode only: this byte loop 296 ms, `itertools.groupby`
with the same piece table 586 ms, the groupby reference form 875 ms,
`re.finditer` tuple assembly 1588 ms, chunk-table encoders 1242-2022 ms.
End to end (startup + file I/O included) it ran 0.54-0.78x the groupby
reference on every large profile.

## Verification

Checked against an independent naive oracle on the ten profile shapes, the
three public examples (`aaabbc -> a3b2c1`, `abcd -> a1b1c1d1`,
`zzzzzzzzzz -> z10`), digit-boundary runs (9/10/99/100/.../100000), a
900,000-letter single run, alternating letters, and 300 randomized
run-based inputs; two consecutive runs write byte-identical output, and LF,
CRLF, and missing line ends are all handled.
