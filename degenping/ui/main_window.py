# Copyright (c) 2025 jmenichole
# All rights reserved.

from PyQt6.QtWidgets import (
    QMainWindow, QVBoxLayout, QWidget, QLabel, QTextEdit, QPushButton,
    QHBoxLayout, QGroupBox, QSpinBox, QCheckBox, QLineEdit, QSlider,
    QStatusBar, QProgressBar, QDialog, QMessageBox
)
from PyQt6.QtCore import QThread, pyqtSignal, QTimer
from PyQt6.QtGui import QFont, QTextCursor
from degenping.config import load_config, save_config
from degenping.monitor import Monitor
from degenping.launcher import enable_auto_run, disable_auto_run
from degenping.ui.onboarding import LicenseDialog
import base64
import json
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("degenping")


def check_license(license_token: str) -> dict:
    """Check license validity and return status."""
    if not license_token:
        return {"valid": False, "error": "No license provided"}
    
    try:
        decoded = json.loads(base64.b64decode(license_token))
        expiry = datetime.fromisoformat(decoded.get('e', '2025-01-01'))
        now = datetime.now()
        days_left = (expiry - now).days
        
        return {
            "valid": days_left >= 0,
            "username": decoded.get('u', 'Unknown'),
            "expiry": expiry,
            "days_left": days_left,
            "raw": decoded
        }
    except Exception as e:
        return {"valid": False, "error": str(e)}


