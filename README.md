# Google Ads Transparency & LinkedIn Ad Library Starter Kit (n8n + Claude MCP + Python)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-bryanphandhy-google-ads-transparency-n8n-mcp-starter-360ffb1b/badge.svg)](https://www.tensorblock.co/mcp/servers/github-bryanphandhy-google-ads-transparency-n8n-mcp-starter-360ffb1b)

> **1-Command AI Agent Plugin (Claude Code, Cursor, Gemini CLI & `skills.sh`):** Install all ApexFetch Actors at once via [`bryanphandhy/apexfetch-agent-tools`](https://github.com/bryanphandhy/apexfetch-agent-tools) (`npx skills add bryanphandhy/apexfetch-agent-tools` or `gemini extensions install https://github.com/bryanphandhy/apexfetch-agent-tools`).

> **MIT-licensed starter kit** for cross-platform B2B paid ad intelligence across **Google Ads Transparency Center** (Search, YouTube, Shopping, Display) and **LinkedIn Ad Library** (Company/Job/Audience targeting matrix, EU DSA impressions, legal payer, clean landing URLs) — powered by lightweight **256 MB Apify Actors** by **ApexFetch Studio** (zero login, hard `maxAds` caps, `$0` on filtered/failed ads).

[![ApexFetch Studio Portal](https://img.shields.io/badge/ApexFetch%20Studio-Live%20Portal-00E5FF?style=for-the-badge)](https://bryanphandhy.github.io/apexfetch-studio/)
[![Open Benchmark Dataset](https://img.shields.io/badge/Hugging%20Face-50%20EU%20Google%20Ads%20Dataset-FFD21E?style=for-the-badge)](https://huggingface.co/datasets/bryanphandhy/google-ads-transparency-eu-reach-benchmark)

---

## Verified Apify Cloud Benchmarks (256 MB Container)

| Benchmark Run | Measured Output | Runtime | Peak RAM |
| :--- | :--- | :---: | :---: |
| **Google Ads Transparency (`nike.com`, DE)** | **50 live EU ads** · **2,163,500** EU midpoint impressions · **48 Evergreen Winners** (up to **1,877 days active**) · Search/Shopping/YouTube surface split | **9.8s** | **< 90 MB** |
| **LinkedIn Ad Library (`Stripe`, DE — full EU DSA & Targeting)** | **3/3 ads** hydrated with EU impressions, country share, legal payer (`Stripe, LLC`), dates, clean `landingDomain` & B2B Targeting Matrix | **4.5s** | **67.0 MB** |
| **LinkedIn Ad Library (`HubSpot`, DE — fast batch)** | **25/25 ads** paginated with advertiser, format, copy & media | **8.1s** | **72.7 MB** |

Inspect the full 50-row Google Ads dataset directly in your browser (SQL console enabled):
- https://huggingface.co/datasets/bryanphandhy/google-ads-transparency-eu-reach-benchmark

---

## What's Inside This MIT Repo

- `mcp/claude_cursor_mcp.json` — 1-paste **Hosted MCP** configuration connecting **Google Ads + LinkedIn Ads + Meta Ads + MX-Verified B2B Leads** directly into Claude Desktop, Cursor, or Windsurf.
- `n8n/weekly_google_linkedin_ads_monitor.json` — 1-click importable **n8n weekly competitor monitor** pulling Google Ads EU Reach & LinkedIn B2B targeting every Monday at 9 AM.
- `examples/google_linkedin_ads_intel.py` — Zero-dependency Python 3 script running both Actors synchronously.
- `glama.json` — Ownership verification for the Glama MCP directory.

---

## Quick Start

### 1. Claude Desktop / Cursor MCP (`mcp/claude_cursor_mcp.json`)
```json
{
  "mcpServers": {
    "apexfetch-ad-intel-and-b2b": {
      "url": "https://mcp.apify.com/?actors=apexfetch/google-ads-transparency-scraper,apexfetch/linkedin-ad-library-scraper,apexfetch/meta-ad-library-winning-ads-scraper,apexfetch/b2b-website-leads-contact-enricher",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### 2. Standby HTTP Instant Brand Comparison (Markdown for AI Agents)
```bash
# Compare LinkedIn B2B Ads & Targeting (Stripe vs HubSpot in DE)
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://apexfetch--linkedin-ad-library-scraper.apify.actor/compare?brands=Stripe,HubSpot&country=DE&maxAds=5&format=md"

# Instant Google Ads EU Reach summary
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://apexfetch--google-ads-transparency-scraper.apify.actor/search?query=nike.com&region=DE&maxAds=5&format=md"
```

### 3. Run Python Example
```bash
export APIFY_TOKEN="apify_api_..."
python examples/google_linkedin_ads_intel.py
```

---

## ApexFetch Studio — Complete 5-Actor 256 MB Stack

| Actor | Best For | Apify Store |
| :--- | :--- | :--- |
| **Google Ads Transparency Center Scraper & API** | Search, YouTube & Shopping ads + EU/EEA surface reach | https://apify.com/apexfetch/google-ads-transparency-scraper |
| **LinkedIn Ad Library Scraper & B2B Ads Intel** | B2B SaaS ads, EU DSA impressions & Company/Job targeting matrix | https://apify.com/apexfetch/linkedin-ad-library-scraper |
| **Facebook Ads & Meta Ad Library Scraper** | Winning Meta ads, EU DSA reach & storefront tech | https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper |
| **Website Email Scraper & B2B Contact Extractor** | Chain any ad dataset into MX-verified emails & 36 pixels | https://apify.com/apexfetch/b2b-website-leads-contact-enricher |
| **YouTube Transcript & Subtitles Scraper — Shorts & Video Intel** | 130+ language transcripts, Viral Outliers, Obsidian MD & RAG chunks | https://apify.com/apexfetch/youtube-fast-transcripts-intel |

All Actors support Apify's **$5/month free tier**, strict billing caps, and `$0` charge on errors or filtered-out items.
