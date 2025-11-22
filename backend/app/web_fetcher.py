import httpx
from bs4 import BeautifulSoup
import re

def guess_domain(name: str):
    return name.lower().replace(" ", "") + ".com"

def fetch_company_site(domain_or_name: str):
    domain = domain_or_name if "." in domain_or_name else guess_domain(domain_or_name)

    urls = [
        f"https://{domain}",
        f"https://www.{domain}",
    ]

    for url in urls:
        try:
            r = httpx.get(url, timeout=10)
            if r.status_code != 200:
                continue

            soup = BeautifulSoup(r.text, "lxml")
            text = " ".join(p.get_text(strip=True) for p in soup.find_all("p"))[:5000]

            hq_match = re.search(
                r"Head(?:quarter|quarters)[\s:,-]*([A-Za-z0-9 ,\-]+)", r.text, re.I
            )

            return {
                "url": url,
                "text": text,
                "hq": hq_match.group(1).strip() if hq_match else None,
            }

        except Exception:
            continue

    return None
