Emotion Monitor — Full PyQt5 Project (Emotion + Alerts + Monitoring)

Files:
- main.py               : start the PyQt app
- gui_pyqt.py           : the PyQt5 GUI
- monitor.py            : camera loop + detection + alerts + logging
- model_tf.py           : TensorFlow model loader & predictor
- alerting.py           : alert popup helper
- db.py                 : CSV logging helper
- config.py             : configuration
- requirements.txt      : pip dependencies
- models/               : place your trained model as models/emotion_model.h5 (I copied your uploaded model if available)
- utils/                : contains helper files (haar cascades copied if available)
- logs/                 : CSV logs and alert frames

Quick start (Windows PowerShell):
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  pip install -r requirements.txt
  python main.py

Notes:
- The package expects TensorFlow-compatible model at models/emotion_model.h5 (48x48 grayscale input)
- I copied any provided model into models/ if it existed when building this package.
