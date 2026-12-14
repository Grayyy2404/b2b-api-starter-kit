#!/usr/bin/env python3
"""
Domain, Email, SSL & Tech Stack Intelligence API — Python Quickstart
RapidAPI Hub: https://rapidapi.com/GrahamTemofeh/api/domain-email-ssl-and-tech-stack-intelligence
"""

import json
import os
import sys
import urllib.parse
import urllib.request

HOST = "domain-email-ssl-and-tech-stack-intelligence.p.rapidapi.com"
API_KEY = os.environ.get("RAPIDAPI_KEY", "")


def enrich_domain(domain: str) -> dict:
    if not API_KEY:
        raise SystemExit("Set RAPIDAPI_KEY environment variable first.")
    qs = urllib.parse.urlencode({"domain": domain})
    req = urllib.request.Request(
        f"https://{HOST}/v1/domain-intel?{qs}",
        headers={"X-RapidAPI-Key": API_KEY, "X-RapidAPI-Host": HOST},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "stripe.com"
    data = enrich_domain(target)
    print(json.dumps(data, indent=2))
