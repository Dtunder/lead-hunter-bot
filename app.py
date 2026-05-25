import streamlit as st
import os
import pandas as pd
from src.scraper_engine import fetch_page
from src.data_extractor import extract_leads
from src.deduplicator import deduplicate
from src.enricher import enrich_leads
from src.exporter import prepare_dataframe, to_csv, to_excel

st.set_page_config(page_title="LeadHunter-Bot MVP", layout="wide")

st.title("LeadHunter-Bot MVP")
st.markdown("Automated B2B lead generation scraper.")

url_input = st.text_input("Enter target URL to scrape:", "http://example.com/directory")

if st.button("Scrape Leads"):
    with st.spinner("Fetching page..."):
        html = fetch_page(url_input)

    if not html:
        st.error("Failed to fetch the page or page is empty.")
    else:
        with st.spinner("Extracting leads..."):
            raw_leads = extract_leads(html, url_input)

        if not raw_leads:
            st.warning("No leads found on the page.")
        else:
            with st.spinner("Processing data..."):
                enriched = enrich_leads(raw_leads)
                unique_leads, dup_count = deduplicate(enriched)

            st.success(f"Scraping complete! Found {len(unique_leads)} unique leads. Removed {dup_count} duplicates.")

            df = prepare_dataframe(unique_leads)

            # Simple Filter
            min_score = st.slider("Filter by Minimum Quality Score", 0, 100, 0, 20)
            filtered_df = df[df['quality_score'] >= min_score]

            st.dataframe(filtered_df)

            col1, col2 = st.columns(2)

            with col1:
                csv_path = "export.csv"
                filtered_leads = filtered_df.to_dict('records')
                to_csv(filtered_leads, csv_path)
                with open(csv_path, "rb") as f:
                    st.download_button("Download CSV", f, file_name="leads.csv", mime="text/csv")

            with col2:
                excel_path = "export.xlsx"
                to_excel(filtered_leads, excel_path)
                with open(excel_path, "rb") as f:
                    st.download_button("Download Excel", f, file_name="leads.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
