import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import pygame
import time

# 1. Load the model file
model_path = 'models/face_landmarker.task'

# 2. Initialize Audio Engine
pygame.mixer.init()

# 3. Initialize MediaPipe Face Landmarker
base_options = python.BaseOptions(model_asset_path=model_path)
options = vision.FaceLandmarkerOptions(
    base_options=base_options,
    num_faces=1
)
detector = vision.FaceLandmarker.create_from_options(options)

# 4. Setup Webcam
cap = cv2.VideoCapture(0)

current_state = 0 # 0 = Awake, 1 = Drowsy, 2 = Asleep
drowsy_start_time = None
DROWSY_THRESHOLD = 2.0
UPPER_THRESHOLD = 10.0

def update_music(drowsiness_level):
    if drowsiness_level == 0:
        pygame.mixer.music.load("music/chill.mp3")
        pygame.mixer.music.play(-1)
    elif drowsiness_level == 1:
        pygame.mixer.music.load("music/upbeat.mp3")
        pygame.mixer.music.play(-1)
    elif drowsiness_level == 2:
        pygame.mixer.music.load("music/alarm.mp3")
        pygame.mixer.music.play(-1)

def euclidean_distance(p1, p2):
    """Calculates distance between two 2D points"""
    return np.linalg.norm(np.array([p1.x, p1.y]) - np.array([p2.x, p2.y]))

def calculate_ear(landmarks):
    """
    Calculates the Eye Aspect Ratio (EAR).
    Uses MediaPipe indices for the right eye:
    Horizontal: 33 to 133
    Vertical 1: 160 to 144
    Vertical 2: 158 to 153
    """
    h_dist = euclidean_distance(landmarks[33], landmarks[133])
    v_dist1 = euclidean_distance(landmarks[160], landmarks[144])
    v_dist2 = euclidean_distance(landmarks[158], landmarks[153])
    
    if h_dist == 0:
        return 0.0
        
    ear = (v_dist1 + v_dist2) / (2.0 * h_dist)
    return ear

print("Starting up... Playing chill music.")
update_music(0) 

# Main loop
while cap.isOpened():
    success, image = cap.read()
    if not success:
        break

    # Convert the BGR image to RGB
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Create the modern MediaPipe Image object
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)
    
    # Process the image
    detection_result = detector.detect(mp_image)
    

    if detection_result.face_landmarks:
        face_landmarks = detection_result.face_landmarks[0]
        ear = calculate_ear(face_landmarks)
        cv2.putText(image, f"EAR: {ear:.2f}", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        if ear < 0.22: 
            if drowsy_start_time is None:
                drowsy_start_time = time.time()
            
            elapsed_time = time.time() - drowsy_start_time
            
            # Check the extreme threshold FIRST
            if elapsed_time > UPPER_THRESHOLD:
                if current_state != 2:
                    print("DRIVER ASLEEP! Playing Alarm...")
                    update_music(2)
                    current_state = 2 # Update state to extreme
            
            # Check the warning threshold SECOND
            elif elapsed_time > DROWSY_THRESHOLD:
                if current_state != 1:
                    print("DROWSINESS DETECTED! Changing music...")
                    update_music(1)
                    current_state = 1 # Update state to warning
                    
        else:
            if current_state != 0:
                print("Awake! Reverting music...")
                # time.pause(5)
                update_music(0)
                time.pause(5)
                current_state = 0 # Update state back to awake
            drowsy_start_time = None
            
        if current_state == 1:
            cv2.putText(image, "DROWSY!", (30, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 165, 255), 2) # Orange
        elif current_state == 2:
            cv2.putText(image, "ASLEEP!", (30, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2) # Red

    cv2.imshow('Drowsiness Adaptive Music', image)

    # Press 'q' to quit
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
pygame.quit()