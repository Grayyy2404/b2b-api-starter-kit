#!/usr/bin/env python3
"""
US Gov & B2B Funding Intelligence API — Python Quickstart
RapidAPI Hub: https://rapidapi.com/GrahamTemofeh/api/us-gov-and-b2b-funding-intelligence
"""

import json
import os
import sys
import urllib.parse
import urllib.request

HOST = "us-gov-and-b2b-funding-intelligence.p.rapidapi.com"
API_KEY = os.environ.get("RAPIDAPI_KEY", "")


def call_api(path: str, params: dict | None = None) -> dict:
    if not API_KEY:
        raise SystemExit("Set RAPIDAPI_KEY environment variable first.")
    qs = f"?{urllib.parse.urlencode(params)}" if params else ""
    req = urllib.request.Request(
        f"https://{HOST}{path}{qs}",
        headers={"X-RapidAPI-Key": API_KEY, "X-RapidAPI-Host": HOST},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    print("=== 1. Recent $500K+ US Federal Contract Awards (Software/IT) ===")
    contracts = call_api("/v1/federal-contracts", {"keyword": "software", "min_amount_usd": 500000, "limit": 5})
    for c in contracts.get("results", [])[:5]:
        print(f"  {c.get('recipient_name')} | ${c.get('award_amount_usd', c.get('award_amount', 0)):,.0f} | {c.get('awarding_agency')}")

    print("\n=== 2. Recent NSF & NIH Deep-Tech Research Grants ===")
    grants = call_api("/v1/sbir-grants", {"keyword": "artificial intelligence", "max_per_source": 5})
    for g in grants.get("results", [])[:5]:
        print(f"  {g.get('organization')} | ${g.get('award_amount_usd', 0):,.0f} | {g.get('title', '')[:70]}")
