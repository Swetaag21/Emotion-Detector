# config.py - project configuration
CAMERA_INDEX = 0
MODEL_PATH = "models/emotion_model.h5"
IMG_SIZE = (48,48)
EMOTION_LABELS = ["angry","disgust","fear","happy","sad","surprise","neutral"]
ALERT_CONFIDENCE = 0.75
SAD_DURATION_SEC = 120
ANGRY_DURATION_SEC = 30
CSV_LOG = "logs/emotion_logs.csv"
SAVE_ALERT_FRAMES = True
ALERT_FRAMES_DIR = "logs/alert_frames"
