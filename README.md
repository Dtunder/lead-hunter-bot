# LeadHunter-Bot MVP

LeadHunter-Bot is an automated B2B lead generation scraper. It targets sales teams and agencies, offering a reliable way to extract company data from directories and websites. The tool utilizes Playwright for scraping, deduplicates leads based on email and normalized domains, enriches data, calculates a quality score, and exports the results to CSV or Excel via a Streamlit user interface.

## Installation

1. Make sure you have Python installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

## Usage

Start the Streamlit application to use the UI:

```bash
streamlit run app.py
```
This will open the application in your browser. Enter the target URL, click "Scrape Leads", and wait for the results. You can then filter by quality score and download the data.

## Running Tests

To run the test suite (which defaults to using mock files instead of live scraping):

```bash
PYTHONPATH=. MOCK_SCRAPER=true pytest tests/
```

## Environment Variables / Configuration

The application behavior can be controlled using the following environment variables:

- `MOCK_SCRAPER`: (Default: `false` in production, `true` in tests) If set to `true`, the scraper will load mock HTML files from `data/mock_pages/` instead of fetching live web pages.
- `USE_PROXIES`: (Default: `false`) If set to `true`, enables proxy usage for the Playwright scraper. (Not fully implemented in the MVP beyond the flag constraint, but reserved for future functionality).
