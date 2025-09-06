import time
import cv2
import os
from deepface import DeepFace
import screen_brightness_control as sbc
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import random

def capture_frame():
    cap = cv2.VideoCapture(0)
    time.sleep(2)
    ret, frame = cap.read()
    cap.release()
    if ret:
        cv2.imwrite("frame.jpg", frame)
        return True
    return False

def set_volume(level):
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    volume_range = volume.GetVolumeRange()
    min_volume = volume_range[0]
    max_volume = volume_range[1]
    new_volume = min_volume + (level / 100) * (max_volume - min_volume)
    volume.SetMasterVolumeLevel(new_volume, None)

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

def adjust_brightness_based_on_emotion(emotion):
    if emotion == 'happy':
        sbc.set_brightness(100)
    elif emotion == 'sad':
        sbc.set_brightness(30)
    elif emotion == 'neutral':
        sbc.set_brightness(50)
    else:
        sbc.set_brightness(80)

def set_theme(mode):
    if mode == "dark":
        print("Theme set to Dark Mode")
    else:
        print("Theme set to Light Mode")

print("Running emotion detection every 10 seconds. Press 'q' to stop.\n")

# Main detection loop
while True:
    try:
        print("Capturing image and analyzing emotion...")

        if capture_frame():
            try:
                result = DeepFace.analyze(img_path="frame.jpg", actions=['emotion'], enforce_detection=False)
                print(result)
                emotion = result[0]['dominant_emotion']
                print(f"Detected Emotion: {emotion}")
                adjust_brightness_based_on_emotion(emotion)

                if emotion == "sad":
                    set_volume(30)
                    set_theme("dark")
                    show_motivational_message()

                elif emotion == "fear":
                    set_volume(0)
                    set_theme("dark")
                    show_motivational_message()

                elif emotion == "neutral":
                    set_volume(50)
                    set_theme("light")

                elif emotion == "happy":
                    set_volume(80)
                    set_theme("light")

            except Exception as e:
                print("Error during emotion analysis:", e)
        else:
            print("Failed to capture frame from webcam.")

        print("Waiting for 5 seconds. Press 'q' to quit.")
        if cv2.waitKey(50) & 0xFF == ord('q'):
            break

    except Exception as e:
        print("Unexpected error in main loop:", e)

print("Stopped emotion detection.")
