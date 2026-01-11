# Copyright (c) 2025 jmenichole
# All rights reserved.

import json
import os
from pathlib import Path

CONFIG_DIR = Path.home() / ".degenping"
CONFIG_FILE = CONFIG_DIR / "config.json"
LICENSE_FILE = CONFIG_DIR / "license.key"

def ensure_dir():
    CONFIG_DIR.mkdir(exist_ok=True)

def load_config():
    """Load config from file, return defaults if not exists."""
    if not CONFIG_FILE.exists():
        # Return default config - onboarding will set up actual values
        return {
            "has_completed_onboarding": False,
        }
    
    try:
        with open(CONFIG_FILE) as f:
            config = json.load(f)
            # Ensure has_completed_onboarding exists for backward compatibility
            if "has_completed_onboarding" not in config:
                config["has_completed_onboarding"] = False
            return config
    except Exception as e:
        print(f"Error loading config: {e}")
        return {"has_completed_onboarding": False}

def save_config(config: dict):
    """Save config to file."""
    ensure_dir()
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

def get_license():
    """Read license file."""
    if not LICENSE_FILE.exists():
        return None
    try:
        with open(LICENSE_FILE) as f:
            return f.read().strip()
    except:
        return None

def save_license(key: str):
    """Save license key."""
    ensure_dir()
    with open(LICENSE_FILE, "w") as f:
        f.write(key)

