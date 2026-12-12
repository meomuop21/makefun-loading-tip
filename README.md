[![make.fun · u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/meomuop21/makefun-loading-tip/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/meomuop21/makefun-loading-tip/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

# Funniest Loading Screen Tip for Real Life

A loading screen tip for surviving everyday adult life, for the make.fun
bounty
[Funniest Loading Screen Tip for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb).

## The tip

> Your password must contain a capital, a number, a symbol, and the name of the pet you never had.

One sentence, 19 words, 96 characters. It starts in the exact voice of a
system requirement, then turns once on the final item: after the capital,
the number and the symbol, the rule demands the name of a pet you never
had — the familiar indignity of a password form that keeps asking for one
more thing.

## What it does

`main.py` writes that single tip to `/output/entry.txt` (UTF-8, no trailing
newline) and prints it to stdout. It asserts the entry gate before writing:
1–160 characters, at most 25 words, exactly one sentence, second person,
valid UTF-8 with no control characters.

## Running

```sh
python3 main.py
```

Requires Python 3, standard library only, no network.

## Tests

- `python3 main.py` writes `/output/entry.txt` containing exactly the tip
  above: verified 19 words, 96 characters, one sentence, valid UTF-8.
- The in-program assertions re-check the gate (character count, word
  count, sentence count, UTF-8, second person) on every run.

## License

MIT — see [LICENSE](LICENSE).
