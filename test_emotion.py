import time
import cv2
import threading
from deepface import DeepFace
import screen_brightness_control as sbc

# Shared variable to check if user wants to quit
stop_flag = False

def check_for_quit():
    global stop_flag
    while True:
        user_input = input()
        if user_input.strip().lower() == 'q':
            stop_flag = True
            break

def capture_frame():
    cap = cv2.VideoCapture(0)
    time.sleep(2)
    ret, frame = cap.read()
    cap.release()

    if ret:
        cv2.imwrite("frame.jpg", frame)
        return True
    return False

def adjust_brightness_based_on_emotion(emotion):
    if emotion == 'happy':
        sbc.set_brightness(100)
    elif emotion == 'sad':
        sbc.set_brightness(30)
    elif emotion == 'neutral':
        sbc.set_brightness(50)
    else:
        sbc.set_brightness(80)

# Start the quit-listener thread
threading.Thread(target=check_for_quit, daemon=True).start()

print("Running emotion detection every 30 seconds. Press 'q' and hit Enter to stop.\n")

while not stop_flag:
    print("Capturing image and analyzing emotion...")

    if capture_frame():
        try:
            result = DeepFace.analyze(img_path="frame.jpg", actions=['emotion'], enforce_detection=False)
            emotion = result[0]['dominant_emotion']
            print(f"Detected Emotion: {emotion}")
            adjust_brightness_based_on_emotion(emotion)
        except Exception as e:
            print("Error during emotion analysis:", e)
    else:
        print("Failed to capture frame from webcam.")

    # Countdown for 30s with check to exit early
    for i in range(30):
        if stop_flag:
            break
        time.sleep(1)

print("Stopped emotion detection.")
