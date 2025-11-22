# Company Research Assistant 🔍

An interactive AI-powered conversational agent that researches companies through natural language and generates dynamic account plans. Built with FastAPI, React, and Google Gemini AI.

---

## 📋 Table of Contents

1. [Quick Start](#quick-start)
2. [Prerequisites](#prerequisites)
3. [Project Setup](#project-setup)
4. [Backend Setup](#backend-setup)
5. [Frontend Setup](#frontend-setup)
6. [Running the Application](#running-the-application)
7. [Backend Architecture](#backend-architecture)
8. [API Endpoints](#api-endpoints)
9. [Data Sources](#data-sources)
10. [Features](#features)
11. [Troubleshooting](#troubleshooting)

---

## 🚀 Quick Start

### One-Minute Setup

```bash
# Clone/navigate to project
cd company-research-assistant

# Backend
cd backend
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
echo "GEMINI_API_KEY=your_key" > .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

**Access:** http://localhost:5173

---

## 📦 Prerequisites

### Required

- **Python 3.10+** - Download from [python.org](https://www.python.org/)
- **Node.js 16+** - Download from [nodejs.org](https://nodejs.org/)
- **Git** - Download from [git-scm.com](https://git-scm.com/)

### API Keys Required

1. **Google Gemini API Key** (Free tier available)

   - Visit: https://aistudio.google.com/app/apikeys
   - Create new API key
   - Copy and save safely

2. **NewsAPI Key** (Free tier: 100 requests/day)

   - Visit: https://newsapi.org
   - Sign up for free
   - Get API key

3. **Clearbit API Key** (Optional, Free tier limited)
   - Visit: https://clearbit.com
   - Sign up
   - Get API key

### Verify Installation

```bash
# Check Python
python --version  # Should be 3.10+

# Check Node
node --version  # Should be 16+

# Check npm
npm --version
```

---

## 🔧 Project Setup

### 1. Clone the Repository

```bash
cd "F:\Programming\Nishki Project"
# Already cloned - navigate to the project
cd company-research-assistant
```

### 2. Verify Project Structure

```
company-research-assistant/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app & endpoints
│   │   ├── orchestrator.py       # Research pipeline
│   │   ├── generator.py          # AI plan generation
│   │   ├── news_fetcher.py       # NewsAPI integration
│   │   ├── clearbit_fetcher.py   # Clearbit lookup
│   │   ├── web_fetcher.py        # Website scraping
│   │   ├── sec_fetcher.py        # SEC EDGAR lookup
│   │   └── utils/
│   │       └── helpers.py        # Helper functions
│   ├── requirements.txt          # Python dependencies
│   ├── Dockerfile               # Docker config
│   └── .env                     # Environment variables
├── frontend/
│   ├── src/
│   │   ├── App.jsx              # Main React component
│   │   ├── main.jsx             # Entry point
│   │   └── styles.css           # Styling
│   ├── package.json             # Node dependencies
│   ├── vite.config.js           # Vite config
│   └── Dockerfile               # Docker config
├── docker-compose.yml           # Docker compose config
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

---

## 🐍 Backend Setup

### Step 1: Navigate to Backend

```bash
cd backend
```

### Step 2: Create Virtual Environment

```bash
# Create venv
python -m venv .venv

# Activate venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1

# Windows Command Prompt:
.venv\Scripts\activate

# macOS/Linux:
source .venv/bin/activate
```

**Verify:** Prompt should show `(.venv)` prefix

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**What gets installed:**

- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `google-generativeai` - Gemini API SDK
- `httpx` - Async HTTP client
- `beautifulsoup4` - Web scraping
- `python-dotenv` - Environment variable loading

### Step 4: Configure Environment Variables

```bash
# Create .env file in backend/ directory
# On Windows:
type nul > .env

# Add these lines:
GEMINI_API_KEY=your_gemini_api_key_here
NEWSAPI_KEY=your_newsapi_key_here
CLEARBIT_KEY=your_clearbit_key_here  # Optional
```

**File location:** `backend/.env`

**Example:**

```
GEMINI_API_KEY=AIzaSyDxxx...
NEWSAPI_KEY=3a2b1c0d...
CLEARBIT_KEY=sk_live_xxx...
```

### Step 5: Test Backend

```bash
# Run verification script
python verify_setup.py

# Expected output:
# ✓ Environment variables loaded
# ✓ Dependencies available
# ✓ App imports successfully
```

---

## 🎨 Frontend Setup

### Step 1: Navigate to Frontend

```bash
cd frontend
```

### Step 2: Install Dependencies

```bash
npm install
```

**What gets installed:**

- `react` - UI library
- `vite` - Build tool
- Supporting packages

### Step 3: Configure Backend URL (Optional)

```bash
# Create .env.local in frontend/ directory
echo "VITE_BACKEND_URL=http://localhost:8000" > .env.local
```

**Note:** Defaults to `http://localhost:8000` if not set

---

## ▶️ Running the Application

### Terminal 1: Start Backend

```bash
cd backend
# Activate venv if not already activated
.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # macOS/Linux

# Start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected output:**

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

**Available at:** http://localhost:8000

### Terminal 2: Start Frontend

```bash
cd frontend
npm run dev
```

**Expected output:**

```
  VITE v4.x.x
  ➜  Local:   http://localhost:5173/
```

**Access at:** http://localhost:5173

### 3. Open Browser

Navigate to: **http://localhost:5173**

**You should see:**

- Left: Chat area with input field
- Right: Account Plan display

---

## 🏗️ Backend Architecture

### Overview

The backend is a **FastAPI application** that orchestrates a 6-phase research pipeline:

```
User Query (Natural Language)
         ↓
[1] EXTRACT COMPANY NAME (Gemini AI)
         ↓
[2] FETCH COMPANY DATA (Clearbit)
         ↓
[3] FETCH NEWS (NewsAPI)
         ↓
[4] SCRAPE WEBSITE (BeautifulSoup)
         ↓
[5] FETCH SEC FILINGS (SEC EDGAR)
         ↓
[6] GENERATE ACCOUNT PLAN (Gemini AI)
         ↓
Stream Events to Frontend (SSE)
```

### Core Components

#### 1. **main.py** - FastAPI Application

**Purpose:** Entry point, API endpoints, natural language extraction

**Key Features:**

- Environment variable loading (lazy loading pattern)
- Natural language company extraction using Gemini
- 3 main endpoints: `/research`, `/plan`, `/plan/edit`
- Server-Sent Events (SSE) streaming
- CORS middleware for frontend communication

**Key Functions:**

```python
extract_company_from_natural_language(text)
  # Input: "Tell me about Google's competitors"
  # Output: {"company": "Google", "scope": "competitors"}
  # Uses: Gemini AI + heuristic fallback

@app.post("/research")
  # Accepts: {"text": "..."} or {"company": "..."}
  # Returns: Streaming SSE events
  # Calls: orchestrator.start_research_stream()

@app.get("/plan")
  # Returns: Current generated account plan
  # Returns: {"company": str, "sections": {}, "sources": []}

@app.post("/plan/edit")
  # Updates: Specific section content
  # Params: {"section": str, "content": str}
```

#### 2. **orchestrator.py** - Research Pipeline

**Purpose:** Coordinates all data collection phases, emits real-time events

**6-Phase Pipeline:**

**Phase 1: Initialize**

```
Event: status → "started"
Stores: Company name for tracking
```

**Phase 2: Clearbit Lookup**

```
Event: status → "resolving_company"
Action: Fetch company metadata
Returns: Name, domain, HQ, description
Event: status → "clearbit_found" or "clearbit_not_found"
```

**Phase 3: NewsAPI**

```
Event: status → "fetching_news"
Action: Search for 5 recent articles
Returns: Title, URL, description, content
Event: status → "news_fetched", count: 5
```

**Phase 4: Website Scraping**

```
Event: status → "fetching_website"
Action: Scrape homepage content
Returns: Extracted text from website
Event: status → "website_fetched" or "website_not_found"
```

**Phase 5: SEC EDGAR**

```
Event: status → "checking_sec"
Action: Look up public company filings
Returns: Company name, CIK, filing info
Event: status → "sec_found" or "sec_not_found"
```

**Phase 5b: Conflict Detection**

```
Action: Check for HQ location discrepancies
Event: conflict → {"attribute": "headquarters", "values": [...]}
```

**Phase 6: Generate Plan**

```
Event: status → "generating_plan"
Action: Use Gemini to synthesize all data
Returns: Dynamic sections with natural language
Event: plan → {company, plan: {sections}}
Event: status → "done"
```

**Key Concept: Dynamic Sections**

- Old: Always 5 sections (overview, key_contacts, pain_points, tech_stack, competitors)
- New: Only sections with real data found
- Examples:
  - Google: 9 sections (abundant public data)
  - Startup: 3 sections (limited data)
  - International: 7 sections (geographic focus)

#### 3. **generator.py** - Plan Generation

**Purpose:** Synthesize collected data into structured account plan using Gemini

**Key Function:**

```python
generate_account_plan(company: str, sources: List[dict])
  # Input: Company name + collected data from all sources
  # Process:
  #   1. Assemble passages from all sources
  #   2. Send to Gemini with intelligent prompt
  #   3. Parse JSON response
  #   4. Return dynamic sections
  # Output: {"section_name": {"content": "..."}, ...}
```

**Gemini Prompt Strategy:**

- Analyzes what data is available
- Decides what sections are relevant
- Creates descriptive section names
- Generates natural language prose (not lists)
- Only includes sections with meaningful content

**Error Handling:**

- Markdown code block extraction (Gemini wraps JSON in ```)
- JSON parsing with fallback to raw text
- Graceful degradation if Gemini unavailable

#### 4. **news_fetcher.py** - News Integration

**Purpose:** Fetch recent news articles about company

**Functionality:**

```python
fetch_news(company: str)
  # Input: Company name (e.g., "Google")
  # API: NewsAPI.org
  # Returns: List of 5 most recent articles
  # Fields: title, url, publishedAt, description, text
```

**Features:**

- Lazy loading of API key (only when needed)
- Error handling for API failures
- Returns empty list if no articles found

#### 5. **clearbit_fetcher.py** - Company Intelligence

**Purpose:** Fetch company metadata from Clearbit

**Functionality:**

```python
clearbit_lookup(company: str)
  # Input: Company name
  # API: Clearbit Enrichment
  # Returns: {name, domain, description, hq, ...}
  # Returns: None if company not found
```

**Data Points:**

- Company name and domain
- Headquarters location
- Company description
- Company metrics (size, founded year, etc.)

**Optional:** Clearbit requires API key and is optional

#### 6. **web_fetcher.py** - Website Scraping

**Purpose:** Extract text from company website homepage

**Functionality:**

```python
fetch_company_site(domain: str)
  # Input: Company domain (e.g., "google.com")
  # Returns: {url, text}
  # Extracts: Main content from homepage
```

**Features:**

- Uses BeautifulSoup for parsing
- Extracts main content intelligently
- Handles various HTML structures
- Returns None if unreachable

#### 7. **sec_fetcher.py** - SEC EDGAR Lookup

**Purpose:** Fetch public company filing information

**Functionality:**

```python
fetch_sec_summary(company: str, clearbit_data: dict)
  # Input: Company name + Clearbit data
  # API: SEC EDGAR full-text search
  # Returns: {companyName, cik, ...}
  # Returns: None if not a public company
```

**Features:**

- Searches SEC EDGAR database
- Gets company CIK (Central Index Key)
- Returns filing information for public companies
- Returns None for private companies

#### 8. **helpers.py** - Utility Functions

**Purpose:** Common helper functions

**Functions:**

```python
parse_html(html: str) -> str
  # Extracts text from HTML

sanitize_text(text: str) -> str
  # Cleans up text content

handle_errors(error: Exception) -> dict
  # Formats error responses
```

---

## 📡 API Endpoints

### 1. POST /research

**Purpose:** Start company research with natural language query

**Request:**

```json
{
  "text": "Tell me about Google's recent announcements"
}
```

**Alternative (backward compatible):**

```json
{
  "company": "Google"
}
```

**Response:** Server-Sent Events stream

```
event: status
data: {"status": "started", "company": "Google"}

event: status
data: {"status": "resolving_company"}

event: status
data: {"status": "clearbit_found", "domain": "google.com"}

event: status
data: {"status": "fetching_news"}

event: status
data: {"status": "news_fetched", "count": 5}

event: status
data: {"status": "fetching_website"}

event: status
data: {"status": "website_fetched", "url": "https://google.com"}

event: status
data: {"status": "checking_sec"}

event: status
data: {"status": "sec_found"}

event: plan
data: {"company": "Google", "plan": {...sections...}}

event: status
data: {"status": "done"}
```

**Status Codes:**

- `200`: Success (streaming begins)
- `400`: Missing query or invalid input

---

### 2. GET /plan

**Purpose:** Retrieve the last generated account plan

**Request:**

```bash
GET http://localhost:8000/plan
```

**Response:**

```json
{
  "company": "Google",
  "sections": {
    "Overview": {
      "content": "Google Inc. is a technology company..."
    },
    "Recent News & Updates": {
      "content": "Google announced several updates..."
    },
    "Market Competitors": {
      "content": "In the search market, competitors include..."
    }
  },
  "sources": [
    {"type": "clearbit", "data": {...}},
    {"type": "news", "data": {...}},
    {"type": "website", "data": {...}},
    {"type": "sec", "data": {...}}
  ]
}
```

**Status Codes:**

- `200`: Success (returns current plan)

---

### 3. POST /plan/edit

**Purpose:** Update a specific section in the account plan

**Request:**

```json
{
  "section": "Overview",
  "content": "Updated overview text here..."
}
```

**Response:**

```json
{
  "ok": true
}
```

**Status Codes:**

- `200`: Success (section updated)
- `400`: Missing section parameter

---

## 📚 Data Sources

### 1. **Clearbit API**

**Purpose:** Company intelligence and metadata

**Data Returned:**

- Company name
- Domain
- Company description
- Headquarters location
- Company size (employees)
- Founded year
- Industry

**Free Tier:** 100 requests/month

**Status:** Optional (gracefully skipped if unavailable)

---

### 2. **NewsAPI**

**Purpose:** Recent news and press coverage

**Data Returned:**

- Article title
- Source URL
- Publication date
- Article description
- Full article text

**Request:** 5 most recent articles about company

**Free Tier:** 100 requests/day

**Status:** Required (application won't work without it)

---

### 3. **Website Scraping**

**Purpose:** Homepage content and public information

**Data Returned:**

- Homepage text
- Product descriptions
- Company mission/vision
- Contact information
- Links and navigation

**Method:** BeautifulSoup4 HTML parsing

**Status:** Optional (gracefully skipped if unreachable)

---

### 4. **SEC EDGAR**

**Purpose:** Public company financial information

**Data Returned:**

- Company CIK (Central Index Key)
- Filing information
- Company name (official)
- Financial data (from filings)

**Scope:** US public companies only

**Status:** Optional (private companies return None)

---

### 5. **Google Gemini AI**

**Purpose:** Natural language processing and content generation

**Uses:**

1. **Extract company name** from natural language queries
2. **Synthesize** collected data into readable prose
3. **Determine** which sections are relevant
4. **Generate** descriptive section names

**Model:** `gemini-2.5-flash`

**Status:** Required (core functionality)

---

## ✨ Features

### 1. Natural Language Queries

**Example:**

```
"Tell me about Google's competitors"
→ Extracts: Google, scope: competitors
```

**Intelligence:**

- Understands multi-company queries (extracts primary)
- Handles typos and variations
- Works with questions and statements
- Falls back to heuristics if Gemini unavailable

---

### 2. Dynamic Sections

**Old:** Always 5 fixed sections
**New:** 2-10 sections based on data found

**Examples:**

- Google (lots of data): Overview, Business Details, Recent News, Competitors, Financial, Geographic, Technology, Products, Industry
- Startup (limited data): Overview, Recent News, Products
- International: Overview, Geographic Presence, Business Details, Recent News, Competitors

---

### 3. Natural Language Content

**Old:** Bullet lists and structured data
**New:** Professional prose paragraphs

**Example:**

```
❌ Old:
Tech Stack:
- Frontend: React
- Backend: Node.js
- Database: PostgreSQL

✅ New:
Technology Stack:
The company's infrastructure is built on React for frontend
development, paired with Node.js for backend services.
PostgreSQL serves as the primary database, enabling reliable
data storage and complex querying capabilities...
```

---

### 4. Real-Time Streaming Events

**User sees:**

- [status] Fetching news...
- [status] News fetched (5 articles)
- [status] Generating plan...
- [plan generated]

**Transparent research process**

---

### 5. Section Editing

**User can:**

- Click "Edit" on any section
- Modify content directly
- Save changes
- Changes persist in backend

---

### 6. Conflict Detection

**Detects:**

- Headquarters location discrepancies across sources
- Alerts user: "Conflicting HQ information found"

---

### 7. Chat History Persistence

**Features:**

- All chat messages saved to localStorage
- Survives page refresh
- Clears when user requests or starts new query

---

## 🔍 How Data Flows Through Backend

### Example: "Tell me about Tesla"

```
1. Frontend sends:
   POST /research
   {"text": "Tell me about Tesla"}

2. main.py receives and extracts company:
   extract_company_from_natural_language("Tell me about Tesla")
   → Returns: {"company": "Tesla", "scope": None}

3. Calls orchestrator:
   start_research_stream("Tesla")

4. orchestrator emits: status "started"

5. Calls clearbit_fetcher:
   clearbit_lookup("Tesla")
   → Returns: {name: "Tesla, Inc.", domain: "tesla.com", ...}

6. orchestrator emits: status "clearbit_found"

7. Calls news_fetcher:
   fetch_news("Tesla")
   → Returns: [5 news articles]

8. orchestrator emits: status "news_fetched", count: 5

9. Calls web_fetcher:
   fetch_company_site("tesla.com")
   → Returns: {url, text: "homepage content"}

10. orchestrator emits: status "website_fetched"

11. Calls sec_fetcher:
    fetch_sec_summary("Tesla", clearbit_data)
    → Returns: {companyName, cik, ...}

12. orchestrator emits: status "sec_found"

13. Checks for conflicts:
    HQ locations: ["Austin, TX", "Austin, Texas", "Austin, TX"]
    → No conflict

14. Calls generator:
    generate_account_plan("Tesla", [all sources])

15. generator.py:
    - Assembles passages from all sources
    - Sends to Gemini: "Based on this data, generate sections..."
    - Gemini decides what sections to include
    - Returns dynamic sections

16. orchestrator emits: plan event with sections

17. orchestrator emits: status "done"

18. Frontend receives stream and displays results
```

---

## 🐛 Troubleshooting

### Backend Issues

#### Issue: "Module not found" error

**Solution:**

```bash
# Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

#### Issue: "GEMINI_API_KEY not found"

**Solution:**

```bash
# Create .env file in backend/ directory
# Add: GEMINI_API_KEY=your_actual_key_here
# Restart backend server
```

#### Issue: "Port 8000 already in use"

**Solution:**

```bash
# Find process using port 8000
netstat -ano | findstr :8000  # Windows
lsof -i :8000  # macOS/Linux

# Kill process or use different port
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

#### Issue: "No module named 'google.generativeai'"

**Solution:**

```bash
# Install specific package
pip install google-generativeai

# Or reinstall all
pip install -r requirements.txt --force-reinstall
```

---

### Frontend Issues

#### Issue: "npm: command not found"

**Solution:**

- Install Node.js from nodejs.org
- Restart terminal
- Verify: `npm --version`

#### Issue: "Backend connection refused"

**Solution:**

```bash
# Ensure backend is running
# Terminal 1: Backend should show "Uvicorn running on http://0.0.0.0:8000"
# Check frontend .env.local:
# VITE_BACKEND_URL=http://localhost:8000
```

#### Issue: "Port 5173 already in use"

**Solution:**

```bash
# Kill existing process or use different port
npm run dev -- --port 5174
```

---

### General Issues

#### Issue: "CORS errors in browser console"

**Solution:**

- Backend CORS middleware is configured for `http://localhost:5173`
- If using different URL, update in `main.py`:

```python
allow_origins=["http://localhost:5173", "http://your-url:port"]
```

#### Issue: "Chat messages disappear on refresh"

**Solution:**

- They're saved to localStorage automatically
- Clear browser data if issues persist
- Check browser console for localStorage errors

#### Issue: "Plan is empty after research"

**Solution:**

- Check backend logs for Gemini errors
- Verify Gemini API key is valid
- Ensure at least one data source returned data

---

## 📞 Support

### Useful Commands

**Backend Status:**

```bash
# Check if running
curl http://localhost:8000/docs  # Should show Swagger UI
```

**Test API:**

```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"text":"Tell me about Google"}'
```

**View Logs:**

```bash
# Backend logs appear in terminal where uvicorn is running
# Frontend logs appear in browser DevTools (F12)
```

---

## 📝 Summary

This Company Research Assistant demonstrates:

✅ **Conversational AI:** Natural language understanding with Gemini
✅ **Data Integration:** Multiple data sources seamlessly combined
✅ **Real-time Streaming:** User sees research progress in real-time
✅ **Dynamic Content:** Intelligent sections based on data quality
✅ **User Interaction:** Chat interface + editable account plan
✅ **Robust Architecture:** Error handling and graceful degradation

**Status:** ✅ Production Ready

**Next Steps:**

- Deploy to cloud (AWS, GCP, Azure)
- Add database persistence
- Implement user authentication
- Add export/download features
- Integrate more data sources

---

**Last Updated:** November 22, 2025
**Version:** 1.0.0
│ │ └── utils/
│ │ └── helpers.py
│ ├── .env # API keys (create from .env.example)
│ ├── .env.example # Environment template
│ ├── requirements.txt # Python dependencies
│ ├── Dockerfile
│ └── .venv/ # Virtual environment
│
├── frontend/ # React Vite app
│ ├── src/
│ │ ├── App.jsx # Main app component
│ │ ├── main.jsx # Entry point
│ │ ├── styles.css # Global styles
│ │ └── components/
│ │ ├── Chat.jsx # Chat display
│ │ └── PlanEditor.jsx # Plan editor
│ ├── package.json
│ ├── index.html
│ └── Dockerfile
│
├── docker-compose.yml # Docker orchestration
└── README.md

````

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Node.js 16+
- npm or yarn
- Git

### Step 1: Clone & Navigate

```bash
cd company-research-assistant
````

### Step 2: Backend Setup

#### Create Virtual Environment

```bash
cd backend
python -m venv .venv

# Windows
.\.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

#### Install Dependencies

```bash
pip install -r requirements.txt
```

#### Configure Environment Variables

```bash
# Copy example to .env
cp .env.example .env

# Edit .env with your API keys
notepad .env  # Windows
# or
nano .env     # macOS/Linux
```

**Required API Keys:**

1. **GEMINI_API_KEY** - Get from [Google AI Studio](https://aistudio.google.com/)

   - Free tier available
   - Enables AI analysis of research

2. **NEWSAPI_KEY** - Get from [NewsAPI](https://newsapi.org/)

   - Free tier: 100 requests/day
   - Fetches latest news about companies

3. **CLEARBIT_KEY** - Get from [Clearbit](https://clearbit.com/) (Optional)
   - Paid service ($99+/month)
   - Provides company intelligence (domain, HQ, description)
   - System works without it; features degrade gracefully

#### Verify Setup

```bash
python verify_setup.py
```

Expected output:

```
============================================================
BACKEND VERIFICATION SCRIPT
============================================================

=== ENVIRONMENT VARIABLES CHECK ===

✓ LOADED: GEMINI_API_KEY
✓ LOADED: NEWSAPI_KEY
✓ LOADED: CLEARBIT_KEY (optional)

=== DEPENDENCIES CHECK ===

✓ FastAPI installed
✓ Uvicorn installed
✓ HTTPX installed
✓ python-dotenv installed
✓ BeautifulSoup4 installed
✓ Google Generative AI installed

=== APP IMPORT CHECK ===

✓ App imports successfully
✓ FastAPI app instance created: FastAPI

==================================================
SUMMARY
==================================================
✓ ALL CHECKS PASSED - Backend is ready!
```

#### Start Backend Server

```bash
# Make sure you're in backend directory
.\.venv\Scripts\uvicorn.exe app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: **http://localhost:8000**

- API Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Step 3: Frontend Setup

#### Open new terminal, navigate to frontend

```bash
cd frontend
```

#### Install Dependencies

```bash
npm install
```

#### Configure Backend URL (Optional)

Create `.env` file in frontend directory:

```
VITE_BACKEND_URL=http://localhost:8000
```

#### Start Frontend Dev Server

```bash
npm run dev
```

Frontend will be available at: **http://localhost:5173**

### Step 4: Open Application

Visit **http://localhost:5173** in your browser

---

## 💻 Using the Application

### Basic Workflow

1. **Enter Company Name**

   - Type: `Research Google` or `Research Tesla`
   - Click "Send" or press Enter

2. **Watch Real-Time Updates**

   - Chat shows live research progress
   - See status updates as data is collected
   - Alerts appear if conflicts are detected

3. **Review Generated Plan**

   - Right panel shows 5 sections:
     - **Overview** - Company summary
     - **Key Contacts** - Leadership
     - **Pain Points** - Business challenges
     - **Tech Stack** - Technology infrastructure
     - **Competitors** - Competitive landscape

4. **Edit Sections**

   - Click "Edit" on any section
   - Modify content as needed
   - Click "Save" to persist changes

5. **View Chat History**
   - Left panel maintains research conversation
   - Shows all status updates and findings

---

## 📊 Backend Features in Detail

### API Endpoints

#### 1. POST `/research`

**Initiates company research workflow**

**Request:**

```json
{
  "company": "Google"
}
```

**Response:** Server-Sent Events stream

```
event: status
data: {"status": "started", "company": "Google"}

event: status
data: {"status": "resolving_company"}

event: status
data: {"status": "news_fetched", "count": 5}

...

event: plan
data: {"company": "Google", "plan": {...}}

event: status
data: {"status": "done"}
```

**Example with curl:**

```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"company":"Google"}'
```

#### 2. GET `/plan`

**Retrieve current research plan**

**Response:**

```json
{
  "company": "Google",
  "sections": {
    "overview": {
      "content": "Google is a multinational technology company...",
      "edited": false
    },
    "key_contacts": {
      "content": "Sundar Pichai (CEO)...",
      "edited": false
    },
    "pain_points": {
      "content": "Market competition, AI regulation...",
      "edited": false
    },
    "tech_stack": {
      "content": "Cloud infrastructure, AI models...",
      "edited": false
    },
    "competitors": {
      "content": "Microsoft, Amazon, Meta...",
      "edited": false
    }
  },
  "sources": [
    {"type": "news", "data": {...}},
    {"type": "website", "data": {...}},
    ...
  ]
}
```

**Example:**

```bash
curl http://localhost:8000/plan
```

#### 3. POST `/plan/edit`

**Update specific plan section**

**Request:**

```json
{
  "section": "overview",
  "content": "Updated company overview based on latest research..."
}
```

**Response:**

```json
{
  "ok": true
}
```

**Example:**

```bash
curl -X POST http://localhost:8000/plan/edit \
  -H "Content-Type: application/json" \
  -d '{
    "section": "overview",
    "content": "My updated content"
  }'
```

---

### Data Collection Pipeline

#### Phase 1: Company Intelligence (Clearbit)

- **Source**: Clearbit API
- **Data**: Company name, domain, HQ location, company description
- **Status Events**:
  - `clearbit_found` - Company found with metadata
  - `clearbit_not_found` - Company not in Clearbit database
- **Status**: Optional (requires paid API key)

#### Phase 2: News Aggregation (NewsAPI)

- **Source**: NewsAPI.org
- **Data**: 5 most recent articles about the company
  - Title, URL, publication date
  - Description and full content
  - Sorted by relevancy
- **Status Event**: `news_fetched` with count
- **Status**: ✅ Free tier available

#### Phase 3: Website Scraping (BeautifulSoup)

- **Source**: Company website (auto-discovered from domain)
- **Data Collected**:
  - Homepage text content (first 5000 chars)
  - Extracted HQ location via regex matching
  - Website URL
- **Parsing**:
  - Tries both `domain.com` and `www.domain.com`
  - Uses BeautifulSoup to parse HTML
  - Regex extracts "Headquarters" references
- **Status Events**:
  - `website_fetched` - Website found and scraped
  - `website_not_found` - Website unreachable
- **Status**: ✅ Always available

#### Phase 4: SEC Filings (EDGAR)

- **Source**: SEC EDGAR (efts.sec.gov)
- **Data Collected**:
  - Company entity name
  - CIK (Central Index Key)
  - Filing summary metadata
  - Top 5 matching filings
- **Use Case**: Public/traded company research
- **Status Events**:
  - `sec_found` - Public filings located
  - `sec_not_found` - Company not publicly traded
- **Status**: ✅ Always available

#### Phase 5: Conflict Detection

- **Logic**: Compares headquarters location across all sources
- **Detection**: If locations differ (e.g., "California" vs "USA" vs "NYC")
- **Alert Event**:
  ```
  event: conflict
  data: {
    "attribute": "headquarters",
    "values": ["California", "USA", "New York"]
  }
  ```
- **Purpose**: Alerts user to investigate discrepancies
- **Status**: ✅ Automatic

#### Phase 6: AI Analysis (Google Gemini)

- **Model**: Gemini 2.5 Flash
- **Input**: All collected data + synthesis prompt
- **Output**: 5 structured sections
  ```json
  {
    "overview": [
      "Google is rolling out AI updates...",
      "Google debuted new AI weather model..."
    ],
    "key_contacts": ["Sundar Pichai (CEO)", "Ruth Porat (CFO)"],
    "pain_points": ["Scaling challenges", "Regulatory pressure"],
    "tech_stack": ["Cloud infrastructure", "TPU processors"],
    "competitors": ["Microsoft", "Amazon", "Meta"]
  }
  ```
- **Features**:
  - Fact-based analysis only (marks uncertain info)
  - Falls back gracefully if API unavailable
  - Returns proper JSON or wrapped text
- **Status**: ✅ Requires GEMINI_API_KEY

---

### Real-Time Event Streaming

The `/research` endpoint streams **Server-Sent Events** for real-time updates:

#### Event Types

1. **Status Events** - Research progress

```
event: status
data: {"status": "fetching_news"}
```

Available statuses:

- `started` - Research beginning
- `resolving_company` - Looking up company info
- `clearbit_found` / `clearbit_not_found`
- `fetching_news` - Gathering news articles
- `news_fetched` - Done (with count)
- `fetching_website` - Scraping homepage
- `website_fetched` / `website_not_found`
- `checking_sec` - Looking up SEC filings
- `sec_found` / `sec_not_found`
- `generating_plan` - AI analysis in progress
- `done` - Research complete

2. **Conflict Events** - Data inconsistencies

```
event: conflict
data: {
  "attribute": "headquarters",
  "values": ["California", "New York", "USA"]
}
```

3. **Plan Event** - Final generated plan

```
event: plan
data: {
  "company": "Google",
  "plan": {
    "overview": {...},
    "key_contacts": {...},
    ...
  }
}
```

#### Example Stream Output

```
event: status
data: {"status":"started","company":"Google"}

event: status
data: {"status":"resolving_company"}

event: status
data: {"status":"clearbit_not_found"}

event: status
data: {"status":"fetching_news"}

event: status
data: {"status":"news_fetched","count":5}

event: status
data: {"status":"fetching_website"}

event: status
data: {"status":"website_fetched","url":"https://www.google.com"}

event: status
data: {"status":"checking_sec"}

event: status
data: {"status":"sec_not_found"}

event: status
data: {"status":"generating_plan"}

event: plan
data: {"company":"Google","plan":{"overview":["Google is rolling out AI updates to Google Photos..."],...}}

event: status
data: {"status":"done"}
```

---

## 🔐 Environment Variables

### Required

**GEMINI_API_KEY** ⭐

- Where: https://aistudio.google.com/
- Cost: Free tier available
- Usage: AI analysis of collected data
- Without: Research works but uses fallback text analysis

**NEWSAPI_KEY** ⭐

- Where: https://newsapi.org/
- Cost: Free tier (100 req/day)
- Usage: Fetch latest news about companies
- Without: No news articles collected

### Optional

**CLEARBIT_KEY**

- Where: https://clearbit.com/
- Cost: Paid ($99+/month)
- Usage: Company intelligence (domain, HQ, description)
- Without: System works, uses web scraping alternative

---

## 🧪 Testing

### Verify Backend

Run verification script:

```bash
cd backend
python verify_setup.py
```

### Run Tests

Comprehensive test suite:

```bash
cd backend
python test_backend.py
```

Tests:

1. Health check - API is accessible
2. GET /plan - Returns current plan
3. POST /research - Full research workflow
4. POST /plan/edit - Section editing
5. Error handling - Missing parameters

### Manual Testing

**Test with curl:**

```bash
# Start research
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"company":"Tesla"}' \
  -N

# Get current plan
curl http://localhost:8000/plan

# Edit section
curl -X POST http://localhost:8000/plan/edit \
  -H "Content-Type: application/json" \
  -d '{"section":"overview","content":"New text"}'
```

---

## 🐳 Docker Deployment

### Build Images

```bash
# Backend
cd backend
docker build -t cra-backend:latest .

# Frontend
cd frontend
docker build -t cra-frontend:latest .
```

### Run with Docker Compose

```bash
docker-compose up -d
```

Access at: http://localhost:5173

---

## 🔧 Configuration

### Backend Configuration

**Host/Port** (main.py):

```python
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**CORS** (main.py):

```python
allow_origins=["http://localhost:5173"]  # Frontend URL
```

### Frontend Configuration

**Backend URL** (.env):

```
VITE_BACKEND_URL=http://localhost:8000
```

---

## 📈 Performance & Limits

### Rate Limits

- NewsAPI: 100 req/day (free tier)
- Gemini API: 15 req/min (free tier)
- Clearbit: Depends on plan

### Typical Response Time

- Complete research: 15-30 seconds
- News fetch: 3-5 seconds
- Website scrape: 2-3 seconds
- AI generation: 5-10 seconds

### Memory Usage

- In-memory storage: ~10MB per research
- Backend: ~100MB
- Frontend: ~50MB

---

## 🐛 Troubleshooting

### Backend won't start

```
ModuleNotFoundError: No module named 'fastapi'
```

**Solution**: Activate venv and install requirements

```bash
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### API keys not loading

```
GEMINI_API_KEY is None
```

**Solution**: Create `.env` file in backend directory with valid keys

```bash
cp .env.example .env
# Edit .env with your keys
```

### Frontend won't connect to backend

```
Failed to fetch
```

**Solution**:

- Ensure backend is running on port 8000
- Check VITE_BACKEND_URL in frontend .env
- Check CORS settings in backend

### Research times out

```
Stream error: timeout
```

**Solution**:

- Increase timeout in test_backend.py (line 52)
- Check internet connection
- Verify API keys are valid

---

## 📚 Useful Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Server-Sent Events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Google Generative AI](https://ai.google.dev/)
- [NewsAPI](https://newsapi.org/)
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [React Hooks](https://react.dev/reference/react)

---

## 📝 License

MIT License - Feel free to use and modify

---

## 🤝 Contributing

Contributions welcome! Areas for enhancement:

- [ ] Add more data sources (LinkedIn, Crunchbase)
- [ ] Implement authentication
- [ ] Add database persistence
- [ ] Create API documentation
- [ ] Add more AI analysis options
- [ ] Implement user accounts

---

## 📧 Support

For issues or questions:

1. Check troubleshooting section above
2. Review test output: `python test_backend.py`
3. Check backend logs: Look at terminal output
4. Verify API keys are valid at their respective services

---

**Last Updated**: November 22, 2025
**Version**: 1.0.0
