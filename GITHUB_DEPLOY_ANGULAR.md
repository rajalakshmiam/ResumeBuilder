
# GitHub → Deploy Guide (Angular + FastAPI)

## 1) Create repo & push
```bash
git init
git add .
git commit -m "Initial commit: Angular + FastAPI Resume Builder"
# If you have GitHub CLI:
gh repo create resume-builder-angular --public --source=. --remote=origin --push
# Otherwise:
# Create an empty repo on GitHub, then:
# git remote add origin https://github.com/<you>/resume-builder-angular.git
# git branch -M main
# git push -u origin main
```

## 2) Run in GitHub Codespaces
- Open the repo → **Code → Codespaces → Create codespace**.
- Terminal 1:
  ```bash
  cd server && uvicorn app.main:app --host 0.0.0.0 --port 8000
  ```
- Terminal 2:
  ```bash
  cd web-angular && npm run dev
  ```

## 3) Deploy
### Backend → Render.com (or Railway)
- New **Web Service** from repo, Root directory: `server/`  
- Build Command: `pip install -r requirements.txt`  
- Start Command: `uvicorn app.main:app --host 0.0.0.0 --port 8000`  
- Note your backend URL, e.g., `https://your-backend.onrender.com`

### Frontend → Vercel (or Netlify)
- Import GitHub repo, set **Root Directory**: `web-angular/`  
- Build: `npm run build`  
- Output: `dist`  
- If your app needs a custom API base, add a small script tag in `web-angular/src/index.html` before build:
  ```html
  <script>window.__API_BASE__='https://your-backend.onrender.com';</script>
  ```

## 4) Docker (run locally)
```bash
docker compose up --build
# Frontend: http://localhost:4200
# Backend:  http://localhost:8000
```
