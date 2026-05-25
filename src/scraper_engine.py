import os
import random
import time
from playwright.sync_api import sync_playwright

USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/114.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:109.0) Gecko/20100101 Firefox/114.0',
]

def fetch_page(url: str) -> str:
    use_mock = os.getenv('MOCK_SCRAPER', 'true').lower() == 'true'

    if use_mock:
        # Load a mock page. We can map URL to a specific mock page or pick randomly.
        # For our tests, let's map based on hash or just randomly pick one if not specifically requested.
        # If url contains "page1", "page2", or "page3", we load that specific one.
        mock_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'mock_pages')

        if 'page1' in url:
            mock_file = 'page1.html'
        elif 'page2' in url:
            mock_file = 'page2.html'
        elif 'page3' in url:
            mock_file = 'page3.html'
        else:
            mock_files = [f for f in os.listdir(mock_dir) if f.endswith('.html')]
            mock_file = random.choice(mock_files) if mock_files else None

        if mock_file:
            path = os.path.join(mock_dir, mock_file)
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        return ""

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        user_agent = random.choice(USER_AGENTS)
        context = browser.new_context(user_agent=user_agent)
        page = context.new_page()

        try:
            page.goto(url, wait_until='domcontentloaded', timeout=30000)
            # Add a small random delay to mimic human behavior
            time.sleep(random.uniform(1, 3))
            html = page.content()
            return html
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return ""
        finally:
            browser.close()
