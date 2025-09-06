import cv2
from deepface import DeepFace
import screen_brightness_control as sbc
import time
import csv

# Define brightness levels based on emotion
brightness_map = {
    "angry": 100,     # max brightness
    "sad": 30,        # dim screen
    "neutral": 60,    # medium brightness
    "happy": 90,
    "surprise": 80,
    "fear": 40,
    "disgust": 50
}

log_file = "emotion_log.csv"

# Prepare CSV logging
with open(log_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Detected Emotion", "Brightness Set"])

print("Starting webcam... Press 'q' to quit.")
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture image")
        break

    try:
        # Analyze the frame
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        emotion = result[0]['dominant_emotion']
        brightness = brightness_map.get(emotion, 60)  # default to 60 if not found

        # Set system brightness
        sbc.set_brightness(brightness)

        # Log the result
        with open(log_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), emotion, brightness])

        print(f"Detected: {emotion.upper()} | Brightness set to {brightness}%")

        # Show video feed
        cv2.imshow("Emotion Detection Feed", frame)

    except Exception as e:
        print("Error:", e)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("Session ended. Log saved to", log_file)