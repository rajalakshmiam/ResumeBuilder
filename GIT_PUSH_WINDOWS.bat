
@echo off
set /p REPO=Enter GitHub repo name (e.g. resume-builder-angular): 
git init
git add .
git commit -m "Initial commit: Angular + FastAPI Resume Builder"
git branch -M main
set /p REMOTE=Enter remote URL (https://github.com/<you>/%REPO%.git): 
git remote add origin %REMOTE%
git push -u origin main
