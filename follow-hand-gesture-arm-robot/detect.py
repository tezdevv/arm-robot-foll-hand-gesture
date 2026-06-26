import cv2
import mediapipe as mp
import serial
import time

esp = serial.Serial('COM3', 115200)
time.sleep(2)

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

prev_text = ""

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    text = "TIDAK TERDETEKSI"

    if result.multi_hand_landmarks:

        for handLms in result.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                handLms,
                mp_hands.HAND_CONNECTIONS,
                mp_draw.DrawingSpec(
                    thickness=2,
                    circle_radius=4
                ),
                mp_draw.DrawingSpec(
                    thickness=2
                )
            )

            for idx, landmark in enumerate(handLms.landmark):

                x = int(landmark.x * w)
                y = int(landmark.y * h)

                cv2.putText(
                    frame,
                    str(idx),
                    (x, y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.4,
                    (255, 0, 0),
                    1
                )

            lm = handLms.landmark

            wrist = lm[0]

            index_mcp = lm[5]

            middle_mcp = lm[9]

            middle_tip = lm[12]

            pinky_mcp = lm[17]

            dx = middle_tip.x - middle_mcp.x
            dy = middle_tip.y - middle_mcp.y

            if abs(dy) > abs(dx) * 0.7 and dy < -0.08:
                pose = "ATAS"
            else:
                pose = "DATAR"

            threshold = 0.05

            if pose == "ATAS":

                if dx < -threshold:
                    side = "KIRI"

                elif dx > threshold:
                    side = "KANAN"

                else:
                    side = "TENGAH"

            else:

                palm_width = abs(
                    index_mcp.x - pinky_mcp.x
                )

                if palm_width > 0.12:

                    side = "TENGAH"

                else:

                    if middle_mcp.x < wrist.x - 0.02:
                        side = "KIRI"

                    elif middle_mcp.x > wrist.x + 0.02:
                        side = "KANAN"

                    else:
                        side = "TENGAH"

            if side == "TENGAH":
                text = pose
            else:
                text = f"{pose} {side}"

    if text != prev_text:

        print("Kirim:", text)

        esp.write(
            (text + "\n").encode()
        )

        prev_text = text

    while esp.in_waiting:

        try:

            pesan = (
                esp.readline()
                .decode(errors="ignore")
                .strip()
            )

            print("ESP32:", pesan)

        except:
            pass

    for x in range(0, w, 50):

        cv2.line(
            frame,
            (x, 0),
            (x, h),
            (80, 80, 80),
            1
        )

    for y in range(0, h, 50):

        cv2.line(
            frame,
            (0, y),
            (w, y),
            (80, 80, 80),
            1
        )

    cv2.putText(
        frame,
        text,
        (40, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.3,
        (0, 255, 0),
        3
    )

    cv2.imshow(
        "Gesture Arm",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

cap.release()

cv2.destroyAllWindows()

esp.close()