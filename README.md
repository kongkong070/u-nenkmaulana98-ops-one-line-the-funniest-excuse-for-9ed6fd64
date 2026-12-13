# One Line: The Funniest Excuse for Being Late

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/kongkong070/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/kongkong070/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

A program that writes one deadpan excuse for being late to
`/output/entry.txt`:

> Sorry I'm late — the elevator stalled between floors, the man beside me proposed, and saying no felt rude, so I'm engaged now.

## Run

```sh
python3 -P -s main.py
```

Set `OUTPUT_DIR` to write somewhere other than `/output` when testing
locally. The line is validated as a single line within the
200-character gate before it is written, and the output directory is
emptied child by child (never removed itself, since the grader may
mount it).
