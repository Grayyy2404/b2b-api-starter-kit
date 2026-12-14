# B2B Data & Domain Enrichment API Starter Kit (Python, Node.js, n8n)

Production-ready starter templates, copy-paste scripts, and an importable **n8n** workflow for two fast, zero-setup B2B intelligence APIs on RapidAPI:

1. **US Gov & B2B Funding Intelligence API** — Live US Federal Contract Awards (`USAspending.gov`), Deep-Tech SBIR/STTR & Research Grants (`NSF` + `NIH RePORTER`), Open Federal Grants (`Grants.gov`), and Federal Register Regulatory Notices.
   - **Live RapidAPI Hub & Free Tier:** https://rapidapi.com/GrahamTemofeh/api/us-gov-and-b2b-funding-intelligence
2. **Domain, Email, SSL & Tech Stack Intelligence API** — Instant B2B domain enrichment: DNS/MX email deliverability & disposable checks, TLS/SSL certificate expiry auditing, technology stack detection (`Next.js`, `Shopify`, `Stripe`, `Cloudflare`, `HubSpot`, etc.), and technical SEO health.
   - **Live RapidAPI Hub & Free Tier:** https://rapidapi.com/GrahamTemofeh/api/domain-email-ssl-and-tech-stack-intelligence
3. **Domain Email Security, Headers & Compliance Grader API** — Instant `0–100` B2B security audit: SPF/DMARC/DKIM anti-spoofing risk, HTTP security headers (`HSTS`, `CSP`, `X-Frame-Options`, `Set-Cookie`), TLS/SSL expiry, RFC 9116 `security.txt`, and privacy/legal compliance signals.
   - **Live RapidAPI Hub & Free Tier:** https://rapidapi.com/GrahamTemofeh/api/domain-email-security-headers-and-compliance-grader
4. **Macro Economic Calendar, Yields & Live FX/Crypto Rates API** — Live High-Impact Tier-1 economic calendar (`CPI`, `NFP`, `FOMC`, `PPI` with `Forecast` & `Previous`), US Treasury Yields (`13W/5Y/10Y/30Y`) & `DXY`, major FX cross rates, and live `BTC/ETH/SOL` perpetual funding rates.
   - **Live RapidAPI Hub & Free Tier:** https://rapidapi.com/GrahamTemofeh/api/macro-economic-calendar-yields-and-live-fx-crypto-rates
5. **URL Metadata, OpenGraph, JSON-LD & RSS Extractor API** — Fast, SSRF-safe link preview & metadata extractor (`OpenGraph`, `Twitter Cards`, `JSON-LD` schema, canonical URL, favicon, RSS/Atom feed discovery, word count & reading time).
   - **Live RapidAPI Hub & Free Tier:** https://rapidapi.com/GrahamTemofeh/api/url-metadata-opengraph-json-ld-and-rss-extractor

---

## Quick Start (30 Seconds)

1. Subscribe to the **Free `BASIC` tier** on either RapidAPI link above and copy your `X-RapidAPI-Key`.
2. Export your key:
   ```bash
   export RAPIDAPI_KEY="your_rapidapi_key_here"
   ```
3. Run any template below:

### Python (Zero Dependencies — stdlib `urllib`)
```bash
python python/gov_grants_and_contracts.py
python python/domain_enrichment.py stripe.com
```

### Node.js (Node 18+ Built-in `fetch`)
```bash
node node/quickstart.mjs shopify.com
```

### n8n / Make.com No-Code Workflow
Import [`n8n/domain_enrichment_workflow.json`](./n8n/domain_enrichment_workflow.json) directly into **n8n** (`Workflows → Import from File`), paste your `X-RapidAPI-Key` into the HTTP Request header, and enrich leads automatically on every form submission or CRM webhook.

---

## Automated Uptime & Latency Monitoring

This repository includes a free GitHub Actions monitor ([`.github/workflows/uptime_monitor.yml`](./.github/workflows/uptime_monitor.yml)) that verifies `/health` and response latency on both production endpoints every 6 hours.

## Use Cases
- **B2B Sales & Outbound Agencies:** Pull newly awarded `$500K+` federal contractors and NIH/NSF grant winners every week, then enrich their domains and verify emails in one pipeline.
- **SaaS Onboarding & Fraud Prevention:** Block disposable signups, detect enterprise tech stacks (`Stripe`, `Salesforce`, `HubSpot`), and check SSL health automatically.
- **Compliance & GovCon Teams:** Track daily Federal Register rules and upcoming Grants.gov opportunities by agency (`HHS`, `DOD`, `DOE`, `NSF`).
