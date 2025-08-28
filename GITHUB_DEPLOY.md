# GitHub Deployment Guide (Angular + FastAPI)

## 1) Push repo
```bash
git init
git add .
git commit -m "Initial commit: Resume Builder Angular"
git branch -M main
git remote add origin https://github.com/<your-username>/resume-builder-angular.git
git push -u origin main
```

## 2) Run with Codespaces
- Open your repo on GitHub → Code → Codespaces → Create codespace
- Backend: `cd server && uvicorn app.main:app --host 0.0.0.0 --port 8000`
- Frontend: `cd web-angular && npm start`
- Ports 8000 and 4200 will be forwarded.

## 3) Deploy Backend (Render/Railway)
- Root directory: `server/`
- Build: `pip install -r requirements.txt`
- Start: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
- Note backend URL, e.g., `https://your-backend.onrender.com`

## 4) Deploy Frontend (Vercel/Netlify)
- Root directory: `web-angular/`
- Build Command: `npm run build`
- Output Directory: `dist`
- Env: set `window.__API_BASE__` in `index.html` to your backend URL before build.

## 5) Docker Compose (local)
```bash
docker compose up --build
# Frontend: http://localhost:4200
# Backend: http://localhost:8000
```
