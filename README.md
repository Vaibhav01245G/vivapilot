# VivaPilot — Autonomous AI Oral Code Examiner

Built for LNCT Bhopal AIML Minor Project, V Sem 2025-26.

## Quick Start (Local)

### 1. Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # then fill MONGODB_URI & GEMINI_API_KEY
uvicorn app.main:app --reload --port 8000