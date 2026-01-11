op
- [x] degenping/ui/main_window.py - Main window with license check + tagline
- [x] degenping/__main__.py - Entry point with license validation
- [x] degenping/config.py - Config with license_token support

## License Dashboard (GitHub Pages)
- [x] dashboard/index.html - Full license management dashboard
- [x] dashboard/data/licenses.json - User license data storage

## Build & Documentation
- [x] requirements-windows.txt - Windows dependencies
- [x] build_dmg.sh - macOS DMG builder
- [x] build_windows.bat - Windows EXE builder
- [x] README.md - Complete docs with pricing & dashboard guide

## Features Implemented:
✅ "Made for degens, by degens" tagline on all UI screens
✅ $5/30-day license system via tip.cc
✅ License dashboard for managing users
✅ Install links with embedded license tokens
✅ Auto-expiration after 30 days
✅ License renewal workflow
✅ Custom onboarding with keyword selection

## How It Works:
1. User pays $5 via tip.cc in Discord
2. You add them to dashboard with pay date
3. Generate install link with license token
4. User installs - gets 30 days of access
5. After 30 days, app pauses until renewal

## Deployment:
1. Push `dashboard/` folder to GitHub Pages
2. Upload DMG/EXE to GitHub Releases
3. Update BASE_URL in dashboard/index.html to point to downloads

