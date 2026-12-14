#!/usr/bin/env python3
"""
URL Metadata, OpenGraph, JSON-LD & RSS Extractor API — Python Quickstart
RapidAPI Hub: https://rapidapi.com/GrahamTemofeh/api/url-metadata-opengraph-json-ld-and-rss-extractor
"""

import json
import os
import sys
import urllib.parse
import urllib.request

HOST = "url-metadata-opengraph-json-ld-and-rss-extractor.p.rapidapi.com"
API_KEY = os.environ.get("RAPIDAPI_KEY", "")


def extract_metadata(url: str) -> dict:
    if not API_KEY:
        raise SystemExit("Set RAPIDAPI_KEY environment variable first.")
    qs = urllib.parse.urlencode({"url": url})
    req = urllib.request.Request(
        f"https://{HOST}/v1/extract?{qs}",
        headers={"X-RapidAPI-Key": API_KEY, "X-RapidAPI-Host": HOST},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://stripe.com"
    print(json.dumps(extract_metadata(target), indent=2))
