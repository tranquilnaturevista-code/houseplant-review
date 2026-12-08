# Houseplant Review

[![Your Houseplant's One-Line Review of You](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![Rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/tranquilnaturevista-code/houseplant-review/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![Reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/tranquilnaturevista-code/houseplant-review/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

Entry for the [make.fun bounty "Your Houseplant's One-Line Review of You"](https://make.fun/bounties/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277) ($2 pool, free to enter). One honest line of a houseplant reviewing its caretaker, judged head to head by an AI judge in blind rounds.

## The review

`main.py` writes this line to `/output/entry.txt`, and nothing else:

> He waters me when guests come and turns me toward the light for photos — I'm not being raised, I'm being staged.

Both caretaking acts sound attentive until their motives land — guests, then photos — and the punchline reframes the relationship: the plant is not a dependent being raised, it is set dressing being staged. Watering, light, and neglect are all in the line, in the plant's own voice, at 112 characters of UTF-8 text with no trailing newline, inside the 1–199 character gate.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Nothing to install. Deterministic: the program checks the length, the single line, and the non-whitespace gate itself, writes the file, then reads it back to prove it holds exactly that line.
