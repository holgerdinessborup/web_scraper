import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_texts(url, selectors=None, timeout=10):
    """Scrape text elements from `url` for given CSS selectors.

    Returns a pandas.DataFrame with columns: `url`, `selector`, `text`, `scraped_at`.
    """
    resp = requests.get(url, timeout=timeout)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    if selectors is None:
        selectors = ["h1", "h2", "h3", "p", "a"]

    rows = []
    for sel in selectors:
        for el in soup.select(sel):
            text = el.get_text(separator=" ", strip=True)
            if text:
                rows.append({
                    "url": url,
                    "selector": sel,
                    "text": text,
                    "scraped_at": datetime.utcnow().isoformat(),
                })

    df = pd.DataFrame(rows)
    return df

if __name__ == "__main__":
    import sys
    url = sys.argv[1] if len(sys.argv) > 1 else "https://news.ycombinator.com/"
    df = scrape_texts(url)
    print(df.head())
