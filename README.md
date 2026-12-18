# B2B Website Email, Phone, Ad-Pixel & Tech Stack Enricher CLI (Python + Apify)

Enrich a CSV of business websites — or any existing **Apify Dataset ID** (Google Maps, Yelp, Thumbtack, Google Local Services Ads) — with **ranked emails**, **live DNS MX inbox providers** (`Google Workspace`, `Microsoft 365`, `Zoho`), **unique phones**, **deduplicated socials**, **Meta/Google/TikTok ad pixels**, **CRM/Shopify tech stacks**, and **live-chat / booking audit flags**.

Powered by **[B2B Website Email, Phone, Ad-Pixel & Tech Stack Enricher](https://apify.com/devil_port369-owner/website-contact-tech-enricher)** on Apify (`From $2.00 / 1,000 websites`).

## Quick Start

```bash
pip install -r requirements.txt
export APIFY_TOKEN="apify_api_..."

# 1. Enrich a CSV of domains/websites
python enrich_websites.py --input sample_input.csv --output enriched.csv

# 2. Enrich an existing Apify Dataset ID (Google Maps, Yelp, Thumbtack, Google LSA) in 1 click
python enrich_websites.py --dataset-id YOUR_DATASET_ID --output enriched_gmaps.csv --only-with-email
```

## Example Output Columns
- `domain`, `website`, `email`, `emails`, `email_type` (`personal` / `role` / `free`)
- `has_valid_mx`, `mx_domain`, `email_provider` (`Google Workspace`, `Microsoft 365`, `Zoho Mail`, etc.)
- `phone`, `phones`, `social_links` (`[{"instagram": "https://..."}]`)
- `is_running_ads`, `ad_pixels` (`Meta Pixel`, `Google Ads`, `TikTok Pixel`, `CallRail`, `GA4`, `GTM`)
- `crm_and_tools` (`GoHighLevel`, `ServiceTitan`, `Housecall Pro`, `HubSpot`, `Klaviyo`, `Podium`)
- `cms_platform` (`Shopify`, `WordPress`, `Wix`, `Webflow`), `has_live_chat`, `has_online_booking`, `has_ssl`, `load_time_ms`

## Full DataFusionX Lead-Gen Stack on Apify
- **[B2B Website Email, Phone, Ad-Pixel & Tech Stack Enricher](https://apify.com/devil_port369-owner/website-contact-tech-enricher)**
- **[Google Local Services Ads Scraper](https://apify.com/devil_port369-owner/google-local-services-ads-scraper)**
- **[Thumbtack Lead Scraper](https://apify.com/devil_port369-owner/thumbtack-lead-scraper)**
- **[Yelp Business Scraper](https://apify.com/devil_port369-owner/yelp)**
- **[Bulk Email Verifier & Deliverability Checker](https://apify.com/devil_port369-owner/email-verifier)** (`$0.95 / 1K` SMTP & catch-all verification)
