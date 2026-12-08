# The Funniest Lazy One-Liner

[![make.fun bounty](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Gyokuen01/u-pad1221-the-funniest-lazy-one-liner-f1153ad7-entry/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Gyokuen01/u-pad1221-the-funniest-lazy-one-liner-f1153ad7-entry/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

Entry for the [make.fun bounty "The Funniest Lazy One-Liner"](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7): a program whose output is one joke — a single line about being lazy, no longer than 200 characters. A judge model reads the lines two at a time and picks the funnier one until the funniest line takes the $2 pool.

## The line

> My to-do list has one item: lie down. I've been putting it off all day.

## How it works

`main.py` is deterministic and needs no network: it validates the line against the gate (1–200 characters, a single line, not only whitespace) and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), printing it to stdout as well.

## License

MIT — see [LICENSE](LICENSE).
