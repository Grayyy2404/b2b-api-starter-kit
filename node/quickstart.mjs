/**
 * Zero-Dependency Node 18+ Quickstart for Domain, Email, SSL & Tech Stack API
 * RapidAPI Hub: https://rapidapi.com/GrahamTemofeh/api/domain-email-ssl-and-tech-stack-intelligence
 */

const API_KEY = process.env.RAPIDAPI_KEY;
if (!API_KEY) {
  console.error("Set RAPIDAPI_KEY environment variable first.");
  process.exit(1);
}

const HOST = "domain-email-ssl-and-tech-stack-intelligence.p.rapidapi.com";
const domain = process.argv[2] || "shopify.com";

const res = await fetch(`https://${HOST}/v1/domain-intel?domain=${encodeURIComponent(domain)}`, {
  headers: { "X-RapidAPI-Key": API_KEY, "X-RapidAPI-Host": HOST },
});

if (!res.ok) {
  console.error(`HTTP ${res.status}:`, await res.text());
  process.exit(1);
}

const data = await res.json();
console.log(JSON.stringify(data, null, 2));
