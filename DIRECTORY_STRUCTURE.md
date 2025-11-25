# Directory Structure

This monorepo has three main directories: `backend/` (FastAPI app with `core/` blockchain & models, `services/` for annealer/payment/routing/jobs, plus `main.py`, `db.py`, `config.py`), `frontend/` (React+TypeScript Vite with `src/components/` UI, `api.ts`, `App.tsx`), and `api/` (Vercel serverless wrapper). Root contains deployment configs (`vercel.json`, `railway.json`) and docs.
