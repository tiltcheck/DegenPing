"""UI components for DegenPing"""
# Copyright (c) 2025 jmenichole
# All rights reserved.

import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QPushButton, QLabel, QSpinBox, QCheckBox, QTextEdit, QGroupBox, QHBoxLayout
from PyQt6.QtCore import QThread, pyqtSignal
from PyQt6.QtGui import QFont, QTextCursor
from degenping.config import load_config, save_config, get_license
from degenping.payment import verify_license
from degenping.monitor import Monitor
from degenping.launcher import enable_auto_run, disable_auto_run
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("degenping")

class MonitorThread(QThread):
    stopped = pyqtSignal()
    
    def __init__(self, config):
        super().__init__()
        self.monitor = Monitor(config)
        self._stop = False
    
    def run(self):
        log.info("Monitor thread started")
        while not self._stop:
            try:
                found = self.monitor.check()
                if found:
                    for line in found:
                        self.alert.emit(line)
            except Exception as e:
                log.error(f"Monitor error: {e}")
            self.msleep(int(self.monitor.config.get("poll_seconds", 2) * 1000))
        self.stopped.emit()
        log.info("Monitor thread stopped")
    
    def stop(self):
        self._stop = True

class MainWindow(QMainWindow):
    """Main application window with custom onboarding keywords."""
    
    alert = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DegenPing")
        self.setGeometry(100, 100, 700, 500)
        self.config = load_config()
        self.setup_ui()
    
    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        header = QLabel("🎯 DegenPing")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        header.setFont(font)
        layout.addWidget(header)
        
        # Keywords from onboarding config
        keywords_group = QGroupBox("KEYWORDS TO MONITOR")
        keywords_layout = QVBoxLayout()
        
        self.keywords_edit = QTextEdit()
        self.keywords_edit.setMaximumHeight(80)
        keywords = self.config.get("keywords", ["$airdrop", "$triviadrop", "$tip"])
        self.keywords_edit.setText("\n".join(keywords))
        keywords_layout.addWidget(self.keywords_edit)
        
        keywords_group.setLayout(keywords_layout)
        layout.addWidget(keywords_group)
        
        # Settings
        settings_group = QGroupBox("SETTINGS")
        settings_layout = QVBoxLayout()
        
        poll_layout = QHBoxLayout()
        poll_label = QLabel("Poll interval (seconds):")
        self.poll_spin = QSpinBox()
        self.poll_spin.setValue(self.config.get("poll_seconds", 2))
        self.poll_spin.setMinimum(1)
        self.poll_spin.setMaximum(30)
        poll_layout.addWidget(poll_label)
        poll_layout.addWidget(self.poll_spin)
        poll_layout.addStretch()
        settings_layout.addLayout(poll_layout)
        
        self.balance_cb = QCheckBox("Enable balance change alerts")
        self.balance_cb.setChecked(self.config.get("enable_balance_alerts", True))
        settings_layout.addWidget(self.balance_cb)
        
        self.autorun_cb = QCheckBox("Auto-run on login")
        self.autorun_cb.setChecked(self.config.get("auto_run", False))
        settings_layout.addWidget(self.autorun_cb)
        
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
        self.statusBar().showMessage("Ready")
        
        self.monitor_thread = None
    
    def get_keywords(self):
        text = self.keywords_edit.toPlainText().strip()
        if not text:
            return []
        return [k.strip() for k in text.split("\n") if k.strip()]
    
    def save_settings(self):
        self.config["keywords"] = self.get_keywords()
        self.config["poll_seconds"] = self.poll_spin.value()
        self.config["enable_balance_alerts"] = self.balance_cb.isChecked()
        self.config["auto_run"] = self.autorun_cb.isChecked()
        save_config(self.config)
        self.statusBar().showMessage("Settings saved!")
    
    def start_monitoring(self):
        self.save_settings()
        if self.monitor_thread and self.monitor_thread.isRunning():
            return
        self.monitor_thread = MonitorThread(self.config)
        self.monitor_thread.alert.connect(self.on_alert)
        self.monitor_thread.start()
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.statusBar().showMessage("Monitoring started...")
    
    def stop_monitoring(self):
        if self.monitor_thread:
            self.monitor_thread.stop()
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.statusBar().showMessage("Monitoring stopped")
    
    def on_alert(self, message):
        self.log_edit.append(message)
        self.log_edit.moveCursor(QTextCursor.MoveOperation.End)
    
    def closeEvent(self, event):
        self.stop_monitoring()
        event.accept()

