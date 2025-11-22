import os
import httpx

def fetch_news(company: str, page_size=5):
    newsapi_key = os.getenv("NEWSAPI_KEY")
    if not newsapi_key:
        return []

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": company,
        "sortBy": "relevancy",
        "pageSize": page_size,
        "apiKey": newsapi_key,
    }

    try:
        r = httpx.get(url, params=params, timeout=15)
        data = r.json()

        articles = data.get("articles", [])
        results = []

        for a in articles:
            results.append({
                "title": a.get("title"),
                "url": a.get("url"),
                "publishedAt": a.get("publishedAt"),
                "text": (a.get("description") or "") + "\n" + (a.get("content") or "")
            })

        return results

    except Exception as e:
        print("NewsAPI error:", e)
        return []
