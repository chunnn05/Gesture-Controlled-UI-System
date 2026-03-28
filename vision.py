import cv2
import mediapipe as mp
import numpy as np
import time
import webbrowser
import os

hot_zones = [
    {"name": "Google",   "rect": (50, 50, 200, 150), "score": 0, "last_trigger": 0},
    {"name": "ChatGPT",  "rect": (250, 50, 400, 150), "score": 0, "last_trigger": 0},
    {"name": "Settings", "rect": (450, 50, 600, 150), "score": 0, "last_trigger": 0}
]

threshold = 3000
decay = 0.75
cooldown = 2.0

cap = cv2.VideoCapture(0)
fgbg = cv2.createBackgroundSubtractorMOG2(history=200, varThreshold=30)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.5
)

print("System Ready. Wave your hand inside a zone to activate a command.")
print("ESC to exit.\n")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    hand_bbox = None

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:

            xs = [lm.x for lm in handLms.landmark]
            ys = [lm.y for lm in handLms.landmark]

            x1 = int(min(xs) * w) - 20
            y1 = int(min(ys) * h) - 20
            x2 = int(max(xs) * w) + 20
            y2 = int(max(ys) * h) + 20

            hand_bbox = (max(0, x1), max(0, y1), min(w, x2), min(h, y2))

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 255), 2)
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

    fgmask = fgbg.apply(frame)
    fgmask = cv2.GaussianBlur(fgmask, (9, 9), 0)

    now = time.time()

    for zone in hot_zones:
        x1, y1, x2, y2 = zone["rect"]

        if hand_bbox is not None:
            hb_x1, hb_y1, hb_x2, hb_y2 = hand_bbox

            overlap_x1 = max(x1, hb_x1)
            overlap_y1 = max(y1, hb_y1)
            overlap_x2 = min(x2, hb_x2)
            overlap_y2 = min(y2, hb_y2)

            if overlap_x1 < overlap_x2 and overlap_y1 < overlap_y2:
                roi = fgmask[overlap_y1:overlap_y2, overlap_x1:overlap_x2]
                motion_score = np.sum(roi) / 255
            else:
                motion_score = 0
        else:
            motion_score = 0

        zone["score"] = zone["score"] * decay + motion_score

        if now - zone["last_trigger"] < cooldown:
            continue

        if zone["score"] > threshold:
            print(f"[TRIGGER] {zone['name']}")
            zone["last_trigger"] = now
            zone["score"] = 0

            if zone["name"] == "Google":
                webbrowser.open("https://www.google.com")
            elif zone["name"] == "ChatGPT":
                webbrowser.open("https://chat.openai.com/")
            elif zone["name"] == "Settings":
                os.system("start ms-settings:")

        color = (0, 255, 0) if zone["score"] > threshold * 0.5 else (255, 255, 255)
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        cv2.putText(frame, zone["name"], (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    cv2.imshow("Camera", frame)
    cv2.imshow("FG Mask (Background Subtraction)", fgmask)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()