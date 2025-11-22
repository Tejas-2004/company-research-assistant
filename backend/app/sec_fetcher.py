import httpx

def fetch_sec_summary(company: str, clearbit_data=None):
    try:
        url = "https://efts.sec.gov/LATEST/search-index"
        payload = {
            "keys": company,
            "entityName": company,
            "start": 0,
            "count": 5
        }

        r = httpx.post(url, json=payload, timeout=15)
        if r.status_code != 200:
            return None

        data = r.json()
        hits = data.get("hits", {}).get("hits", [])

        if not hits:
            return None

        source = hits[0].get("_source", {})

        return {
            "companyName": source.get("entityName"),
            "cik": source.get("cik"),
            "summary": source,
        }

    except Exception as e:
        print("SEC error:", e)
        return None
