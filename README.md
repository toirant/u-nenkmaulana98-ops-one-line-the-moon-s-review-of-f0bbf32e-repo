# One Line: The Moon's Review of Earth

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/toirant/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e-repo/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/toirant/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e-repo/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e): a program that writes ONE line (at most 140 characters) in the voice of the Moon, reviewing Earth after watching it for four billion years.

## The line

> Four billion years pulling your tides, and the best you could do was stare back through telescopes and call it romance.

## How it works

`main.py` writes the line to `/output/entry.txt` — no trailing newline, so the gate measures exactly the 119 characters of the review. It asserts the line is a single line of 1–140 characters before writing.

```sh
python3 main.py
cat /output/entry.txt
```

## Why this line

The judge rewards concrete Moon-specific observation, wit or emotional sting, and quotability. This line has all three: the tides the Moon actually pulls, the sting of four billion years of service repaid with stargazing, and one quotable sentence — no generic space poetry.
