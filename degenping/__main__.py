# Copyright (c) 2025 jmenichole
# All rights reserved.

import sys
import base64
import json
from datetime import datetime
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import Qt
from degenping.config import load_config, save_config
from degenping.ui.onboarding import OnboardingDialog, LicenseDialog
from degenping.ui.main_window import MainWindow, check_license
from degenping.launcher import enable_auto_run
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("degenping")


def parse_license_from_args() -> str:
    """Parse license token from command line arguments."""
    # Check for ?license=TOKEN in args (from download URL)
    for arg in sys.argv:b
        if 'license=' in arg:
            try:
                token = arg.split('license=')[1].split('&')[0]
                log.info(f"Found license token in args")
                return token
            except:
                pass
    return None


def main():
    """Main entry point."""
    app = QApplication(sys.argv)
    app.setStyle("Fusion")  # Use Fusion style for cleaner look
    
    # Check for license in command line args (from install link)
    license_token = parse_license_from_args()
    
    # Load config
    config = load_config()
    
    # If license in args, save it to config
    if license_token and not config.get("license_token"):
        config["license_token"] = license_token
        save_config(config)
        log.info(f"Saved license token from install link")
    
    # Check license status
    current_license = config.get("license_token")
    license_status = check_license(current_license) if current_license else {"valid": False}
    
    # CHECK IF ONBOARDING NEEDED
    if not config.get("has_completed_onboarding", False):
        log.info("First run - showing onboarding dialog")
        
        # Show license dialog first if no valid license
        if not license_status["valid"]:
            license_dialog = LicenseDialog(current_license)
            if license_dialog.exec() == LicenseDialog.DialogCode.Accepted:
                new_license = license_dialog.get_license()
                if new_license:
                    config["license_token"] = new_license
                    save_config(config)
                    license_status = check_license(new_license)
                else:
                    log.info("No valid license provided")
                    sys.exit(0)
            else:
                sys.exit(0)
        
        onboarding = OnboardingDialog(config.get("license_token"))
        if onboarding.exec() == OnboardingDialog.DialogCode.Accepted:
            settings = onboarding.get_settings()
            config.update(settings)
            save_config(config)
            
            # Enable auto-run if selected
            if settings.get("auto_run"):
                enable_auto_run()
            
            log.info(f"Onboarding complete. Keywords: {settings['keywords']}")
        else:
            log.info("User cancelled onboarding")
            sys.exit(0)
    
    # Check license before showing main window
    current_license = config.get("license_token")
    license_status = check_license(current_license) if current_license else {"valid": False}
    
    if not license_status["valid"]:
        # Show license dialog
        license_dialog = LicenseDialog(current_license)
        if license_dialog.exec() == LicenseDialog.DialogCode.Accepted:
            new_license = license_dialog.get_license()
            if new_license:
                config["license_token"] = new_license
                save_config(config)
                license_status = check_license(new_license)
            else:
                sys.exit(0)
        else:
            sys.exit(0)
    
    # Show main window
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

