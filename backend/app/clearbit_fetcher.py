import os
import httpx

def clearbit_lookup(company: str):
    clearbit_key = os.getenv("CLEARBIT_KEY")
    if not clearbit_key:
        return None

    try:
        auto_url = f"https://autocomplete.clearbit.com/v1/companies/suggest?query={company}"
        suggestions = httpx.get(auto_url, timeout=10).json()

        if not suggestions:
            return None

        domain = suggestions[0].get("domain")
        if not domain:
            return None

        company_url = f"https://company.clearbit.com/v2/companies/find?domain={domain}"
        headers = {"Authorization": f"Bearer {clearbit_key}"}

        res = httpx.get(company_url, headers=headers, timeout=10)
        if res.status_code != 200:
            return None

        data = res.json()
        return {
            "name": data.get("name"),
            "domain": data.get("domain"),
            "description": data.get("description"),
            "hq": data.get("geo", {}).get("country"),
            "metrics": data.get("metrics"),
        }

    except Exception as e:
        print("Clearbit error:", e)
        return None
