# Perfect Resume Builder (Angular + FastAPI) — Desktop & Mobile Plug‑and‑Play

This monorepo includes:
- **server/** — FastAPI (ATS analysis engine)
- **web-angular/** — Angular frontend (standalone components)
- **desktop/** — Electron app for .exe/.dmg/AppImage
- **mobile/** — Capacitor wrapper for Android/iOS builds
- **scripts/** — one‑click dev scripts

## Dev — one command
### Windows
Double‑click `run_all_windows.bat` (starts FastAPI + Angular dev server + Electron).

### macOS/Linux
```bash
./run_all_unix.sh
```

Backend: `http://localhost:8000` · Angular dev: `http://localhost:4200`

## Build Desktop Installers
```bash
# Build Angular once
cd web-angular && npm i && npm run build && cd ..

# Package Electron
cd desktop
npm i
npm run build     # copies web build
npm run make      # creates installers in desktop/dist/
```

## Build Mobile (Android/iOS)
```bash
# Build Angular output
cd web-angular && npm i && npm run build && cd ..

cd mobile
npm i
npm run sync      # copies web-angular/dist -> mobile/www and syncs platforms

# Android
npm run android   # opens Android Studio to build APK

# iOS (on macOS)
npm run ios       # opens Xcode to archive/sign
```
