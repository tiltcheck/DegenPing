# Copyright (c) 2025 jmenichole
# All rights reserved.

import time
import subprocess
import Quartz
import pytesseract
from PIL import Image
import logging
import re

log = logging.getLogger("degenping.monitor")

def play_sound(times: int = 1, sound_file: str = "/System/Library/Sounds/Ping.aiff", gap: float = 0.25):
    """Play sound N times."""