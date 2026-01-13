import cv2
import mediapipe as mp
import time
import numpy as np
import pyautogui

# ---------------- CONSTANTS ----------------
INDEX_FINGER_IDX = 8
THUMB_IDX = 4
VOLUME_UPDATE_INTERVAL = 10

VOLUME_UP_THRESHOLD = 90
VOLUME_DOWN_THRESHOLD = 40

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

# ---------------- MEDIAPIPE ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# ---------------- VARIABLES ----------------
last_time = 0
frame_count = 0
volume_level = 50   # virtual volume (0–100)
last_action_time = 0

# ---------------- HELPERS ----------------
def is_fist(hand):
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]
    for tip, pip in zip(tips, pips):
        if hand.landmark[tip].y < hand.landmark[pip].y:
            return False
    return True

def draw_volume_bar(img, volume):
    cv2.rectangle(img, (30, 150), (60, 350), (0, 255, 0), 2)
    bar_y = int(np.interp(volume, [0, 100], [350, 150]))
    cv2.rectangle(img, (30, bar_y), (60, 350),
                  (0, 255, 0), cv2.FILLED)

    cv2.putText(img, f'{volume}%',
                (20, 390),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (0, 255, 0), 2)

# ---------------- MAIN LOOP ----------------
while True:
    success, img = cap.read()
    if not success:
        break

    h, w, _ = img.shape
    frame_count += 1

    # FPS
    curr_time = time.time()
    fps = int(1 / (curr_time - last_time)) if last_time else 0
    last_time = curr_time

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    cv2.putText(img, f"FPS: {fps}", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]

        # Draw landmarks
        for lm in hand.landmark:
            cx, cy = int(lm.x * w), int(lm.y * h)
            cv2.circle(img, (cx, cy), 8, (255, 0, 255), cv2.FILLED)

        thumb = hand.landmark[THUMB_IDX]
        index = hand.landmark[INDEX_FINGER_IDX]

        distance = np.hypot(
            (thumb.x - index.x) * w,
            (thumb.y - index.y) * h
        )

        # ---------------- GESTURE LOGIC ----------------
        now = time.time()

        if is_fist(hand) and now - last_action_time > 0.8:
            pyautogui.press("volumemute")
            last_action_time = now

        elif distance > VOLUME_UP_THRESHOLD and now - last_action_time > 0.15:
            pyautogui.press("volumeup")
            volume_level = min(100, volume_level + 2)
            last_action_time = now

        elif distance < VOLUME_DOWN_THRESHOLD and now - last_action_time > 0.15:
            pyautogui.press("volumedown")
            volume_level = max(0, volume_level - 2)
            last_action_time = now

# ---------------- CLEANUP ----------------
cap.release()
cv2.destroyAllWindows()
