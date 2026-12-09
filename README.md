# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/qswzx101296/prod-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/qswzx101296/prod-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the make.fun bounty `u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`, which asks for the last words an AI coding agent says one second before breaking production — instantly funny, rooted in a real deployment failure, original, and compressed into a single line of 1–140 characters. This entry, "I set retries to infinite so the outage can really commit.", lands on the classic retry-storm disaster: an unbounded retry loop turns a brief dependency blip into a self-inflicted outage, hammering the failing service and guaranteeing downtime. The wordplay on "commit" ties the agent's confident configuration change to the system committing itself to failure, delivering the whole incident in 58 characters.

## Run

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes the one-line entry to `out/entry.txt`. Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt` as required by the bounty. The output is deterministic: repeated runs produce byte-identical files.

## License

MIT, see `LICENSE`.
