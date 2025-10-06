# Zoho-like Platform — Phase 1 Day 1 Scaffold
**created:** 2025-10-06 08:06:27
# **Aurthor:** Stephen Njuguna

## Purpose
This scaffold contains the minimal project structure to start Phase 1 (Project Foundation).
It includes a FastAPI backend skeleton, a Vite + React TypeScript frontend skeleton,
a Docker Compose file to run services locally, and a project history log.

## What's included
- `docker-compose.yml` : local dev compose bringing up postgres, backend, frontend
- `backend/` : FastAPI app skeleton, Dockerfile, requirements
- `frontend/` : Vite + React TypeScript skeleton, Dockerfile, basic components
- `.env.example` : example environment variables
- `project_history.md` : changelog (we'll append daily)

## Quick start (requires Docker & docker-compose)
1. Copy `.env.example` to `.env` and edit if needed.
2. From this folder run:
   ```bash
   docker-compose up --build
   ```
3. Backend will be available at `http://localhost:8000` and frontend at `http://localhost:5173` (Vite).

## Notes (Day 1)
- This is a development scaffold. For production, add proper secrets management, volumes, and CI.
- Next steps (Day 2): finalize Figma wireframes, add OpenAPI spec, seed script for DB.
