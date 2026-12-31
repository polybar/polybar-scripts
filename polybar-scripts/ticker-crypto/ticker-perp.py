#!/usr/bin/env python3

import http.client
import json
import re
import time
from decimal import Decimal


def ticker():
    conn = http.client.HTTPSConnection("www.bitpont.com", timeout=5)
    try:
        conn.request("GET", "/api/v1/read/hyperliquid.snapshot?kind=perp&market=perp%3A0")
        response = conn.getresponse()
        if response.status != 200 or response.getheader("Content-Range"):
            return None
        raw = response.read(16385)
        if len(raw) > 16384 or int(response.getheader("Content-Length", len(raw))) != len(raw):
            return None
        result = json.loads(raw)
    finally:
        conn.close()

    data = result["data"]
    if (result["resource"] != "hyperliquid.snapshot" or result["state"] != "available"
            or result["freshness"] != "observed" or result.get("error")
            or any(result.get(key) for key in ("partial", "isPartial", "degraded", "expired", "stale"))
            or data["stale"] is not False or data["at"] != result["observedAt"]
            or data["delisted"] is not False or data["market"] != "perp:0"
            or data["kind"] != "perp" or data["coin"] != "BTC" or data["quote"] != "USD"
            or not -5 <= time.time() - result["observedAt"] / 1000 <= 120):
        return None

    # Only numbers reach the bar, never labels or formatting from the response.
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,12})?", data["mark"]):
        return None
    if not re.fullmatch(r"-?[0-9](?:\.[0-9]{1,20})?", data["funding"]):
        return None
    mark = Decimal(data["mark"])
    funding = Decimal(data["funding"])
    if mark <= 0:
        return None
    return f"BTC-PERP ${mark:,.2f} {funding:+.5%}/h"


if __name__ == "__main__":
    try:
        line = ticker()
    except (OSError, http.client.HTTPException, KeyError, TypeError, ValueError, OverflowError):
        line = None
    print(line or "BTC-PERP n/a")
