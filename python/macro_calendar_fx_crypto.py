#!/usr/bin/env python3
"""
Macro Economic Calendar, Yields & Live FX/Crypto Rates API — Python Quickstart
RapidAPI Hub: https://rapidapi.com/GrahamTemofeh/api/macro-economic-calendar-yields-and-live-fx-crypto-rates
"""

import json
import os
import urllib.request

HOST = "macro-economic-calendar-yields-and-live-fx-crypto-rates.p.rapidapi.com"
API_KEY = os.environ.get("RAPIDAPI_KEY", "")


def get_macro_snapshot() -> dict:
    if not API_KEY:
        raise SystemExit("Set RAPIDAPI_KEY environment variable first.")
    req = urllib.request.Request(
        f"https://{HOST}/v1/macro-snapshot",
        headers={"X-RapidAPI-Key": API_KEY, "X-RapidAPI-Host": HOST},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    data = get_macro_snapshot()
    print("Upcoming High-Impact Events:", data["economic_calendar_high_impact"]["count"])
    print("US 10Y-5Y Curve Slope:", data["yields_and_dxy"]["yield_curve_10y_minus_5y_pct"])
    print("Crypto Perpetuals:", json.dumps(data["crypto_funding"]["perpetuals"], indent=2))
