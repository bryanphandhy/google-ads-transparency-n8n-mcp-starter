"""Zero-dependency Python example: pull Google Ads Transparency + LinkedIn Ad Library EU Reach & B2B Targeting."""
from __future__ import annotations

import json
import os
import urllib.request

APIFY_TOKEN = os.environ.get("APIFY_TOKEN", "YOUR_APIFY_TOKEN")


def run_actor_sync(actor_slug: str, payload: dict) -> list[dict]:
    url = f"https://api.apify.com/v2/acts/{actor_slug}/run-sync-get-dataset-items?token={APIFY_TOKEN}&memory=256"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    print("1. Fetching Google Ads Transparency EU/EEA Reach (nike.com, DE)...")
    g_ads = run_actor_sync(
        "apexfetch~google-ads-transparency-scraper",
        {"query": "nike.com", "region": "DE", "maxAds": 5, "includeEuReachAndTargeting": True},
    )
    for ad in g_ads[:5]:
        print(
            f"  [Google] {ad.get('advertiserName')} | {ad.get('adFormat')} | "
            f"{ad.get('daysRunning')}d | EU Mid: {ad.get('totalEuImpressionsMid')} | "
            f"Surfaces: {ad.get('surfacesActive')}"
        )

    print("\n2. Fetching LinkedIn Ad Library EU Impressions & B2B Targeting (Stripe, DE)...")
    li_ads = run_actor_sync(
        "apexfetch~linkedin-ad-library-scraper",
        {"query": "Stripe", "countries": "DE", "dateOption": "last-30-days", "maxAds": 5, "includeEuReachAndTargeting": True},
    )
    for ad in li_ads[:5]:
        print(
            f"  [LinkedIn] {ad.get('advertiserName')} | {ad.get('adFormat')} | "
            f"{ad.get('daysRunning')}d | Impressions: {ad.get('totalImpressionsRaw')} | "
            f"Targeting: {ad.get('targetingTargeted')} | Domain: {ad.get('landingDomain')}"
        )


if __name__ == "__main__":
    main()
