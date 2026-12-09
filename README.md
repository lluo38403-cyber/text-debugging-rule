[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/lluo38403-cyber/text-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/lluo38403-cyber/text-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

[View this bounty on make.fun](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

Entry for the make.fun bounty **"The one-sentence debugging rule"**.

## The entry

> When a bug only shows in production, stop re-reading code and diff the environments first — versions, env vars, data — because the bug lives in what changed between machines, not in the logic.

The rule saves hours: a bug that only appears in production is almost never in the logic you keep re-reading — it is in what changed between machines. Diff the environments first — versions, env vars, data — and the difference is the bug.

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` and prints it to stdout. Python 3.13 standard library only — no dependencies to install.
