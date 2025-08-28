
#!/usr/bin/env bash
set -e
read -p "Repo name (e.g. resume-builder-angular): " REPO
git init
git add .
git commit -m "Initial commit: Angular + FastAPI Resume Builder"
git branch -M main
read -p "Remote URL (https://github.com/<you>/$REPO.git): " REMOTE
git remote add origin "$REMOTE"
git push -u origin main
