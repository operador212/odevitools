# VIRAL FACTORY — MVP

Independent service inside the ODEVI+ repository. This folder is isolated from the existing ODEVI+ backend.

## Current scope
- Mobile-first creator dashboard.
- Animal-content trend workspace with clearly labelled demo records.
- 24h / 5-day / 10-day filter UI.
- Idea generation scaffold for English, Portuguese, Japanese and Spanish.
- Publishing queue scaffold with rights confirmation.
- Channel connection status endpoint.

## Important current limitations
- Demo trends are synthetic examples, not live platform data.
- No TikTok, Instagram or YouTube account is connected.
- Automatic publishing is not active until each platform's OAuth, app review/permissions and account eligibility are configured.
- The queue is in-memory and resets when the service restarts. Do not use it for production scheduling.
- Before public launch: add authentication, persistent PostgreSQL-backed jobs, object storage, rate limits, audit logs, strict CORS, and secrets in the hosting environment.

## Local run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000.

## Render
Create a separate Python web service from this repository:
- Root directory: `viral_factory`
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Health check: `/api/health`

Do not change the existing `odevi-backend` service.
