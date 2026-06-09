# InkGuard

InkGuard is a feature-rich blogging platform built with FastAPI and SQLAlchemy. It allows public visitors to browse and read articles while providing creators with secure authentication, profile customization, and multiple content upload options.

## Key Features

- **Public article browsing** — Browse and read articles without authentication
- **Creator authentication** — Secure login system for content creators
- **Profile management** — Creators can upload and manage profile pictures (PNG, JPEG)
- **PDF article uploads** — Creators can publish articles as PDF documents
- **Text article creation** — Creators can write and publish text-based articles
- **Database migrations** — Alembic for version-controlled schema management
- **Secure file handling** — Organized file upload management with validation
- **Protected endpoints** — JWT-based authorization for creator-only operations

## Who Can Do What

- **Visitors**: Browse and read all published articles without signing in
- **Creators**:
  - Register and log in securely
  - Upload and update profile pictures
  - Publish articles (both text and PDF documents)
  - Manage and edit their own articles
  - Update profile information

## Project Structure

- `main.py` — FastAPI application entry point
- `pyproject.toml` — Project dependencies and metadata
- `alembic/` — Database migration management with Alembic
  - `env.py` — Alembic migration environment
  - `versions/` — Database migration scripts
- `app/api/` — API endpoint implementations
  - `article.py` — Article management routes (create, read, update, PDF upload)
  - `creator.py` — Creator account and profile routes (register, profile picture upload, update profile)
  - `login.py` — Authentication and JWT token routes
- `app/core/` — Core application logic
  - `config.py` — Configuration settings
  - `security.py` — Password hashing, JWT token generation, and authentication verification
- `app/db/` — Database management
  - `base.py` — SQLAlchemy model base class
  - `db.py` — Database connection and session management
- `app/models/` — Data models
  - `model.py` — Creator and Article SQLAlchemy models
- `app/schema/` — Request/response schemas
  - `schema.py` — Pydantic schemas for validation and documentation
- `static/profile_picture/` — Storage for uploaded creator profile pictures
- `upload/article/` — Storage for uploaded PDF articles

## Getting Started

### Prerequisites

- Python 3.14 or higher
- A virtual environment tool such as `venv`
- PostgreSQL (or configured database)

### Installation

1. Create and activate a virtual environment:

```bash
python -m venv .venv
.\.venv\Scripts\activate  # On Windows
# or
source .venv/bin/activate  # On Linux/Mac
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure your database connection in `app/core/config.py`

4. Run database migrations:

```bash
alembic upgrade head
```

### Run the Application

```bash
uvicorn main:app --reload
```

The app will be available at `http://127.0.0.1:8000`.

API documentation is available at `http://127.0.0.1:8000/docs`.

## API Usage

### Public Endpoints

- `GET /article/` — List all published articles
- `GET /article/{article_id}` — Get a specific article

### Creator Endpoints (Authentication Required)

**Registration & Authentication:**

- `POST /creator/` — Register a new creator with optional profile picture
- `POST /login/` — Login and receive JWT token

**Profile Management:**

- `GET /creator/{creator_id}` — Get creator profile
- `PATCH /creator/` — Update creator profile and picture (requires authentication)

**Article Management:**

- `POST /article/upload` — Upload a PDF article (requires authentication)
- `POST /article/` — Create a text article (requires authentication)
- `PUT /article/{article_id}` — Update an article (requires authentication)

## Database Migrations

InkGuard uses Alembic for schema versioning and migrations.

```bash
# Create a new migration after model changes
alembic revision --autogenerate -m "description of changes"

# Apply migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1
```

## File Uploads

- **Profile Pictures**: PNG and JPEG formats supported, stored in `static/profile_picture/`
- **Articles**: PDF documents supported, stored in `upload/article/`
- All uploads include validation and unique filename generation

## Technology Stack

- **FastAPI** — Modern Python web framework for building APIs
- **SQLAlchemy** — SQL toolkit and ORM
- **Alembic** — Database migration tool
- **Pydantic** — Data validation using Python type hints
- **JWT (PyJWT)** — Secure token-based authentication
- **Argon2** — Password hashing library
