# Out-of-office auto-reply

[![make.fun · u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/AARenor/mf_u_ikancesi_the_funniest_one_li_5_1511/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/AARenor/mf_u_ikancesi_the_funniest_one_li_5_1511/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

From the repository root, run:

```sh
MAKEFUN_OUTPUT_DIR=out python3.13 main.py
```

The script creates `out` if needed. The file `out/entry.txt` contains only the reply, encoded as UTF-8 with no trailing newline. The character count goes to standard error, not into the file.

If `MAKEFUN_OUTPUT_DIR` is unset, the script uses `OUTPUT_DIR`; if neither is set, it uses `/output`.
