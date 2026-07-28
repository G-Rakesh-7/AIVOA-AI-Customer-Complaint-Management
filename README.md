# AIVOA Complaint Management System

AI-powered customer complaint management system for pharmaceutical manufacturing,
built for the AIVOA.ai AI Product Engineer (Fresher) take-home assignment.

## Scope note
Per the assignment ("Production-grade OCR or document parsing is not required"),
this build accepts text and PDF complaints (basic text extraction, no OCR/audio/
email parsing). Two bonus AI features are implemented: Completeness Checker and
CAPA Recommendation.

## Stack
- Frontend: React + Vite + Redux Toolkit + Axios
- Backend: FastAPI
- AI: LangGraph + Groq (gemma2-9b-it)
- Database: MySQL (SQLAlchemy + Pydantic)

## Folder structure
See `docs` in the repo history / prior conversation — matches the finalized
`aivoa-complaints/` tree exactly (backend/app split into config, api, graph,
prompts, services, database, utils; frontend/src split into api, redux, pages,
components, assets, styles).

## Run order

### Backend
```bash
cd backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp ../.env.example .env      # fill in your real Groq key + MySQL credentials
mysql -u root -p -e "CREATE DATABASE aivoa;"
uvicorn app.main:app --reload
```
API docs: http://localhost:8000/docs

### Frontend
```bash
cd frontend
npm install
npm run dev
```
App: http://localhost:5173

## API endpoints
- `POST /upload` — upload a PDF/TXT file, returns extracted raw text
- `POST /analyze` — run raw complaint text through the LangGraph pipeline
- `POST /complaints` — save a complaint
- `GET /complaints` — list all complaints
- `GET /complaints/{id}` — fetch one complaint

## Future improvements
Audio transcription, image OCR, email (.eml) parsing, root cause prediction,
confidence scoring, duplicate detection, delete endpoint, authentication.
