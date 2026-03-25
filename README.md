# tdx-qa-automation

**Python · Playwright · pytest** QA automation framework targeting the
[TeamDynamix demo portal](https://demotemplate.teamdynamix.com) — built as a portfolio piece for Matt White's QA/SDET job search.

---

## Structure

```
tdx-qa-automation/
├── pages/                   # Page Object Model classes
│   ├── base_page.py         # Shared helpers (navigate, assert, screenshot)
│   └── portal_page.py       # TDX Self-Service Portal page object
├── tests/
│   ├── test_portal_navigation.py  # Smoke: portal loads, links present
│   ├── test_knowledge_base.py     # Regression: KB navigation & search
│   └── test_api.py                # REST API tests (no browser needed)
├── utils/
│   └── api_client.py        # Thin wrapper around TDX REST API
├── postman/
│   └── tdx-demo-api.postman_collection.json  # Importable Postman collection
├── reports/                 # pytest-html output (gitignored except .gitkeep)
├── conftest.py              # Shared fixtures (browser, API token)
├── pytest.ini               # Test config & markers
├── requirements.txt
└── .env.example             # Copy to .env and add credentials
```

---

## Quick Start

```bash
# 1. Clone and enter the repo
git clone https://github.com/YOUR_USERNAME/tdx-qa-automation.git
cd tdx-qa-automation

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
playwright install chromium       # Install Chromium browser

# 4. (Optional) Set up credentials for API tests
cp .env.example .env
# Edit .env with your TDX demo credentials

# 5. Run smoke tests
pytest -m smoke

# 6. Run everything
pytest
```

HTML report opens at `reports/report.html` after each run.

---

## Test Markers

| Marker       | Description                              |
|-------------|------------------------------------------|
| `smoke`     | Fast sanity checks — runs in ~30 seconds |
| `regression`| Full regression suite                    |
| `ui`        | Browser tests (requires Playwright)      |
| `api`       | REST API tests (no browser needed)       |

```bash
pytest -m smoke          # Quick sanity
pytest -m "ui and not regression"
pytest -m api            # API only — fast, no browser
```

---

## Push to GitHub (First Time)

```bash
git init
git add .
git commit -m "Initial commit: TDX QA automation framework"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/tdx-qa-automation.git
git push -u origin main
```

---

## Target: TeamDynamix Demo Site

| Resource | URL |
|----------|-----|
| Portal | https://demotemplate.teamdynamix.com/TDClient/2158/Portal/Home/ |
| Web API docs | https://demotemplate.teamdynamix.com/TDWebApi/ |
| API base | https://demotemplate.teamdynamix.com/TDWebApi/api |

---

## Next Steps

- [ ] Add Selenium WebDriver (C#) tests in `/selenium-csharp/` — mirrors what TDX uses internally
- [ ] Add GitHub Actions workflow (`.github/workflows/run-tests.yml`) for CI badge
- [ ] Expand API tests to cover ticket creation (POST) and update (PATCH)
- [ ] Add test for the TDX Conversational AI / chatbot widget
- [ ] Add data-validation Python scripts that compare API response to portal UI
