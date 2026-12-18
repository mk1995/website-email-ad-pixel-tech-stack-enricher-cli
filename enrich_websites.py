#!/usr/bin/env python3
"""Enrich CSV website lists or Apify Dataset IDs via devil_port369-owner/website-contact-tech-enricher."""

import argparse
import csv
import json
import os
import sys
from pathlib import Path
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/website-contact-tech-enricher"


def load_urls_from_csv(path: str) -> list[str]:
    urls: list[str] = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            for col in ("website", "url", "domain", "Website", "URL", "Domain"):
                val = (row.get(col) or "").strip()
                if val:
                    urls.append(val)
                    break
    return urls


def main() -> None:
    p = argparse.ArgumentParser(description="Enrich business websites with emails, MX providers, ad pixels & CRM stack.")
    p.add_argument("--input", help="Path to CSV with a website/url/domain column")
    p.add_argument("--dataset-id", help="Existing Apify Dataset ID (Google Maps, Yelp, Thumbtack, Google LSA)")
    p.add_argument("--output", default="enriched_websites.csv", help="Output CSV path")
    p.add_argument("--only-with-email", action="store_true", help="Keep only rows where an email was found")
    p.add_argument("--only-running-ads", action="store_true", help="Keep only sites running Meta/Google/TikTok ad pixels")
    p.add_argument("--only-missing-chat", action="store_true", help="Keep only sites without live chat")
    p.add_argument("--use-proxy-fallback", action="store_true", help="Enable anti-bot bypass for 403/429 sites")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN environment variable first.")
    if not args.input and not args.dataset_id:
        sys.exit("Provide --input <file.csv> and/or --dataset-id <apify_dataset_id>.")

    run_input = {
        "urls": load_urls_from_csv(args.input) if args.input else [],
        "datasetId": args.dataset_id or "",
        "keepOriginalFields": True,
        "maxSubpages": 2,
        "checkMxRecords": True,
        "onlyWithEmail": args.only_with_email,
        "onlyRunningAds": args.only_running_ads,
        "onlyMissingLiveChat": args.only_missing_chat,
        "useProxyFallback": args.use_proxy_fallback,
    }

    client = ApifyClient(token)
    print(f"Running {ACTOR_ID}...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    if not items:
        print("No enriched rows returned.")
        return

    fieldnames = list(dict.fromkeys(k for row in items for k in row.keys()))
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in items:
            flat = {k: (json.dumps(v) if isinstance(v, (list, dict)) else v) for k, v in row.items()}
            w.writerow(flat)
    print(f"Saved {len(items)} enriched rows to {Path(args.output).resolve()}")


if __name__ == "__main__":
    main()
