# import time
# import json
# from .news_fetcher import fetch_news
# from .clearbit_fetcher import clearbit_lookup
# from .web_fetcher import fetch_company_site
# from .sec_fetcher import fetch_sec_summary
# from .generator import generate_account_plan

# _plan_store = {
#     "company": None,
#     "sections": {},
#     "sources": []
# }

# def sse_event(event: str, data: dict):
#     return f"event: {event}\ndata: {json.dumps(data)}\n\n"

# def start_research_stream(company: str):
#     def gen():
#         yield sse_event("status", {"status": "started", "company": company})
#         time.sleep(0.2)

#         # 1) Clearbit metadata
#         yield sse_event("status", {"status": "resolving_company"})
#         cb = clearbit_lookup(company)

#         if cb:
#             _plan_store["sources"].append({"type": "clearbit", "data": cb})
#             yield sse_event("status", {"status": "clearbit_found", "domain": cb.get("domain")})
#         else:
#             yield sse_event("status", {"status": "clearbit_not_found"})

#         time.sleep(0.2)

#         # 2) NewsAPI
#         yield sse_event("status", {"status": "fetching_news"})
#         news = fetch_news(company)
#         _plan_store["sources"].extend([{"type": "news", "data": n} for n in news])
#         yield sse_event("status", {"status": "news_fetched", "count": len(news)})

#         time.sleep(0.2)

#         # 3) Website scraping
#         domain = cb.get("domain") if cb else company
#         yield sse_event("status", {"status": "fetching_website"})
#         site = fetch_company_site(domain)

#         if site:
#             _plan_store["sources"].append({"type": "website", "data": site})
#             yield sse_event("status", {"status": "website_fetched", "url": site.get("url")})
#         else:
#             yield sse_event("status", {"status": "website_not_found"})

#         time.sleep(0.2)

#         # 4) SEC EDGAR data
#         yield sse_event("status", {"status": "checking_sec"})
#         sec = fetch_sec_summary(company, cb)

#         if sec:
#             _plan_store["sources"].append({"type": "sec", "data": sec})
#             yield sse_event("status", {"status": "sec_found"})
#         else:
#             yield sse_event("status", {"status": "sec_not_found"})

#         time.sleep(0.2)

#         # 5) Conflict detection (HQ)
#         hqs = []
#         for s in _plan_store["sources"]:
#             hq = s.get("data", {}).get("hq")
#             if hq:
#                 hqs.append(hq)

#         uniq = list(set(hqs))
#         if len(uniq) > 1:
#             yield sse_event("conflict", {"attribute": "headquarters", "values": uniq})

#         # 6) Generate plan
#         yield sse_event("status", {"status": "generating_plan"})
#         sections = generate_account_plan(company, _plan_store["sources"])

#         _plan_store["company"] = company
#         _plan_store["sections"] = sections

#         yield sse_event("plan", {"company": company, "plan": sections})
#         yield sse_event("status", {"status": "done"})

#     return gen()

# def get_plan():
#     return _plan_store

# def edit_plan(section: str, content: str):
#     _plan_store["sections"][section] = {"content": content, "edited": True}



import time
import json
from .news_fetcher import fetch_news
from .clearbit_fetcher import clearbit_lookup
from .web_fetcher import fetch_company_site
from .sec_fetcher import fetch_sec_summary
from .generator import generate_account_plan

_plan_store = {
    "company": None,
    "sections": {},
    "sources": []
}


def sse_event(event: str, data: dict):
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"


def _normalize_sections(raw_sections):
    """
    Normalize a returned 'raw_sections' into a dict:
      { section_key: { "content": "<string>" }, ... }
    Supports:
      - raw string
      - list (-> joined)
      - dict with 'content' already
      - dict/other -> JSON-stringified
    """
    if not raw_sections:
        return {}

    normalized = {}
    for k, v in raw_sections.items():
        if v is None:
            normalized[k] = {"content": ""}
            continue

        # If already a dict with 'content'
        if isinstance(v, dict) and "content" in v:
            content = v.get("content") or ""
            # If content itself is list -> join
            if isinstance(content, list):
                normalized[k] = {"content": "\n\n".join(str(x) for x in content)}
            else:
                normalized[k] = {"content": str(content)}
            continue

        # If it's a list -> join
        if isinstance(v, list):
            try:
                normalized[k] = {"content": "\n\n".join(str(x) for x in v)}
            except Exception:
                normalized[k] = {"content": json.dumps(v)}
            continue

        # If it's a string
        if isinstance(v, str):
            normalized[k] = {"content": v}
            continue

        # fallback: try to stringify object
        try:
            normalized[k] = {"content": json.dumps(v, indent=2)}
        except Exception:
            normalized[k] = {"content": str(v)}

    return normalized


def start_research_stream(company: str):
    def gen():
        yield sse_event("status", {"status": "started", "company": company})
        time.sleep(0.2)

        # 1) Clearbit metadata
        yield sse_event("status", {"status": "resolving_company"})
        cb = clearbit_lookup(company)

        if cb:
            _plan_store["sources"].append({"type": "clearbit", "data": cb})
            yield sse_event("status", {"status": "clearbit_found", "domain": cb.get("domain")})
        else:
            yield sse_event("status", {"status": "clearbit_not_found"})

        time.sleep(0.2)

        # 2) NewsAPI
        yield sse_event("status", {"status": "fetching_news"})
        news = fetch_news(company)
        _plan_store["sources"].extend([{"type": "news", "data": n} for n in news])
        yield sse_event("status", {"status": "news_fetched", "count": len(news)})

        time.sleep(0.2)

        # 3) Website scraping
        domain = cb.get("domain") if cb else company
        yield sse_event("status", {"status": "fetching_website"})
        site = fetch_company_site(domain)

        if site:
            _plan_store["sources"].append({"type": "website", "data": site})
            yield sse_event("status", {"status": "website_fetched", "url": site.get("url")})
        else:
            yield sse_event("status", {"status": "website_not_found"})

        time.sleep(0.2)

        # 4) SEC EDGAR data
        yield sse_event("status", {"status": "checking_sec"})
        sec = fetch_sec_summary(company, cb)

        if sec:
            _plan_store["sources"].append({"type": "sec", "data": sec})
            yield sse_event("status", {"status": "sec_found"})
        else:
            yield sse_event("status", {"status": "sec_not_found"})

        time.sleep(0.2)

        # 5) Conflict detection (HQ)
        hqs = []
        for s in _plan_store["sources"]:
            hq = s.get("data", {}).get("hq")
            if hq:
                hqs.append(hq)

        uniq = list(set(hqs))
        if len(uniq) > 1:
            yield sse_event("conflict", {"attribute": "headquarters", "values": uniq})

        # 6) Generate plan
        yield sse_event("status", {"status": "generating_plan"})
        raw_sections = generate_account_plan(company, _plan_store["sources"])

        # Normalize sections so UI always receives {section: {content: "<string>"}}
        normalized = _normalize_sections(raw_sections)

        _plan_store["company"] = company
        _plan_store["sections"] = normalized

        # Emit normalized plan in SSE
        yield sse_event("plan", {"company": company, "plan": normalized})
        yield sse_event("status", {"status": "done"})

    return gen()


def get_plan():
    return _plan_store


def edit_plan(section: str, content: str):
    _plan_store["sections"][section] = {"content": content, "edited": True}
