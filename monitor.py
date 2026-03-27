# monitor.py - camera loop, face detection, emotion inference, alerts and logging
import cv2, time, os
import numpy as np
from model_tf import TFEmotionModel
from db import init_csv, append_log
from alerting import do_alert
from config import CAMERA_INDEX, SAVE_ALERT_FRAMES, ALERT_FRAMES_DIR, ALERT_CONFIDENCE, SAD_DURATION_SEC, ANGRY_DURATION_SEC

FACE_CASCADE = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'

class Monitor:
    def __init__(self, patient_id='patient_001', cam_index=CAMERA_INDEX, parent=None):
        self.patient_id = patient_id
        self.cam_index = cam_index
        self.cap = cv2.VideoCapture(cam_index)
        self.face_cascade = cv2.CascadeClassifier(FACE_CASCADE)
        self.model = TFEmotionModel()
        init_csv()
        self.parent = parent
        self.sad_since = None
        self.angry_since = None
        if SAVE_ALERT_FRAMES:
            os.makedirs(ALERT_FRAMES_DIR, exist_ok=True)

    def process_once(self):
        ret, frame = self.cap.read()
        if not ret:
            return None, []
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5, minSize=(48,48))
        detections = []
        for i, (x,y,w,h) in enumerate(faces):
            face = frame[y:y+h, x:x+w].copy()
            label, conf, probs = self.model.predict(face)
            ts = time.time()
            alerted = False
            # alert logic
            if label == 'sad' and conf >= ALERT_CONFIDENCE:
                if self.sad_since is None:
                    self.sad_since = ts
                elif ts - self.sad_since >= SAD_DURATION_SEC:
                    do_alert(self.patient_id, 'Prolonged Sadness', f'{self.patient_id} sad for >= {SAD_DURATION_SEC}s (conf={conf:.2f})', frame)
                    alerted = True
                    self.sad_since = None
            else:
                self.sad_since = None
            if label == 'angry' and conf >= ALERT_CONFIDENCE:
                if self.angry_since is None:
                    self.angry_since = ts
                elif ts - self.angry_since >= ANGRY_DURATION_SEC:
                    do_alert(self.patient_id, 'Aggression Alert', f'{self.patient_id} angry for >= {ANGRY_DURATION_SEC}s (conf={conf:.2f})', frame)
                    alerted = True
                    self.angry_since = None
            else:
                self.angry_since = None

            # save alert frame
            if alerted and SAVE_ALERT_FRAMES:
                fname = f"{self.patient_id}_{int(time.time())}.jpg"
                path = os.path.join(ALERT_FRAMES_DIR, fname)
                cv2.imwrite(path, frame)
            append_log(self.patient_id, f'cam{self.cam_index}', i, label, conf, probs, alerted)
            detections.append((x,y,w,h,label,conf))
        return frame, detections

    def release(self):
        try:
            self.cap.release()
        except:
            pass
