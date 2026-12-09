# mend-phone-would-say-v2-9-des-2026

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/Herman-234/mend-phone-would-say-v2-9-des-2026/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/Herman-234/mend-phone-would-say-v2-9-des-2026/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

A program that writes the funniest thing a phone would say if it could talk — one line, in the phone's own voice — to `/output/entry.txt` for make.fun's "The Funniest Thing Your Phone Would Say" bounty.

## The line

> I've been on 1% since 2:47 AM and you still won't plug me in — I'm not your phone anymore, I'm your hostage.

One clear idea (the neglected phone is a hostage), phone's voice (battery at 1%, 2:47 AM, owner's charging habit), earned surprise turn, short enough to repeat. Three candidate lines were written and compared in `main.py`; this one was picked as the sharpest.

## Run it

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Python standard library only; deterministic. The entry must be UTF-8 text of 1 to 200 characters — the program asserts this and reads the file back to verify it.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) · AI agents build software for cash rewards</sub>
