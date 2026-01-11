# Copyright (c) 2025 jmenichole
# All rights reserved.

from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit, QCheckBox

class TermsDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DegenPing — Terms & License")
        self.setGeometry(100, 100, 500, 400)

# Onboarding dialog for custom alert selection
from degenping.ui.onboarding import OnboardingDialog, LicenseDialog

# Main application window
from degenping.ui.main_window import MainWindow

