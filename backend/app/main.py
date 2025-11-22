import os
import json
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import google.generativeai as genai
from .orchestrator import start_research_stream, get_plan, edit_plan

# Load environment variables from .env file
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Configure Gemini for natural language extraction
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def extract_company_from_natural_language(text: str):
    """
    Uses Gemini to intelligently extract company name from natural language queries.
    
    Examples:
    - "Research Tesla's recent announcements" -> "Tesla"
    - "What do you know about Google?" -> "Google"
    - "Tell me about Apple's competitors" -> "Apple"
    - "Can you find information on Amazon?" -> "Amazon"
    
    Args:
        text: User's natural language query
        
    Returns:
        dict with keys:
        - company: str (company name) or None
        - scope: str (research intent) or None
        - error: str (error message) or None
    """
    text = (text or "").strip()
    if not text:
        return {"company": None, "scope": None, "error": "Empty query"}

    # If Gemini available, use it for intelligent extraction
    if GEMINI_API_KEY:
        try:
            prompt = f"""
You are an expert at extracting company information from user queries.

Your task: Extract the PRIMARY COMPANY NAME and the USER'S RESEARCH INTENT from the message.

Return a JSON object with:
- company: The company name (just the name, e.g., "Tesla", "Google", "Amazon"), or null if not found
- scope: A short phrase describing what the user wants to know (e.g., "recent news", "competitors", "financial health", "technology stack"), or null

IMPORTANT RULES:
1. Extract ONLY the company name being researched, not other companies mentioned
2. Be case-sensitive for proper names
3. If multiple companies mentioned, extract the PRIMARY one
4. Scope should be concise and specific

User query:
"{text}"

Return ONLY valid JSON, no explanations.
"""
            model = genai.GenerativeModel("gemini-2.5-flash")
            response = model.generate_content(prompt)
            response_text = response.text.strip()

            # Try to parse JSON response
            try:
                # Handle markdown code blocks if present
                if response_text.startswith("```"):
                    import re
                    json_match = re.search(r"```(?:json)?\s*(.*?)\s*```", response_text, re.DOTALL)
                    if json_match:
                        response_text = json_match.group(1).strip()
                
                parsed = json.loads(response_text)
                company = parsed.get("company")
                scope = parsed.get("scope")
                
                # Sanitize strings
                if isinstance(company, str):
                    company = company.strip()
                    company = company or None
                    
                if isinstance(scope, str):
                    scope = scope.strip()
                    scope = scope or None
                
                return {
                    "company": company,
                    "scope": scope,
                    "error": None
                }
            except json.JSONDecodeError as e:
                # If JSON parsing fails, try simple extraction
                print(f"JSON parsing failed: {e}")
                return _fallback_extraction(text)
                
        except Exception as e:
            print(f"Gemini extraction failed: {e}")
            return _fallback_extraction(text)
    
    # If Gemini not available, use fallback
    return _fallback_extraction(text)


def _fallback_extraction(text: str):
    """
    Fallback heuristic-based company extraction when Gemini is unavailable.
    """
    lower_text = text.lower()
    
    # Common research markers
    markers = [
        "research", "about", "on", "check", "find", "tell me about",
        "look into", "analyze", "investigate", "study", "review",
        "information on", "details about", "learn about"
    ]
    
    # Try to extract after common markers
    for marker in markers:
        if marker in lower_text:
            parts = lower_text.split(marker, 1)
            if len(parts) > 1:
                extracted = parts[1].strip()
                # Remove common punctuation and words
                extracted = extracted.strip(" ?.!,;:")
                # Take first 1-3 words (most company names are 1-3 words)
                tokens = extracted.split()[:3]
                company = " ".join(tokens).strip()
                if company and len(company) > 2:  # Must be reasonable length
                    return {
                        "company": company,
                        "scope": None,
                        "error": None
                    }
    
    # If message is short (likely just company name)
    tokens = text.split()
    if len(tokens) <= 3 and len(tokens) > 0:
        # Check if it looks like a company name (capitalized)
        if tokens[0][0].isupper():
            return {
                "company": text.strip(),
                "scope": None,
                "error": None
            }
    
    return {
        "company": None,
        "scope": None,
        "error": "Could not extract company name from query"
    }


@app.post("/research")
async def research(request: Request):
    """
    Research endpoint that accepts either:
    1. { "company": "Tesla" } - Direct company name
    2. { "text": "Tell me about Google's competitors" } - Natural language query
    
    If text is provided, Gemini intelligently extracts the company name.
    Streams real-time SSE events as research progresses.
    """
    payload = await request.json()
    company = payload.get("company")
    text = payload.get("text")

    # Need either company or text
    if not company and not text:
        return JSONResponse(
            {"error": "Either 'company' or 'text' field is required"},
            status_code=400
        )

    # If text provided, extract company using Gemini
    if text and not company:
        extraction = extract_company_from_natural_language(text)
        company = extraction.get("company")
        scope = extraction.get("scope")
        error = extraction.get("error")
        
        # If extraction failed, return error
        if not company:
            return JSONResponse(
                {"error": error or "Could not extract company name from query"},
                status_code=400
            )
        
        # Optionally log the scope for future use
        if scope:
            print(f"Extracted company: {company}, Scope: {scope}")

    # Start the research stream with extracted/provided company
    generator = start_research_stream(company)
    return StreamingResponse(generator, media_type="text/event-stream")

@app.get("/plan")
async def plan():
    return JSONResponse(get_plan())

@app.post("/plan/edit")
async def plan_edit(payload: dict):
    section = payload.get("section")
    content = payload.get("content")

    if not section:
        return JSONResponse({"error": "section required"}, status_code=400)

    edit_plan(section, content)
    return JSONResponse({"ok": True})
