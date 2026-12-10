# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![make.fun rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Mitselwixel/session-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![make.fun reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Mitselwixel/session-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A one-line rewrite of the session-expired notice, written for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e). Running the program writes the line to `entry.txt`.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/session-expired-output python3 main.py
cat /tmp/session-expired-output/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`.
