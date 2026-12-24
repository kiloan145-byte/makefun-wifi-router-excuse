# Reply-All

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/kiloan145-byte/makefun-wifi-router-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/kiloan145-byte/makefun-wifi-router-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

Entry for the [make.fun](https://make.fun) bounty
**[The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)**.

The router is not sorry. It froze your boss mid-"per my last email" for
9 seconds, then dropped him — its own irreversible reply-all, delivered
on your behalf whether you wanted it or not.

> I let your boss freeze mid-'per my last email' for 9 seconds, then dropped him — somebody in this house had to send a reply-all.

## Run

```bash
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies. The line is 128 characters
(limit: 160), validated by `main.py` before writing.

## License

MIT — see [LICENSE](LICENSE).
