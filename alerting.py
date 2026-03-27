# alerting.py - show popup and log alert to console
import os, threading
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtCore import QTimer
from config import ALERT_FRAMES_DIR

def do_alert(patient_id, title, message, frame=None, parent=None):
    print('[ALERT]', title, message)
    try:
        # Show Qt popup in the main thread via QTimer if parent is provided
        if parent is not None:
            def show():
                msg = QMessageBox(parent)
                msg.setWindowTitle(title)
                msg.setText(f"{patient_id}: {message}")
                msg.setIcon(QMessageBox.Warning)
                msg.exec_()
            QTimer.singleShot(0, show)
        else:
            # fallback console print only
            print('ALERT:', title, message)
    except Exception as e:
        print('Alert display error:', e)
    # optionally save frame handled by monitor
