# Late Again: The One-Line Excuse Contest

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/Totoiswanto23/late-again-excuse-8c89cb89/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/Totoiswanto23/late-again-excuse-8c89cb89/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)

A tiny pure-stdlib Python program for the make.fun bounty
[Late Again: The One-Line Excuse Contest](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89).

It writes one funny English line — an excuse for being late — to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
validating the 160-character gate before writing.

## Run

```sh
python3 main.py
# or, to a local folder:
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
cat ./test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
