import streamlit as st
import pandas as pd
import plotly.express as px

from scraper import scrape_texts
from storage import init_db, save_df, load_recent

DB_PATH = "scraper.db"

init_db(DB_PATH)

st.set_page_config(page_title="Web Scraper + Dashboard")
st.title("Web Scraper + Dashboard")

with st.sidebar:
    st.header("Scrape settings")
    default_url = "https://news.ycombinator.com/"
    url = st.text_input("URL", value=default_url)
    selectors = st.text_input("CSS selectors (comma separated)", value="h1,h2,a")
    limit = st.number_input("Recent rows to show", min_value=10, max_value=2000, value=200)

if st.button("Scrape"):
    sel_list = [s.strip() for s in selectors.split(",") if s.strip()]
    try:
        with st.spinner("Scraping..."):
            df = scrape_texts(url, sel_list)
            n = save_df(df, DB_PATH)
            st.success(f"Scraped {len(df)} items — saved {n} rows to DB.")
            if not df.empty:
                st.dataframe(df.head(100))
    except Exception as e:
        st.error(str(e))

st.header("Recent scrapes")
df = load_recent(limit, DB_PATH)
if df.empty:
    st.info("No data yet. Perform a scrape to populate the dashboard.")
else:
    st.dataframe(df[["url", "selector", "text", "scraped_at"]].head(500))
    counts = df["selector"].value_counts().reset_index()
    counts.columns = ["selector", "count"]
    fig = px.bar(counts, x="selector", y="count", title="Element counts")
    st.plotly_chart(fig, use_container_width=True)
