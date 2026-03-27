# model_tf.py - load TF Keras model and predict on face crops
import os, numpy as np, cv2
from tensorflow.keras.models import load_model
from config import MODEL_PATH, EMOTION_LABELS, IMG_SIZE

class TFEmotionModel:
    def __init__(self, model_path=MODEL_PATH):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f'Model not found: {model_path}\nPlace your trained model at this path.')
        print('Loading model...', model_path)
        self.model = load_model(model_path)
        print('Model loaded.')
        self.labels = EMOTION_LABELS
        self.img_size = IMG_SIZE

    def preprocess(self, face_bgr):
        gray = cv2.cvtColor(face_bgr, cv2.COLOR_BGR2GRAY)
        resized = cv2.resize(gray, self.img_size)
        arr = resized.astype('float32') / 255.0
        arr = arr.reshape(1, self.img_size[0], self.img_size[1], 1)
        return arr

    def predict(self, face_bgr):
        try:
            x = self.preprocess(face_bgr)
            preds = self.model.predict(x, verbose=0)[0]
            idx = int(preds.argmax())
            label = self.labels[idx] if idx < len(self.labels) else str(idx)
            conf = float(preds[idx])
            return label, conf, preds.tolist()
        except Exception as e:
            print('Prediction error:', e)
            return 'error', 0.0, []
