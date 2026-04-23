# 🎵 Drowsiness Adaptive Music System 😴🚘

Welcome to the **Drowsiness Adaptive Music System**! This cute little Python project keeps an eye on you while you're at your desk or on the road, and changes your music based on how sleepy you are! 

## ✨ How It Works
Using your webcam, the system tracks your facial landmarks to calculate your **Eye Aspect Ratio (EAR)**. 
- ☕ **Awake:** If your eyes are open, it plays chill, relaxing tunes (`chill.mp3`).
- 🥱 **Drowsy:** If your eyes droop for more than 2 seconds, it switches to something upbeat to wake you up! (`upbeat.mp3`).
- 😴 **Asleep:** If your eyes are closed for more than 10 seconds, it blasts a loud alarm to keep you safe! (`alarm.mp3`). 🚨

## 🛠️ Prerequisites
Make sure you have Python installed, then install the required libraries:
```bash
pip install opencv-python mediapipe numpy pygame
```

## 📁 Project Structure & Setup
Before running the code, make sure your directories are set up like this:
- **`models/`**: Download the MediaPipe Face Landmarker Model and save it here as `face_landmarker.task`.
- **`music/`**: Add your own MP3 files here! You'll need:
  - `chill.mp3`
  - `upbeat.mp3`
  - `alarm.mp3`

## 🚀 How to Run
Just run the main script and look into your webcam:
```bash
python main.py
```
Press **`q`** to safely quit the application.

Stay awake, stay safe, and enjoy the tunes! 🎧✨
