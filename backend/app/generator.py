import os
import json
import re
from typing import List
import google.generativeai as genai


def _get_gemini_key():
    """Get and configure Gemini API key lazily."""
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        genai.configure(api_key=api_key)
    return api_key


def assemble_passages(sources: List[dict]):
    """Convert fetched data into a textual form suitable for prompting."""
    parts = []
    for s in sources:
        t = s.get("type")
        d = s.get("data")

        if not d:
            continue

        if t == "news":
            parts.append(
                f"""
NEWS ARTICLE
Title: {d.get('title')}
URL: {d.get('url')}
Published: {d.get('publishedAt')}
Content:
{d.get('text')}
"""
            )

        elif t == "clearbit":
            parts.append(
                f"""
CLEARBIT DATA
Name: {d.get('name')}
Domain: {d.get('domain')}
HQ: {d.get('hq')}
Description: {d.get('description')}
"""
            )

        elif t == "website":
            parts.append(
                f"""
WEBSITE SCRAPE
URL: {d.get('url')}
Extracted text:
{d.get('text')}
"""
            )

        elif t == "sec":
            parts.append(
                f"""
SEC FILING
Company: {d.get('companyName')}
CIK: {d.get('cik')}
"""
            )

    return "\n\n".join(parts)


def generate_account_plan(company: str, sources: List[dict]):
    """
    Generate a DYNAMIC account plan using Gemini.
    
    Only includes sections with meaningful content found in sources.
    Skips sections where no relevant information is available.
    Returns natural language summary of what was discovered.
    """

    passages = assemble_passages(sources)

    # Get API key lazily
    gemini_api_key = _get_gemini_key()

    # If no Gemini key, return simple fallback
    if not gemini_api_key:
        return {
            "Company Summary": {"content": f"{company} – research data gathered but Gemini unavailable for analysis."},
        }

    # Dynamic prompt - ask Gemini to intelligently select sections based on available data
    prompt = f"""
You are an enterprise research analyst creating a company research report.

Based ONLY on the information provided in the passages, generate a JSON object with only the sections 
where you have meaningful, factual information. Skip any section if there's no concrete data about it.

IMPORTANT RULES:
1. DO NOT force sections. Only include sections you can meaningfully populate.
2. Use section names appropriate to what you found (be creative and descriptive).
3. If a typical section (contacts, pain points, tech stack, competitors) has no data → SKIP IT.
4. Each section should have a "content" field with natural language description.
5. Always include an "Overview" section if you have any information.
6. Return ONLY valid JSON. No markdown blocks, no explanations.

EXAMPLES OF DYNAMIC SECTIONS (choose what applies):
- "Overview" (always include if data exists)
- "Key Findings" (summary of important discoveries)
- "Recent News & Updates" (if news articles found)
- "Business Details" (from Clearbit/website)
- "Technology Stack" (if website/news mentions tech)
- "Market Competitors" (if competitors mentioned)
- "Financial Information" (if SEC/news has financials)
- "Leadership & Contacts" (if people mentioned)
- "Industry Focus" (if industry identified)
- "Geographic Presence" (if HQ/locations mentioned)
- "Key Products/Services" (if mentioned in sources)

COMPANY: {company}

PASSAGES:
{passages}
"""

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)

        text = response.text.strip()

        # Remove markdown code blocks if present
        if text.startswith("```"):
            # Find the JSON content between code blocks
            json_match = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL)
            if json_match:
                text = json_match.group(1).strip()

        # Try to parse JSON
        try:
            result = json.loads(text)
            
            # Validate that we have at least some content
            if not result or len(result) == 0:
                return {
                    "Overview": {"content": f"Research completed for {company}. Limited information available in sources."},
                }
            
            return result
            
        except json.JSONDecodeError as e:
            # If JSON parsing fails, wrap the response as a natural summary
            print(f"Failed to parse JSON response: {e}")
            print(f"Raw text: {text[:300]}")
            return {
                "Research Summary": {"content": text},
            }

    except Exception as e:
        print(f"Gemini generation failed: {e}")
        
        # Graceful fallback - return what we have
        return {
            "Overview": {"content": f"Research completed for {company}. Unable to generate detailed analysis."},
            "Data Sources": {"content": f"Collected information from {len(sources)} sources."},
        }
