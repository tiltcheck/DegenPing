# 🪙 DegenPing

**Made for degens, by degens** 💎🙌

Degen balance + keyword alerts for macOS and Windows. Monitor Discord messages and gambling sites for airdrops, tips, trivia rewards, and balance changes.

Copyright (c) 2025 jmenichole

---

## Table of Contents

- [Features](#features)
- [Pricing](#pricing)
- [License System](#license-system)
- [Installation](#installation)
  - [macOS](#macos)
  - [Windows](#windows)
- [License Dashboard](#license-dashboard)
  - [Admin Dashboard](#admin-dashboard)
  - [User License Check](#user-license-check)
- [Building from Source](#building-from-source)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## Features

🎯 **Custom Keyword Alerts:**
- `$airdrop` - Get alerts when airdrops are announced
- `$triviadrop` - Get alerts for trivia rewards
- `$tip` - Get alerts when tips are happening
- `rain` - Get alerts for rain events (web/gambling)

💰 **Balance Change Alerts** - Monitor gambling sites for balance threshold changes ($20, $50, $500+)

⚡ **Configurable Poll Speed** - Set poll interval from 1-30 seconds (default: 2 seconds)

🔄 **Auto-Run on Login** - Start monitoring automatically when you log in

---

## Pricing

| Plan | Price | Features |
|------|-------|----------|
| **🎁 Free Trial** | FREE | 2 days, $airdrop + $20 balance alerts |
| **💰 Monthly** | $5/mo | All keywords, all balance alerts, 30 days |
| **🚀 Yearly** | $40/yr | All features, 365 days (save 33%) |

### How to Pay

1. Send payment via **tip.cc** to **jmenichole** in Discord
2. I'll manually activate your license in the dashboard
3. You'll receive a license key to paste into the app

---

## License System

DegenPing uses a **license token system** to manage access:

### License Token Format
```json
{
  "u": "username",
  "e": "2025-02-15",
  "p": "monthly",
  "v": 1
}
```
- Base64 encoded and provided as a text key
- Contains username, expiry date, and plan type
- App validates license on startup
- Expired licenses show upgrade dialog

### Plan Comparison

| Feature | Trial | Monthly | Yearly |
|---------|-------|---------|--------|
| $airdrop alerts | ✅ | ✅ | ✅ |
| $triviadrop alerts | ❌ | ✅ | ✅ |
| $tip alerts | ❌ | ✅ | ✅ |
| rain alerts | ❌ | ✅ | ✅ |
| $20 balance alerts | ✅ | ✅ | ✅ |
| $50/$500 balance alerts | ❌ | ✅ | ✅ |
| Duration | 2 days | 30 days | 365 days |
| Price | FREE | $5 | $40 |

---

## Installation

### macOS

```bash
# Download DegenPing-1.0.0-macOS.dmg
# Open DMG and drag to Applications
# Launch DegenPing
```

### Windows

```bash
# Download DegenPing-1.0.0-Windows.exe
# Run installer
# Launch from Start Menu
```

**Note:** Tesseract OCR required on Windows. Download from: https://github.com/UB-Mannheim/tesseract/wiki

---

## License Dashboard

### Admin Dashboard
🔗 **https://jmenichole.github.io/DegenPing/dashboard/**

**Passkey:** `moon2025`

Manage all user licenses:
- Add/update users with plan selection
- Generate license keys
- Track revenue and active users
- Remove expired users

### User License Check
🔗 **https://jmenichole.github.io/DegenPing/dashboard/check.html**

Users can:
- Paste license key to check status
- See days remaining
- View upgrade options if expired

---

## Building from Source

### macOS

```bash
pip install py2app
chmod +x build_dmg.sh
./build_dmg.sh
```

### Windows

```cmd
pip install pyinstaller
build_windows.bat
```

---

## Troubleshooting

### OCR Not Working

- **macOS:** `brew install tesseract`
- **Windows:** Download Tesseract from GitHub

### No Alerts Appearing

1. Check that Discord/gambling window is visible
2. Verify keywords match format (e.g., `$airdrop`)
3. Try reducing poll interval

### License Issues

1. Delete `~/.degenping/config.json` to reset
2. Contact me in Discord for renewal

---

## Degen Lingo

| Term | Meaning |
|------|---------|
| **Airdrop** | Free tokens distributed to community |
| **Triviadrop** | Quiz-based reward drops |
| **Tip** | Community tip/rain events |
| **Rain** | Random token distributions |
| **Degen** | High-risk crypto trader |
| **Moon** | When price goes up 📈 |
| **Rug** | Project scam/abandonment |
| **Gem** | Promising low-cap token |
| **Alpha** | Insider information |

---

## License

PROPRIETARY / NO REDISTRIBUTION:

This software is proprietary. Personal use only. No copying, modifying, publishing, distributing, or selling without written permission.

**Payment via tip.cc to jmenichole in Discord.**

Copyright (c) 2025 jmenichole  
All rights reserved.
