# Script: ticker-crypto

A script that displays current Cryptocurrency quotes like Bitcoin.

![ticker-crypto](screenshots/1.png)


## Dependencies

* `curl`
* `jq`


## Module

```ini
[module/ticker-crypto]
type = custom/script
exec = ~/polybar-scripts/ticker-crypto.sh
interval = 600
```

## Optional BTC perpetual ticker

Use `ticker-perp.py` for the Hyperliquid BTC/USD perpetual mark and signed hourly
funding rate. For example, `BTC-PERP $50,000.00 +0.00125%/h` shows the mark in
USD and the [hourly rate](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
as a percentage. The mark can differ from the spot price above.

This variant uses Python 3.6+ and its standard library. It makes one public
request to Bitpont per refresh, with no account or API key. A failed request
or a snapshot older than two minutes displays `BTC-PERP n/a`.

```ini
[module/ticker-perp]
type = custom/script
exec = python3 ~/.config/polybar/ticker-perp.py
interval = 60
```

To open the [matching market](https://www.bitpont.com/perps/hyperliquid/btc/)
on click, optionally add this line to the module if you use `xdg-open`:

```ini
click-left = xdg-open https://www.bitpont.com/perps/hyperliquid/btc/
```
