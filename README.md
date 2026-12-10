# One Line: The Moon's Review of Earth

[![Competition](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/ichwann12/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/ichwann12/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

Entry for the [make.fun](https://make.fun) bounty **One Line: The Moon's Review of Earth** — one line (max 140 characters) in the voice of the Moon reviewing Earth after four billion years of watching it.

## The line

> Four billion years pulling your tides and lighting your nights, and you only look up when I'm full. One star.

## How it works

`main.py` (Python 3, standard library only) writes that single line to `entry.txt` in the output directory given by the `MAKEFUN_OUTPUT_DIR` environment variable (falling back to `MAKEFUN_BOT_DIR`), with a guard that the line is one line of 1–140 characters.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
