# 🎚️ Gesture-Based Volume Control System

A real-time computer vision project that controls system volume using hand gestures.

## 🚀 Features
- Real-time hand tracking using MediaPipe & OpenCV
- Gesture-based volume up / down
- Fist gesture for mute / unmute
- Works in background (no UI required)
- On-screen FPS and optional volume indicator

## ✋ Gestures
| Gesture | Action |
|------|------|
| Fingers apart | Volume Up |
| Fingers close | Volume Down |
| Fist | Mute / Unmute |

## 🛠️ Tech Stack
- Python
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI

## 📦 Installation
```bash
git clone https://github.com/YOUR_USERNAME/gesture-volume-control.git
cd gesture-volume-control
pip install -r requirements.txt
python app.py
