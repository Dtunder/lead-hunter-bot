import os
import sys

# Ensure src/ modules are found
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.scraper_engine import fetch_page
from src.data_extractor import extract_leads
from src.deduplicator import deduplicate
from src.enricher import enrich_leads
from src.exporter import prepare_dataframe

def run_demo():
    print("--- LeadHunter-Bot Demo ---")

    # Enforce mock behavior for the demo
    os.environ['MOCK_SCRAPER'] = 'true'
    url = "http://example.com/demo-page"

    print(f"Fetching mock page for {url}...")
    html = fetch_page(url)

    if not html:
        print("Error: No HTML returned.")
        sys.exit(1)

    print("Extracting leads...")
    raw_leads = extract_leads(html, url)
    print(f"  Extracted {len(raw_leads)} raw leads.")

    print("Enriching leads...")
    enriched = enrich_leads(raw_leads)

    print("Deduplicating leads...")
    unique_leads, dup_count = deduplicate(enriched)
    print(f"  Removed {dup_count} duplicates.")

    print("Preparing final data and calculating quality scores...")
    df = prepare_dataframe(unique_leads)

    print("\n--- Summary ---")
    print(f"Total Unique Leads: {len(unique_leads)}")
    print(df[['company_name', 'email', 'quality_score', 'industry']].head(5).to_string())
    print("\nDemo completed successfully.")

if __name__ == "__main__":
    run_demo()
