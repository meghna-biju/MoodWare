import time
import cv2
import os
from deepface import DeepFace
from screen_brightness_control import set_brightness
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import random
import datetime

# Function to set system volume
def set_volume(level):
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    volume_range = volume.GetVolumeRange()
    min_volume = volume_range[0]
    max_volume = volume_range[1]
    new_volume = min_volume + (level / 100) * (max_volume - min_volume)
    volume.SetMasterVolumeLevel(new_volume, None)

# Function to display motivational message
def show_motivational_message():
    messages = [
        "You got this! 💪",
        "Take a deep breath and keep going. 🌈",
        "You're stronger than you think. 💖",
        "This too shall pass. 🕊️",
        "Keep your head up! ☀️"
    ]
    message = random.choice(messages)
    os.system(f'msg * "{message}"')

# Function to change theme (just an example placeholder)
def set_theme(mode):
    if mode == "dark":
        print("Theme set to Dark Mode")  # In practice, you can call an OS theme change command
    else:
        print("Theme set to Light Mode")

# Function to log emotion
def log_emotion(emotion):
    with open("emotion_log.csv", "a") as log_file:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_file.write(f"{now},{emotion}\n")

# Initialize camera
cap = cv2.VideoCapture(0)

print("[INFO] Starting emotion monitoring every 30 seconds. Press 'q' to quit.")

last_checked = time.time()
interval = 30  # seconds

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    current_time = time.time()
    if current_time - last_checked >= interval:
        cv2.imwrite("current_frame.jpg", frame)
        try:
            result = DeepFace.analyze(img_path="current_frame.jpg", actions=["emotion"], enforce_detection=False)
            dominant_emotion = result[0]['dominant_emotion']
            print("Detected Emotion:", dominant_emotion)
            log_emotion(dominant_emotion)

            # Control brightness, volume, theme, music, and popup
            if dominant_emotion == "sad":
                set_brightness(40)
                set_volume(30)
                set_theme("dark")
                show_motivational_message()

            elif dominant_emotion == "angry":
                set_brightness(30)
                set_volume(0)  # Mute
                set_theme("dark")
                show_motivational_message()

            elif dominant_emotion == "neutral":
                set_brightness(70)
                set_volume(50)
                set_theme("light")

            elif dominant_emotion == "happy":
                set_brightness(100)
                set_volume(80)
                set_theme("light")

        except Exception as e:
            print("Error during emotion detection:", e)

        last_checked = current_time

    # Show frame and break on 'q'
    cv2.imshow('Webcam Feed', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
