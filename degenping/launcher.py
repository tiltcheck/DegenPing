# Copyright (c) 2025 jmenichole
# All rights reserved.

import os
import plistlib
from pathlib import Path

LAUNCHD_DIR = Path.home() / "Library/LaunchAgents"
PLIST_NAME = "com.jmenichole.degenping.plist"

def create_launch_plist(script_path: str):
    """Create a launchd plist to run DegenPing on login."""