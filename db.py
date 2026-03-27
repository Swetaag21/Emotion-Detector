# db.py - CSV logging helper
import csv, os, json
from datetime import datetime
from config import CSV_LOG

def init_csv():
    os.makedirs(os.path.dirname(CSV_LOG) or '.', exist_ok=True)
    if not os.path.exists(CSV_LOG):
        with open(CSV_LOG, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['timestamp','patient_id','camera_id','face_id','emotion','confidence','probs','alerted'])

def append_log(patient_id, camera_id, face_id, emotion, confidence, probs, alerted):
    with open(CSV_LOG, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([datetime.utcnow().isoformat(), patient_id, camera_id, face_id, emotion, float(confidence), json.dumps(probs), int(bool(alerted))])
