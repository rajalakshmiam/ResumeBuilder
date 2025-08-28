@echo off
setlocal
cd /d "%~dp0"
if not exist .venv (
  echo [Server] Creating virtual environment...
  py -3 -m venv .venv || python -m venv .venv
)
call .venv\Scripts\activate
echo [Server] Installing requirements...
pip install -r requirements.txt
echo [Server] Starting FastAPI at http://localhost:8000
uvicorn app.main:app --host 0.0.0.0 --port 8000
endlocal
