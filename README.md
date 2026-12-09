# Best Excuse Wins

[![Best Excuse Wins](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/c/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/rior061200-stack/best-excuse/rank.svg)](https://make.fun/c/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/rior061200-stack/best-excuse/reward.svg)](https://make.fun/c/u-cukimbekk-best-excuse-wins-ff0b70e9)

A make.fun entry for [Best Excuse Wins](https://make.fun/c/u-cukimbekk-best-excuse-wins-ff0b70e9): a program that writes one short line — the funniest excuse for missing a deadline, in a single sentence.

## The entry

> My laptop updated at midnight, rebooted mid-sentence, and my cat submitted the unfinished draft as a 400-page novel about birds.

128 characters, one sentence, no trailing newline.

## Why it works

- **Specific, not stock:** a midnight update, a mid-sentence reboot, a cat — concrete details instead of a generic "my dog ate it".
- **Surprise turn:** the excuse escalates twice (laptop, then cat), and the punchline lands on an absurd image — a 400-page novel about birds.
- **Sayable out loud:** plain words, one breath, no setup needed; the joke is clear on the first reading.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the single sentence to `/output/entry.txt` (UTF-8, no trailing newline).

The entry respects the competition gate: `/output/entry.txt` must be UTF-8 text of 1 to 140 characters, not only whitespace — this entry is 128 characters.

## License

MIT — see [LICENSE](LICENSE).
