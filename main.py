# Fastest Run-Length Encoder -- one byte loop, precomputed letter+count pieces.
#
# Reads the only file in /input (<id>.in: one line of lowercase a-z plus LF),
# writes the run-length encoding to /output/<id>.out. Standard library only.
#
# Method, chosen by local interleaved benchmarks on profiles matching the
# published hidden-test shapes (~190-205k runs, mostly length 1-4, a few
# very long runs): a single pass over the input bytes counting each run,
# appending a precomputed bytes piece (letter + decimal count) per run from
# a table covering counts below 65, then one join. It beat itertools.groupby
# (reference and table variants), re.finditer/re.sub forms, join-with-"1"
# plus regex fix-up, and chunk-table encoders on every profile. A pure
# single-run line (the 900,000-identical-letters case) is detected with a
# C-speed count after a cheap 64-byte prefix check, so the byte loop never
# pays per byte for it. No re/itertools import: startup is part of the score.
import os

# TAB[c][n] = bytes([c]) + str(n) for n < 65; longer runs are rare and are
# formatted on the spot.
TAB = [None] * 128
for _c in range(97, 123):
    TAB[_c] = [bytes([_c]) + str(_n).encode() for _n in range(65)]


def encode(s):
    # s: the line's letters, line end already stripped, at least one letter.
    if s[:64] == s[0:1] * 64 and s.count(s[0:1]) == len(s):
        return s[0:1] + str(len(s)).encode()
    out = []
    ap = out.append
    tab = TAB
    prev = s[0]
    n = 0
    for c in s:
        if c == prev:
            n += 1
        else:
            ap(tab[prev][n] if n < 65 else bytes([prev]) + str(n).encode())
            prev = c
            n = 1
    ap(tab[prev][n] if n < 65 else bytes([prev]) + str(n).encode())
    return b''.join(out)


def main():
    name = os.listdir('/input')[0]
    fd = os.open('/input/' + name, os.O_RDONLY)
    data = os.read(fd, 2000000)
    os.close(fd)
    # Strip whatever line end is present (LF, CRLF, or none); the letters
    # themselves are a-z, so rstrip can only remove the line end.
    s = data.rstrip(b'\r\n')
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    fd = os.open('/output/' + out_name, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, encode(s))
    os.close(fd)


main()
