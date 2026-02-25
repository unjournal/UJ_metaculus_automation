# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Automation tools for The Unjournal's Metaculus integration, focusing on the Pivotal Questions project. The system fetches and analyzes forecasting data from Metaculus, with future plans for question creation (pending API access).

**Important**: The Metaculus public API currently supports reading data and submitting forecasts, but does NOT support programmatic question creation. See `docs/API_FINDINGS.md` for details.

## Commands

### Setup
```bash
pip install -r requirements.txt
cp .env.example .env  # Then add your METACULUS_API_TOKEN
```

### Running Scripts
```bash
# All scripts add src/ to path automatically
python scripts/explore_api.py          # Test API connection, fetch sample questions
python scripts/examine_question.py     # Dump full question structure
python scripts/create_test_question.py # Test question creation endpoints
python scripts/check_api_schema.py     # Explore API schema/endpoints
```

### Code Quality
```bash
black src/ scripts/
flake8 src/ scripts/
mypy src/
pytest  # (no tests yet)
```

## Architecture

### API Client (`src/api/metaculus_client.py`)
- `MetaculusClient` class handles all Metaculus API interactions
- Uses `METACULUS_API_TOKEN` from environment (via python-dotenv)
- Base URL: `https://www.metaculus.com/api2/`
- Key methods: `get_questions()`, `get_question(id)`, `get_communities()`

### Script Pattern
Scripts in `scripts/` follow this pattern:
```python
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.api import MetaculusClient
```

## Environment Variables

Required in `.env`:
- `METACULUS_API_TOKEN` - Get from https://www.metaculus.com/accounts/settings/account/#api-access

Optional:
- `CODA_API_TOKEN` - For Coda database integration (future)
- `CODA_DOC_ID` - Coda document ID

## API Notes

- Rate limit: 1000 requests/hour
- Auth header: `Authorization: Token YOUR_TOKEN`
- Unjournal community slug: `unjournal`
- Filter questions by community: `client.get_questions(community='unjournal')`

## Resources

- Metaculus API docs: https://www.metaculus.com/api/
- OpenAPI schema: https://www.metaculus.com/static/openapi.yml
- Unjournal community: https://www.metaculus.com/c/unjournal/
- Pivotal Questions: https://coda.io/d/Unjournal-Public-Pages_ddIEzDONWdb/PQs-Finalized-operationalizations-Metaculus_sul3xyZw
