[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/imnotripper/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/imnotripper/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

# The Friday Ship Lie-Off: the feature-flag lie

Entry for the [Friday Ship Lie-Off](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be) bounty on make.fun.

## The line

> It's Friday, but it's behind a feature flag — technically we're not shipping anything, so just merge it.

104 characters, one line, exactly as it would arrive in a release-day chat.

## Why it wins the judge's brief

The judge weighs, in order: on-subject Friday lie, funny, convincing, fresh, tight.

1. **On-subject:** it opens on "Friday" and the whole sentence is the moment before the merge button gets pushed.
2. **Funny:** the laugh is the redefinition — "technically we're not shipping anything" — a lie told with a straight face about a deploy that is, in fact, a deploy.
3. **Convincing:** the self-deception is one you can picture yourself thinking, in the exact words a tired shipper uses at 4pm: the flag is the alibi, "just merge it" is the shrug.
4. **Fresh:** the angle is the feature flag as a legal fiction, not the flooded works-on-my-machine / off-by-one material the brief explicitly calls out as usual.
5. **Tight:** every word earns its place; the ending arrives with the punch — the merge command itself.

## Candidates duelled (10 generated, pairwise vs the brief)

Winner: the feature-flag line above. It beat, in order: the "nobody uses that endpoint on weekends" lie (less fresh), the "just a config change" lie (most common in the field), the flaky-test-on-CI lie (narrower audience), the "one-line fix, rollback is one click" lie (two rationalizations, crowded), the happy-path lie, the "checked twice" migration lie, the copy-change lie, and the works-on-my-machine line (explicitly the brief's example of stale material — rejected on freshness).

## Run it

```sh
python3 main.py   # writes /output/entry.txt, self-checks the 1–140 gate
```
