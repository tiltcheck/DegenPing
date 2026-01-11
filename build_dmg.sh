#!/bin/bash
# Copyright (c) 2025 jmenichole
# All rights reserved.

# Build script for macOS DMG distribution
# Usage: ./build_dmg.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

APP_NAME="DegenPing"
VERSION="1.0.0"
DMG_NAME="${APP_NAME}-${VERSION}-macOS"

echo "🔨 Building ${APP_NAME} ${VERSION} for macOS..."

# Check for py2app
if ! command -v py2app &> /dev/null; then
    echo "Installing py2app..."
    pip install py2app
fi

# Clean previous builds
echo "🧹 Cleaning previous builds..."
rm -rf build dist "${DMG_NAME}.dmg"

# Create the application
echo "📦 Creating application bundle..."
python setup.py py2app

# Verify the app was created
if [ ! -d "dist/${APP_NAME}.app" ]; then
    echo "❌ Error: Application bundle not created"
    exit 1
fi

# Create DMG
echo "💿 Creating DMG..."
if command -v create-dmg &> /dev/null; then
    create-dmg \
        --volname "${APP_NAME}" \
        --volicon "dist/${APP_NAME}.app/Contents/Resources/AppIcon.icns" \
        --background "resources/dmg_background.png" \
        --window-pos 200 200 \
        --window-size 600 400 \
        --icon-size 100 \
        --icon "${APP_NAME}.app" 150 170 \
        --hide-extension "${APP_NAME}.app" \
        --app-drop-link 450 170 \
        "${DMG_NAME}.dmg" \
        "dist/"
else
    # Fallback: create a simple DMG using hdiutil
    echo "create-dmg not found, using hdiutil..."
    hdiutil create -volname "${APP_NAME}" -srcfolder dist -ov -format UDZO "${DMG_NAME}.dmg"
fi

echo ""
echo "✅ Build complete!"
echo "   Output: ${DMG_NAME}.dmg"
echo ""
echo "📝 Next steps:"
echo "   1. Sign the DMG: codesign --sign \"Developer ID Application: Your Name\" ${DMG_NAME}.dmg"
echo "   2. Notarize: xcrun altool --notarize-app -f ${DMG_NAME}.dmg --apiKey YOUR_API_KEY --apiSecret YOUR_API_SECRET"
echo "   3. Staple: xcrun stapler staple ${DMG_NAME}.dmg"

