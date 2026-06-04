import requests
import feedparser

GNEWS_API = "https://gnews.io/api/v4/search"
GNEWS_KEY = "YOUR_API_KEY"  # free tier key


def fetch_gnews_headlines(query: str):
    params = {
        "q": query,
        "lang": "en",
        "country": "us",
        "max": 10,
        "apikey": GNEWS_KEY
    }

    r = requests.get(GNEWS_API, params=params)
    data = r.json()

    articles = []
    for a in data.get("articles", []):
        articles.append({
            "title": a.get("title"),
            "description": a.get("description"),
            "url": a.get("url"),
            "source": a.get("source", {}).get("name"),
            "published": a.get("publishedAt")
        })

    return articles


def fetch_rss_headlines(url: str):
    feed = feedparser.parse(url)
    articles = []

    source_title = getattr(feed.feed, "title", "Unknown Source")

    for entry in feed.entries[:10]:
        articles.append({
            "title": entry.title,
            "description": entry.summary if hasattr(entry, "summary") else "",
            "url": entry.link,
            "source": source_title,
            "published": entry.published if hasattr(entry, "published") else ""
        })

    return articles


def get_local_news(state: str):
    query = f"{state} local news"
    gnews = fetch_gnews_headlines(query)

    rss_sources = [
        "https://www.npr.org/rss/rss.php?id=1001",
        "https://feeds.apnews.com/apf-topnews"
    ]

    rss_articles = []
    for url in rss_sources:
        rss_articles.extend(fetch_rss_headlines(url))

    return {
        "state": state.upper(),
        "articles": gnews + rss_articles
    }


def get_national_news():
    gnews = fetch_gnews_headlines("United States")

    rss_sources = [
        "https://www.npr.org/rss/rss.php?id=1001",
        "https://feeds.apnews.com/apf-topnews"
    ]

    rss_articles = []
    for url in rss_sources:
        rss_articles.extend(fetch_rss_headlines(url))

    return {
        "articles": gnews + rss_articles
    }


def get_topic_news(keyword: str):
    gnews = fetch_gnews_headlines(keyword)

    return {
        "keyword": keyword,
        "articles": gnews
    }