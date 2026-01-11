# Copyright (c) 2025 jmenichole
# All rights reserved.

import requests

GUMROAD_PRODUCT_ID = "YOUR_PRODUCT_ID_HERE"
GUMROAD_API_URL = "https://api.gumroad.com/v2/licenses/verify"

def verify_license(license_key: str) -> bool:
    """Validate license key with Gumroad."""