# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** — a Flask + SQLite expense-tracker web app built as a step-by-step student project. Features are added incrementally across numbered steps (Step 1 through Step 9+); many routes currently return placeholder strings.
## Architecture 

spendly/
├── app.py              # All routes — single file, no blueprints
├── database/
│   └── db.py           # SQLite helpers: get_db(), init_db(), seed_db()
├── templates/
│   ├── base.html       # Shared layout — all templates must extend this
│   └── *.html          # One template per page
├── static/
│   ├── css/
│   │   ├── style.css       # Global styles
│   │   └── landing.css     # Landing-page-only styles
│   └── js/
│       └── main.js         # Vanilla JS only
└── requirements.txt

## tech constraints : 
Flask only — no FastAPI, no Django, no other web frameworks
SQLite only — no PostgreSQL, no SQLAlchemy ORM, no external DB
Vanilla JS only — no React, no jQuery, no npm packages
No new pip packages — work within requirements.txt as-is unless explicitly told otherwise
Python 3.10+ assumed — f-strings and match statements are fine

## flow 
Route	Status
GET /	Implemented — renders landing.html
GET /register	Implemented — renders register.html
GET /login	Implemented — renders login.html
GET /logout	Stub — Step 3
GET /profile	Stub — Step 4
GET /expenses/add	Stub — Step 7
GET /expenses/<id>/edit	Stub — Step 8
GET /expenses/<id>/delete	Stub — Step 9
Do not implement a stub route unless the active task explicitly targets that step.

## Commands

```bash
# Activate the shared venv (one level up from this directory)
..\venv\Scripts\Activate.ps1          # PowerShell
source ../venv/bin/activate            # bash/zsh

# Run the dev server (port 5001, debug mode)
python app.py

# Run all tests
pytest

# Run a single test file or test
pytest tests/test_auth.py
pytest tests/test_auth.py::test_register_post
```

Dependencies are pinned in `requirements.txt` (`flask`, `werkzeug`, `pytest`, `pytest-flask`). Install with `pip install -r requirements.txt`.

The SQLite database file (`expense_tracker.db`) is gitignored and created at runtime by `database/db.py`.

## Architecture

```
app.py                  # Flask app factory + all route handlers
database/
  __init__.py
  db.py                 # get_db(), init_db(), seed_db() — SQLite helpers
templates/
  base.html             # Shared nav/footer shell (Jinja2 extends)
  landing.html          # Public landing page (extends base)
  login.html            # Auth forms (extend base)
  register.html
  terms.html
  privacy.html
static/
  css/style.css         # Global styles
  css/landing.css       # Landing-page-only styles
  js/main.js            # Shared JS (currently empty placeholder)
```

### Key design points

- **`database/db.py`** is the only place that touches SQLite. `get_db()` returns a connection with `row_factory = sqlite3.Row` and `PRAGMA foreign_keys = ON`. Routes call `get_db()` directly — there is no ORM.
- **`app.py`** contains all routes. As new steps are implemented, placeholder `return "… coming in Step N"` strings are replaced with real logic. Authentication (session handling) is added in Step 3.
- **Templates** use Jinja2 `{% extends "base.html" %}` and `{% block content %}`. The `base.html` navbar always shows Sign in / Get started links; after auth is wired up, it will conditionally show user state.
- **No JavaScript bundler.** `static/js/main.js` is served as-is. Page-specific scripts go in `{% block scripts %}` at the bottom of each template.
- **Passwords** must be hashed with `werkzeug.security` (`generate_password_hash` / `check_password_hash`) — never stored plain.
