# Web Scraper + Dashboard

Simple Python project that scrapes text elements from a URL, stores results in SQLite, and provides a Streamlit dashboard to inspect results.

Quick start

1. Create a virtual environment and activate it.

```bash
python -m venv .venv
# On macOS / Linux
source .venv/bin/activate
# On Windows PowerShell
. .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Make sure you are in the project folder, then run the app:

```bash
Set-Location C:\web_scraper
.\run.ps1
```

3. Enter a URL and CSS selectors to scrape, then click "Scrape".

Notes
- The project uses `requests` + `beautifulsoup4` for scraping, `pandas` for data handling and `streamlit` + `plotly` for the dashboard.
- If PowerShell picks up MSYS Python, use `.
un.ps1` so the project runs with the Windows Python instead.
