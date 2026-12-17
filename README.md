# Google Ads Transparency Starter Kit (n8n + Claude MCP + REST API + Python)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-bryanphandhy-google-ads-transparency-n8n-mcp-starter-360ffb1b/badge.svg)](https://www.tensorblock.co/mcp/servers/github-bryanphandhy-google-ads-transparency-n8n-mcp-starter-360ffb1b)
[![Free Live Sandbox](https://img.shields.io/badge/ApexFetch.cv-Free%20Live%20Sandbox-38bdf8?style=flat-square)](https://apexfetch.cv/tools/ad-spy.html)

> **Try Live (No Login):** Test Google Ads Transparency, Meta Ad Library, YouTube transcripts, and DNS MX email checks in your browser at **[https://apexfetch.cv](https://apexfetch.cv/)** ([Free Ad Spy Tool](https://apexfetch.cv/tools/ad-spy.html) | [API Comparison Guide](https://apexfetch.cv/alternatives/meta-google-ads-api.html)).

> **1-Command AI Agent Plugin (Claude Code, Cursor, Gemini CLI & `skills.sh`):** Install all ApexFetch tools at once via [`bryanphandhy/apexfetch-agent-tools`](https://github.com/bryanphandhy/apexfetch-agent-tools) (`npx skills add bryanphandhy/apexfetch-agent-tools`).

> **MIT-licensed starter kit** for paid ad intelligence on **Google Ads Transparency Center** (Search, YouTube, Shopping, Display, EU DSA reach, longevity winning scores) — available both on **Apify Store** (256 MB Actor + Hosted MCP) AND as a **sub-second REST API on RapidAPI, ZylaLabs & api.market**.

[![ApexFetch.cv Live Portal](https://img.shields.io/badge/ApexFetch.cv-Live%20Sandbox%20%26%20Portal-00E5FF?style=for-the-badge)](https://apexfetch.cv/)
[![Open Benchmark Dataset](https://img.shields.io/badge/Hugging%20Face-50%20EU%20Google%20Ads%20Dataset-FFD21E?style=for-the-badge)](https://huggingface.co/datasets/bryanphandhy/google-ads-transparency-eu-reach-benchmark)

---

## Use via Standard REST API (RapidAPI / ZylaLabs / api.market) or Apify Store

| Platform | Direct Access | Best For |
| :--- | :--- | :--- |
| **Free Web Sandbox** | [ApexFetch.cv Ad Spy Tool](https://apexfetch.cv/tools/ad-spy.html) | Instant JSON test with zero signup |
| **RapidAPI (Freemium REST)** | [ApexFetch APIs on RapidAPI](https://rapidapi.com/search?term=ApexFetch&sortBy=ByRelevance) | Instant `x-rapidapi-key` REST calls (`25` free calls/mo + Pro/Ultra tiers) |
| **ZylaLabs (+ Hosted MCP)** | [Google Ads Transparency EU Reach API](https://zylalabs.com/api-marketplace/data+%26+analytics/google+ads+transparency+eu+reach+intel+api/16711) | REST API + `https://mcp.zylalabs.com/mcp` (`$5` free AI credits) |
| **api.market (MCP v3.0)** | [ApexFetch Storefront](https://api.market/store/apexfetch) | Unified REST & MCP Gateway |
| **Apify Store (Batch + MCP)** | [Google Ads Transparency Center Scraper & API](https://apify.com/apexfetch/google-ads-transparency-scraper) | High-volume batch runs (`$5/mo` free tier, `$1.00–$1.50/1K` ads) |

---

## Verified Cloud Benchmarks (256 MB Container)

| Benchmark Run | Measured Output | Runtime | Peak RAM |
| :--- | :--- | :---: | :---: |
| **Google Ads Transparency (`nike.com`, DE)** | **50 live EU ads** · **2,163,500** EU midpoint impressions · **48 Evergreen Winners** (up to **1,877 days active**) · Search/Shopping/YouTube surface split | **9.8s** | **< 90 MB** |

Inspect the full 50-row Google Ads dataset directly in your browser (SQL console enabled):
- https://huggingface.co/datasets/bryanphandhy/google-ads-transparency-eu-reach-benchmark

---

## What's Inside This MIT Repo

- `mcp/claude_cursor_mcp.json` — 1-paste **Hosted MCP** configuration connecting **Google Ads + Meta Ads + MX-Verified B2B Leads** directly into Claude Desktop, Cursor, or Windsurf.
- `n8n/weekly_google_linkedin_ads_monitor.json` — 1-click importable **n8n weekly competitor monitor** pulling Google Ads EU Reach every Monday at 9 AM.
- `examples/google_linkedin_ads_intel.py` — Zero-dependency Python 3 script.
- `glama.json` — Ownership verification for the Glama MCP directory.

---

## Quick Start

### 1. Claude Desktop / Cursor MCP (`mcp/claude_cursor_mcp.json`)
```json
{
  "mcpServers": {
    "apexfetch-ad-intel-and-b2b": {
      "url": "https://mcp.apify.com/?actors=apexfetch/google-ads-transparency-scraper,apexfetch/meta-ad-library-winning-ads-scraper,apexfetch/b2b-website-leads-contact-enricher",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### 2. Standby HTTP Instant Brand Lookup (Markdown for AI Agents)
```bash
# Instant Google Ads EU Reach summary
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://apexfetch--google-ads-transparency-scraper.apify.actor/search?query=nike.com&region=DE&maxAds=5&format=md"
```

---

## Complete ApexFetch Studio API & Actor Stack

| Tool | Best For | Access |
| :--- | :--- | :--- |
| **Google Ads Transparency Center API** | Search, YouTube & Shopping ads + EU/EEA surface reach | [Apify](https://apify.com/apexfetch/google-ads-transparency-scraper) · [RapidAPI](https://rapidapi.com/Tr%C3%ADPhanMinh/api/apexfetch-google-ads-transparency-api) |
| **Meta Ad Library & Winning Ads API** | Winning Facebook/IG ads, EU DSA reach & storefront tech | [Apify](https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper) · [RapidAPI](https://rapidapi.com/Tr%C3%ADPhanMinh/api/apexfetch-meta-ad-library-winning-ads-api) |
| **B2B Email MX & Pixel Enricher API** | Chain ad datasets into MX-verified emails & 36 ad pixels | [Apify](https://apify.com/apexfetch/b2b-website-leads-contact-enricher) · [RapidAPI](https://rapidapi.com/Tr%C3%ADPhanMinh/api/apexfetch-b2b-email-mx-enricher-api) |
| **Instagram Reels & TikTok Transcript APIs** | 99-language transcripts, 3s viral hooks & WPM pacing | [RapidAPI](https://rapidapi.com/Tr%C3%ADPhanMinh/api/apexfetch-instagram-reels-transcript-api) · [ZylaLabs](https://zylalabs.com/api-marketplace/other/instagram+reels+transcript+viral+hook+api/16741) |
| **Facebook Video Ads Transcript API** | Transcribe active Meta video ads + 3s spoken hooks & EU reach | [RapidAPI](https://rapidapi.com/Tr%C3%ADPhanMinh/api/apexfetch-facebook-video-ads-transcript-api) · [api.market](https://api.market/store/apexfetch) |
| **YouTube Transcript & Shorts Intel API** | 130+ language transcripts, Viral Outliers, Obsidian MD & RAG chunks | [Apify](https://apify.com/apexfetch/youtube-fast-transcripts-intel) · [RapidAPI](https://rapidapi.com/Tr%C3%ADPhanMinh/api/apexfetch-youtube-transcript-intel-api) |
