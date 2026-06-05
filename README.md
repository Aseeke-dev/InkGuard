# InkGuard

InkGuard is a simple blogging platform built with Python. It allows anyone to read published articles while restricting post creation and management to authenticated creators.

## Key Features

- Public article browsing and reading
- Creator authentication for post access
- Secure endpoint structure for login and content management
- Lightweight Python backend with organized app modules

## Who Can Do What

- **Visitors**: Browse and read articles without signing in.
- **Creators**: Log in to write, edit, and manage their posts.

## Project Structure

- `main.py` — application entry point
- `pyproject.toml` — project dependencies and metadata
- `app/api/` — API endpoint implementations
  - `article.py` — article-related routes
  - `creator.py` — creator account routes
  - `login.py` — authentication routes
- `app/core/` — core application logic
  - `config.py` — configuration settings
  - `security.py` — authentication and authorization helpers
- `app/db/` — database setup
  - `base.py` — model base class
  - `db.py` — database connection and session management
- `app/models/` — domain models
  - `article.py` — article model
  - `creator.py` — creator model
- `app/schema/` — request/response schema definitions
  - `schema.py`

## Getting Started

### Prerequisites

- Python 3.11+ (or the version configured for the project)
- A virtual environment tool such as `venv`

### Install Dependencies

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

> If this repository uses `pyproject.toml` with Poetry or other dependency tools, install dependencies according to that workflow.

### Run the Application

```bash
uvicorn main:app --reload
```

The app should be available at `http://127.0.0.1:8000`.

## Usage

- Visit the public article listing to read content.
- Use the login endpoint to authenticate as a creator.
- Authenticated creators can create and manage articles through protected routes.

## Notes

This project provides a foundation for a blogging platform where reading is open but writing is gated behind creator login. It is intended for further extension with frontend integration, richer authentication, and persistence.
