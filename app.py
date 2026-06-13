import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="Global News Dashboard",
    page_icon="📰",
    layout="wide"
)

# Read API key from secrets.toml
API_KEY = st.secrets["NEWS_API_KEY"]

BASE_URL = "https://newsapi.org/v2/top-headlines"

# Sidebar
st.sidebar.title("News Filters")

countries = {
    "India": "in",
    "United States": "us",
    "United Kingdom": "gb",
    "Australia": "au",
    "Canada": "ca",
    "Germany": "de",
    "France": "fr",
    "Japan": "jp"
}

country_name = st.sidebar.selectbox(
    "Select Country",
    list(countries.keys())
)

country = countries[country_name]

category = st.sidebar.selectbox(
    "Category",
    [
        "general",
        "business",
        "entertainment",
        "health",
        "science",
        "sports",
        "technology"
    ]
)

keyword = st.sidebar.text_input(
    "Search Keywords"
)

num_articles = st.sidebar.slider(
    "Number of Articles",
    5,
    50,
    15
)

def fetch_news():
    params = {
        "apiKey": API_KEY,
        "country": country,
        "category": category,
        "pageSize": num_articles
    }

    if keyword:
        params["q"] = keyword

    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()
    return response.json()

st.title("📰 Global News Dashboard")

if st.button("Refresh News"):
    st.rerun()

try:
    data = fetch_news()

    if data["status"] == "ok":
        for article in data["articles"]:

            st.subheader(article.get("title", "No Title"))

            source = article.get("source", {}).get(
                "name",
                "Unknown Source"
            )

            st.caption(f"Source: {source}")

            if article.get("urlToImage"):
                st.image(
                    article["urlToImage"],
                    use_container_width=True
                )

            st.write(
                article.get(
                    "description",
                    "No description available."
                )
            )

            st.link_button(
                "Read Full Article",
                article["url"]
            )

            st.divider()

except Exception as e:
    st.error(f"Error: {e}")