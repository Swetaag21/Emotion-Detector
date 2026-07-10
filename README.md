\
# Emotion Monitor – Real-Time Emotion & Behavior Monitoring System

## Overview

Emotion Monitor is a desktop application that detects human emotions in real time using computer vision and deep learning. Built with **PyQt5**, **OpenCV**, and **TensorFlow**, it captures webcam video, predicts facial emotions, logs monitoring data, and generates alerts for critical emotional states.

## Features

* 🎥 Real-time webcam-based emotion detection
* 😊 Emotion classification using a TensorFlow model
* 🚨 Automatic alerts for critical emotions
* 📝 CSV-based emotion and event logging
* 🖥️ Interactive desktop interface built with PyQt5
* ⚙️ Configurable application settings

## Tech Stack

* Python
* PyQt5
* TensorFlow
* OpenCV
* NumPy
* Pandas

## Project Structure

```text
Emotion-Monitor/
├── main.py              # Application entry point
├── gui_pyqt.py          # PyQt5 user interface
├── monitor.py           # Camera, detection, alerts, logging
├── model_tf.py          # TensorFlow model loader & predictor
├── alerting.py          # Alert handling
├── db.py                # CSV logging
├── config.py            # Configuration
├── requirements.txt
├── models/
│   └── emotion_model.h5
├── utils/
└── logs/
```

## Installation

```bash
git clone https://github.com/your-username/emotion-monitor.git
cd emotion-monitor
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it (Windows):

```bash
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Model

The application uses a TensorFlow-compatible model located at:

```text
models/emotion_model.h5
```

The model expects **48×48 grayscale facial images** as input.

## Applications

* Mental health monitoring
* Smart surveillance
* Healthcare assistance
* Human–Computer Interaction (HCI)
* Academic and research projects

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