class MonitorThread(QThread):
    """Background thread for monitoring."""
    stopped = pyqtSignal()
    alert = pyqtSignal(str)
    status = pyqtSignal(str)
    
    def __init__(self, config):
        super().__init__()
        self.monitor = Monitor(config)
        self._stop = False
    
    def run(self):
        log.info("Monitor thread started")
        while not self._stop:
            try:
                self.status.emit("Monitoring...")
                found = self.monitor.check()
                if found:
                    for line in found:
                        self.alert.emit(line)
            except Exception as e:
                log.error(f"Monitor error: {e}")
                self.status.emit(f"Error: {e}")
            self.msleep(int(self.monitor.config.get("poll_seconds", 2) * 1000))
        self.stopped.emit()
        log.info("Monitor thread stopped")
    
    def stop(self):
        self._stop = True


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🎯 DegenPing")
        self.setGeometry(100, 100, 700, 650)
        
        self.config = load_config()
        self.monitor_thread = None
        
        # Check license before showing window
        license_status = self.check_license_status()
        if not license_status["valid"]:
            self.show_license_dialog(license_status)
            return
        
        self.setup_ui()
        self.apply_config()
        
        # Auto-start if configured
        if self.config.get("auto_run"):
            self.start_monitoring()
    
    def check_license_status(self) -> dict:
        """Check current license status."""
        license_token = self.config.get("license_token")
        return check_license(license_token) if license_token else {"valid": False, "error": "No license"}
    
    def show_license_dialog(self, license_status: dict = None):
        """Show license dialog if license is invalid."""
        dialog = LicenseDialog(self.config.get("license_token"))
        if dialog.exec():
            new_license = dialog.get_license()
            if new_license:
                self.config["license_token"] = new_license
                save_config(self.config)
                QMessageBox.information(self, "✅ Activated", "License activated successfully!")
                self.setup_ui()
                self.apply_config()
            else:
                QMessageBox.critical(self, "❌ Error", "Invalid license key!")
                sys.exit(1)
        else:
            sys.exit(0)
    
    def setup_ui(self):
        """Set up the main UI."""
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Header with tagline
        header = QLabel("🎯 DegenPing")
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        header.setFont(font)
        layout.addWidget(header)
        
        tagline = QLabel("Made for degens, by degens 💎🙌")
        tagline.setStyleSheet("color: #e74c3c; font-style: italic; margin-bottom: 15px;")
        layout.addWidget(tagline)
        
        # License info bar
        license_status = check_license(self.config.get("license_token"))
        if license_status["valid"]:
            license_bar = QLabel(f"🪙 License: <b>{license_status['username']}</b> | ⏰ {license_status['days_left']} days remaining")
            license_bar.setStyleSheet("color: #2ecc71; background: rgba(46, 204, 113, 0.1); padding: 8px; border-radius: 5px;")
            layout.addWidget(license_bar)
        else:
            license_bar = QLabel("⚠️ License check failed!")
            license_bar.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1); padding: 8px; border-radius: 5px;")
            layout.addWidget(license_bar)
        
        layout.addWidget(QLabel(""))  # Spacer
        
        # Keywords section
        keywords_group = QGroupBox("KEYWORDS TO MONITOR")
        keywords_layout = QVBoxLayout()
        
        self.keywords_edit = QTextEdit()
        self.keywords_edit.setMaximumHeight(80)
        self.keywords_edit.setPlaceholderText("Enter keywords, one per line (e.g., $airdrop, $tip)")
        self.keywords_edit.setText("$airdrop\n$triviadrop\n$tip")
        keywords_layout.addWidget(self.keywords_edit)
        
        keywords_group.setLayout(keywords_layout)
        layout.addWidget(keywords_group)
        
        # Settings section
        settings_group = QGroupBox("SETTINGS")
        settings_layout = QVBoxLayout()
        
        # Poll interval
        poll_layout = QHBoxLayout()
        poll_label = QLabel("Poll interval (seconds):")
        self.poll_slider = QSlider(1, 30, 2)
        self.poll_slider.setOrientation(1)  # Horizontal
        self.poll_slider.valueChanged.connect(self.update_poll_label)
        self.poll_label_value = QLabel("2")
        poll_layout.addWidget(poll_label)
        poll_layout.addWidget(self.poll_slider)
        poll_layout.addWidget(self.poll_label_value)
        poll_layout.addStretch()
        settings_layout.addLayout(poll_layout)
        
        # Balance alerts
        self.balance_cb = QCheckBox("Enable balance change alerts")
        settings_layout.addWidget(self.balance_cb)
        
        # Auto-run
        self.autorun_cb = QCheckBox("Auto-run on login")
        self.autorun_cb.stateChanged.connect(self.toggle_auto_run)
        settings_layout.addWidget(self.autorun_cb)
        
        # Crop settings
        crop_label = QLabel("Screen Region (0.0-1.0):")
        settings_layout.addWidget(crop_label)
        
        crop_grid = QHBoxLayout()
        self.crop_top = QLineEdit("0.0")
        self.crop_bottom = QLineEdit("1.0")
        self.crop_left = QLineEdit("0.0")
        self.crop_right = QLineEdit("1.0")
        crop_grid.addWidget(QLabel("Top:"))
        crop_grid.addWidget(self.crop_top)
        crop_grid.addWidget(QLabel("Bottom:"))
        crop_grid.addWidget(self.crop_bottom)
        crop_grid.addWidget(QLabel("Left:"))
        crop_grid.addWidget(self.crop_left)
        crop_grid.addWidget(QLabel("Right:"))
        crop_grid.addWidget(self.crop_right)
        settings_layout.addLayout(crop_grid)
        
        settings_group.setLayout(settings_layout)
        layout.addWidget(settings_group)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        self.start_btn = QPushButton("▶ START MONITORING")
        self.start_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 10px;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover { background-color: #45a049; }
        """)
        self.start_btn.clicked.connect(self.start_monitoring)
        btn_layout.addWidget(self.start_btn)
        
        self.stop_btn = QPushButton("■ STOP")
        self.stop_btn.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 10px;
                border-radius: 5px;
                border: none;
            }
            QPushButton:hover { background-color: #da190b; }
        """)
        self.stop_btn.clicked.connect(self.stop_monitoring)
        self.stop_btn.setEnabled(False)
        btn_layout.addWidget(self.stop_btn)
        
        self.save_btn = QPushButton("💾 SAVE SETTINGS")
        self.save_btn.clicked.connect(self.save_settings)
        btn_layout.addWidget(self.save_btn)
        
        layout.addLayout(btn_layout)
        
        # Alert log
        log_group = QGroupBox("ALERT LOG")
        log_layout = QVBoxLayout()
        
        self.log_edit = QTextEdit()
        self.log_edit.setReadOnly(True)
        self.log_edit.setFont(QFont("Monaco", 10))
        log_layout.addWidget(self.log_edit)
        
        log_group.setLayout(log_layout)
        layout.addWidget(log_group)
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")
        
        # Progress bar
        self.progress = QProgressBar()
        self.progress.setMaximumWidth(100)
        self.status_bar.addPermanentWidget(self.progress)
        self.progress.hide()
    
    def update_poll_label(self, value):
        """Update poll interval label."""
        self.poll_label_value.setText(str(value))
    
    def apply_config(self):
        """Apply config to UI."""
        keywords = self.config.get("keywords", ["$airdrop", "$triviadrop", "$tip"])
        self.keywords_edit.setText("\n".join(keywords))
        
        poll = self.config.get("poll_seconds", 2)
        self.poll_slider.setValue(int(poll))
        
        self.balance_cb.setChecked(self.config.get("enable_balance_alerts", True))
        self.autorun_cb.setChecked(self.config.get("auto_run", False))
        
        self.crop_top.setText(str(self.config.get("crop_top", 0.0)))
        self.crop_bottom.setText(str(self.config.get("crop_bottom", 1.0)))
        self.crop_left.setText(str(self.config.get("crop_left", 0.0)))
        self.crop_right.setText(str(self.config.get("crop_right", 1.0)))
    
    def get_keywords(self) -> list:
        """Get keywords from text edit."""
        text = self.keywords_edit.toPlainText().strip()
        if not text:
            return []
        return [k.strip() for k in text.split("\n") if k.strip()]
    
    def save_settings(self):
        """Save current settings to config."""
        self.config["keywords"] = self.get_keywords()
        self.config["poll_seconds"] = self.poll_slider.value()
        self.config["enable_balance_alerts"] = self.balance_cb.isChecked()
        self.config["auto_run"] = self.autorun_cb.isChecked()
        
        try:
            self.config["crop_top"] = float(self.crop_top.text())
            self.config["crop_bottom"] = float(self.crop_bottom.text())
            self.config["crop_left"] = float(self.crop_left.text())
            self.config["crop_right"] = float(self.crop_right.text())
        except ValueError:
            log.error("Invalid crop values")
        
        save_config(self.config)
        self.status_bar.showMessage("Settings saved!")
        QTimer.singleShot(2000, lambda: self.status_bar.showMessage("Ready"))
    
    def toggle_auto_run(self):
        """Toggle auto-run on login."""
        if self.autorun_cb.isChecked():
            enable_auto_run()
        else:
            disable_auto_run()
    
    def start_monitoring(self):
        """Start the monitoring thread."""
        # Check license before starting
        license_status = check_license(self.config.get("license_token"))
        if not license_status["valid"]:
            QMessageBox.warning(self, "⚠️ License Expired", 
                "Your license has expired!\n\nSend $5 via tip.cc to jmenichole to renew.")
            self.show_license_dialog()
            return
        
        self.save_settings()
        
        if self.monitor_thread and self.monitor_thread.isRunning():
            return
        
        self.monitor_thread = MonitorThread(self.config)
        self.monitor_thread.alert.connect(self.on_alert)
        self.monitor_thread.status.connect(self.on_status)
        self.monitor_thread.stopped.connect(self.on_stopped)
        
        self.monitor_thread.start()
        
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.progress.show()
        self.status_bar.showMessage("Monitoring started...")
    
    def stop_monitoring(self):
        """Stop the monitoring thread."""
        if self.monitor_thread:
            self.monitor_thread.stop()
        
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.progress.hide()
        self.status_bar.showMessage("Monitoring stopped")
    
    def on_alert(self, message: str):
        """Handle alert received."""
        self.log_edit.append(message)
        self.log_edit.moveCursor(QTextCursor.MoveOperation.End)
        self.status_bar.showMessage(f"Alert: {message[:50]}...")
    
    def on_status(self, message: str):
        """Handle status update."""
        self.status_bar.showMessage(message)
    
    def on_stopped(self):
        """Handle thread stopped."""
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.progress.hide()
        self.status_bar.showMessage("Monitoring stopped")
    
    def closeEvent(self, event):
        """Handle window close."""
        self.stop_monitoring()
        event.accept()

