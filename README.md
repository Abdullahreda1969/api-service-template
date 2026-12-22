# api-service-template

> A production-ready FastAPI service template — fork, customize, deploy in hours.

## Features

- FastAPI + automatic OpenAPI docs at `/docs`
- SQLModel + SQLite
- API-key authentication (`X-API-Key`)
- Pytest test suite
- Docker + Render deploy config

## Quick Start

1. Clone the repo:
   git clone <https://github.com/Abdullahreda1969/api-service-template.git>
2. Go to folder: `cd api-service-template`
3. Copy env: `cp .env.example .env`
4. Install: `pip install -r requirements.txt`
5. Run: `uvicorn app.main:app --reload`
6. Open: `http://localhost:8000/docs`

## Test

Run: `pytest -v`

## Deploy on Render

1. Push to GitHub.
2. On Render: New Web Service -> select this repo.
3. Render auto-detects `render.yaml`.
4. Set `API_KEY` environment variable.
5. Deploy and open `/docs`.

## Endpoints

- `GET /health`
- `GET /api/v1/items` (requires `X-API-Key`)
- `POST /api/v1/items` (requires `X-API-Key`)
- `GET /api/v1/items/{id}` (requires `X-API-Key`)
- `DELETE /api/v1/items/{id}` (requires `X-API-Key`)

## Stack

FastAPI · SQLModel · SQLite · Uvicorn · Pytest · Docker · Render

## License

MIT
