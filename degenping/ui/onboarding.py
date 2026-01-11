# Copyright (c) 2025 jmenichole
# All rights reserved.

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QGroupBox, QCheckBox, QSpinBox, QPushButton, QLabel, QHBoxLayout, QLineEdit, QTextEdit
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
import base64
import json
import os
from datetime import datetime


class LicenseDialog(QDialog):
    """License activation dialog for expired or new users."""
    
    def __init__(self, license_token: str = None):
        super().__init__()
        self.setWindowTitle("🔒 DegenPing License")
        self.setGeometry(100, 100, 450, 350)
        self.license_token = license_token
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Header with tagline
        header = QLabel("🔒 License Required")
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        header.setFont(font)
        header.setStyleSheet("color: #f39c12; margin-bottom: 5px;")
        layout.addWidget(header)
        
        tagline = QLabel("Made for degens, by degens 💎🙌")
        tagline.setStyleSheet("color: #e74c3c; font-style: italic; margin-bottom: 15px;")
        layout.addWidget(tagline)
        
        if self.license_token:
            # Show license info
            try:
                decoded = json.loads(base64.b64decode(self.license_token))
                expiry = datetime.fromisoformat(decoded.get('e', '2025-01-01'))
                days_left = (expiry - datetime.now()).days
                
                if days_left < 0:
                    status = f"❌ Expired {abs(days_left)} days ago"
                    status_color = "#e74c3c"
                else:
                    status = f"⏰ {days_left} days remaining"
                    status_color = "#f39c12"
                
                info = QLabel(f"""
<b>Current License:</b><br>
Username: {decoded.get('u', 'Unknown')}<br>
Expires: {expiry.strftime('%Y-%m-%d')}<br>
Status: <span style="color: {status_color}">{status}</span>
                """)
                info.setStyleSheet("background: rgba(255,255,255,0.1); padding: 15px; border-radius: 8px;")
                info.setAlignment(Qt.AlignmentFlag.AlignLeft)
                layout.addWidget(info)
                
                expired_msg = QLabel("⚠️ Your license has expired! Pay $5 to renew.")
                expired_msg.setStyleSheet("color: #e74c3c; font-size: 14px; margin: 15px 0;")
                layout.addWidget(expired_msg)
                
            except Exception as e:
                error = QLabel(f"❌ Invalid license: {str(e)}")
                error.setStyleSheet("color: #e74c3c;")
                layout.addWidget(error)
        else:
            info = QLabel("Enter your license key to activate DegenPing.")
            info.setStyleSheet("color: #aaa; margin-bottom: 10px;")
            layout.addWidget(info)
        
        # How to get license
        howto = QLabel("""
💡 <b>How to get a license:</b><br>
1. Send $5 via tip.cc to jmenichole in Discord<br>
2. I'll generate a license key and send it to you<br>
3. Paste it below and click Activate
        """)
        howto.setStyleSheet("background: rgba(243, 156, 18, 0.1); padding: 12px; border-radius: 8px; border-left: 3px solid #f39c12;")
        layout.addWidget(howto)
        
        # License key input
        layout.addWidget(QLabel("License Key:"))
        self.license_input = QLineEdit()
        self.license_input.setPlaceholderText("Paste your license key here...")
        layout.addWidget(self.license_input)
        
        layout.addStretch()
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        activate_btn = QPushButton("✅ Activate")
        activate_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 10px 20px;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover { background-color: #2ecc71; }
        """)
        activate_btn.clicked.connect(self.activate)
        btn_layout.addWidget(activate_btn)
        
        cancel_btn = QPushButton("❌ Exit")
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)
        
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
    
    def activate(self):
        license_key = self.license_input.text().strip()
        if not license_key:
            QLabel("Please enter a license key!").show()
            return
        
        try:
            decoded = json.loads(base64.b64decode(license_key))
            if 'u' not in decoded or 'e' not in decoded:
                raise ValueError("Invalid license format")
            
            self.accepted_license = license_key
            self.accept()
        except Exception as e:
            QLabel(f"Invalid license key: {str(e)}").show()
    
    def get_license(self):
        return getattr(self, 'accepted_license', None)


class OnboardingDialog(QDialog):
    """First-run onboarding dialog for custom alert selection."""
    
    def __init__(self, license_token: str = None):
        super().__init__()
        self.setWindowTitle("🎯 DegenPing Setup")
        self.setGeometry(100, 100, 500, 600)
        self.setMinimumSize(450, 550)
        self.license_token = license_token
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Header with tagline
        header = QLabel("🎯 DegenPing Setup")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        header.setFont(font)
        header.setStyleSheet("color: #4CAF50; margin-bottom: 5px;")
        layout.addWidget(header)
        
        tagline = QLabel("Made for degens, by degens 💎🙌")
        tagline.setStyleSheet("color: #e74c3c; font-style: italic; margin-bottom: 15px;")
        layout.addWidget(tagline)
        
        # Show license info if provided
        if self.license_token:
            try:
                decoded = json.loads(base64.b64decode(self.license_token))
                expiry = datetime.fromisoformat(decoded.get('e', '2025-01-01'))
                days_left = (expiry - datetime.now()).days
                
                license_info = QLabel(f"🪙 Licensed to: <b>{decoded.get('u', 'Degen')}</b> | ⏰ {days_left} days remaining")
                license_info.setStyleSheet("color: #2ecc71; background: rgba(46, 204, 113, 0.1); padding: 8px; border-radius: 5px;")
                layout.addWidget(license_info)
                layout.addWidget(QLabel(""))
            except:
                pass
        
        subheader = QLabel("Choose which alerts you want:\n")
        subheader.setStyleSheet("color: #888;")
        layout.addWidget(subheader)
        
        # Discord Alerts Group
        discord_group = QGroupBox("DISCORD ALERTS")
        discord_layout = QVBoxLayout()
        
        self.airdrop_cb = QCheckBox("$airdrop - Get alerts when airdrops are announced")
        self.airdrop_cb.setChecked(True)
        discord_layout.addWidget(self.airdrop_cb)
        
        self.triviadrop_cb = QCheckBox("$triviadrop - Get alerts for trivia rewards")
        self.triviadrop_cb.setChecked(True)
        discord_layout.addWidget(self.triviadrop_cb)
        
        self.tip_cb = QCheckBox("$tip - Get alerts when tips are happening")
        self.tip_cb.setChecked(True)
        discord_layout.addWidget(self.tip_cb)
        
        self.rain_cb = QCheckBox("rain - Get alerts for rain events (web/gambling)")
        self.rain_cb.setChecked(False)
        discord_layout.addWidget(self.rain_cb)
        
        discord_group.setLayout(discord_layout)
        layout.addWidget(discord_group)
        
        # Balance Alerts Group
        balance_group = QGroupBox("BALANCE ALERTS (Web/Gambling)")
        balance_layout = QVBoxLayout()
        
        self.balance_cb = QCheckBox("Balance changes ($20, $50, $500+)")
        self.balance_cb.setChecked(True)
        balance_layout.addWidget(self.balance_cb)
        
        balance_note = QLabel("(Monitors for balance threshold changes on betting sites)")
        balance_note.setStyleSheet("color: #888; font-size: 11px;")
        balance_layout.addWidget(balance_note)
        
        balance_group.setLayout(balance_layout)
        layout.addWidget(balance_group)
        
        # Settings Group
        settings_group = QGroupBox("SETTINGS")
        settings_layout = QVBoxLayout()
        
        poll_label = QLabel("Poll interval (seconds):")
        settings_layout.addWidget(poll_label)
        
        poll_layout = QHBoxLayout()
        self.poll_spin = QSpinBox()
        self.poll_spin.setValue(2)
        self.poll_spin.setMinimum(1)
        self.poll_spin.setMaximum(30)
        self.poll_spin.setStyleSheet("padding: 5px;")
        poll_layout.addWidget(self.poll_spin)
        poll_layout.addStretch()
        settings_layout.addLayout(poll_layout)
        
        self.autorun_cb = QCheckBox("Auto-run on login")
        self.autorun_cb.setChecked(False)
        settings_layout.addWidget(self.autorun_cb)
        
        settings_group.setLayout(settings_layout)
        layout.addWidget(settings_group)
        
        layout.addStretch()
        
        # Save button
        btn = QPushButton("✓ SAVE & START MONITORING")
        btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding: 12px;
                border-radius: 8px;
                border: none;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        btn.setMinimumHeight(50)
        btn.clicked.connect(self.accept)
        layout.addWidget(btn)
        
        self.setLayout(layout)
    
    def get_settings(self) -> dict:
        """Return onboarding settings as dict"""
        keywords = []
        if self.airdrop_cb.isChecked():
            keywords.append("$airdrop")
        if self.triviadrop_cb.isChecked():
            keywords.append("$triviadrop")
        if self.tip_cb.isChecked():
            keywords.append("$tip")
        if self.rain_cb.isChecked():
            keywords.append("rain")
        
        return {
            "has_completed_onboarding": True,
            "keywords": keywords,
            "enable_balance_alerts": self.balance_cb.isChecked(),
            "balance_thresholds": [[500, 3], [50, 1], [20, 1]],
            "keyword_dedup_ttl": 600,
            "poll_seconds": self.poll_spin.value(),
            "crop_top": 0.0,
            "crop_bottom": 1.0,
            "crop_left": 0.0,
            "crop_right": 1.0,
            "auto_run": self.autorun_cb.isChecked(),
            "license_token": self.license_token,
        }

