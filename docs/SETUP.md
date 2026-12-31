# Local Development Setup

## Backend
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Frontend
```powershell
cd frontend
npm install
npm run dev
```

## Docker Compose
```powershell
docker compose up --build
```
