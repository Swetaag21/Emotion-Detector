# gui_pyqt.py - PyQt5 GUI for live monitoring, patient selection, export, and alerts
import sys, cv2, os, time
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QLineEdit, QFileDialog, QMessageBox, QComboBox
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import QTimer, Qt
from monitor import Monitor

class EmotionWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Emotion Monitor — Full System')
        self.resize(1000,700)

        self.patient_input = QLineEdit('patient_001')
        self.start_btn = QPushButton('Start')
        self.stop_btn = QPushButton('Stop')
        self.export_btn = QPushButton('Export Logs to Excel')
        self.video_label = QLabel('Camera is off')
        self.status_label = QLabel('Status: Idle')

        top_layout = QHBoxLayout()
        top_layout.addWidget(QLabel('Patient ID:'))
        top_layout.addWidget(self.patient_input)
        top_layout.addWidget(self.start_btn)
        top_layout.addWidget(self.stop_btn)
        top_layout.addWidget(self.export_btn)

        layout = QVBoxLayout()
        layout.addLayout(top_layout)
        layout.addWidget(self.video_label)
        layout.addWidget(self.status_label)
        self.setLayout(layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.monitor = None
        self.cap_frame = None

        self.start_btn.clicked.connect(self.start_monitor)
        self.stop_btn.clicked.connect(self.stop_monitor)
        self.export_btn.clicked.connect(self.export_logs)

    def start_monitor(self):
        pid = self.patient_input.text().strip() or 'patient_001'
        self.monitor = Monitor(patient_id=pid, parent=self)
        self.timer.start(30)
        self.status_label.setText('Running')

    def stop_monitor(self):
        self.timer.stop()
        if self.monitor:
            self.monitor.release()
        self.status_label.setText('Stopped')

    def update_frame(self):
        if not self.monitor:
            return
        frame, detections = self.monitor.process_once()
        if frame is None:
            return 
        # draw detections
        for (x,y,w,h,label,conf) in detections:
            cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)
            cv2.putText(frame, f"{label} {conf:.2f}", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
        self.cap_frame = frame
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h,w,ch = rgb.shape
        qimg = QImage(rgb.data, w, h, ch*w, QImage.Format_RGB888)
        self.video_label.setPixmap(QPixmap.fromImage(qimg).scaled(900,600, Qt.KeepAspectRatio))

    def export_logs(self):
        import pandas as pd
        from config import CSV_LOG
        if not os.path.exists(CSV_LOG):
            QMessageBox.information(self, 'Export', 'No logs found to export.')
            return
        df = pd.read_csv(CSV_LOG)
        fname, _ = QFileDialog.getSaveFileName(self, 'Save Excel', 'emotion_logs.xlsx', 'Excel Files (*.xlsx)')
        if fname:
            df.to_excel(fname, index=False)
            QMessageBox.information(self, 'Export', f'Logs saved to {fname}')

def run_app():
    app = QApplication(sys.argv)
    win = EmotionWindow()
    win.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    run_app()
