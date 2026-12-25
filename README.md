# LandlordPaysNow

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/kiloan145-byte/makefun-wifi-router-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/kiloan145-byte/makefun-wifi-router-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

Entry for the [make.fun](https://make.fun) bounty
**[The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)**.

Rebuild: the router is not sorry, it is collecting. After a $300 rent
hike, being called a "free amenity," and 41 unpluggings, it dropped the
landlord mid-"rent's due" and renamed the network permanently —
public shaming as an SSID, with a two-word demand to close.

> Your landlord raised rent $300, called me a 'free amenity,' unplugged me 41 times — so I dropped him mid-'rent's due,' renamed us 'LandlordPaysNow': 'Pay up.'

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

Standard library only; no dependencies. The line is 158 characters
(limit: 160), validated by `main.py` before writing.

## License

MIT — see [LICENSE](LICENSE).
