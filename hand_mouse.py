
import cv2
import mediapipe as mp
import pyautogui
import math
import time

# -------------------------------
# HANDSPEAK - Hand Mouse Control
# -------------------------------

# Screen dimensions
screen_width, screen_height = pyautogui.size()

# Mouse safety
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.03

# Camera
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera not detected!")
    exit()

# MediaPipe setup
BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.6,
    min_hand_presence_confidence=0.6,
    min_tracking_confidence=0.6
)

# Gesture settings
click_ready = True
previous_time = 0
last_x, last_y = None, None

# Start hand detector
with HandLandmarker.create_from_options(options) as landmarker:

    while True:

        success, frame = camera.read()

        if not success:
            print("Camera reading failed!")
            break

        # Mirror camera
        frame = cv2.flip(frame, 1)

        height, width, _ = frame.shape

        # Convert to RGB
        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        # Timestamp
        timestamp = max(
            int(time.monotonic() * 1000),
            previous_time + 1
        )
        previous_time = timestamp

        # Detect hands
        result = landmarker.detect_for_video(
            mp_image,
            timestamp
        )

        if result.hand_landmarks:

            hand = result.hand_landmarks[0]

            # Finger landmarks
            thumb = hand[4]
            index = hand[8]
            middle = hand[12]
            ring = hand[16]
            pinky = hand[20]

            # Draw hand landmarks
            for point in hand:
                px = int(point.x * width)
                py = int(point.y * height)

                cv2.circle(
                    frame,
                    (px, py),
                    4,
                    (0, 255, 0),
                    -1
                )

            # Detect raised fingers
            index_up = hand[8].y < hand[6].y
            middle_up = hand[12].y < hand[10].y
            ring_up = hand[16].y < hand[14].y
            pinky_up = hand[20].y < hand[18].y

            # Open palm
            open_palm = (
                index_up
                and middle_up
                and ring_up
                and pinky_up
            )

            # Distance between thumb and index
            distance = math.hypot(
                thumb.x - index.x,
                thumb.y - index.y
            )

            # -------------------------------
            # PINCH = LEFT CLICK
            # -------------------------------

            if distance < 0.045 and click_ready:

                pyautogui.click()
                click_ready = False

            elif distance > 0.075:

                click_ready = True

            # -------------------------------
            # INDEX FINGER = MOUSE MOVEMENT
            # -------------------------------

            if index_up and not open_palm:

                target_x = int(
                    index.x * screen_width
                )

                target_y = int(
                    index.y * screen_height
                )

                target_x = max(
                    0,
                    min(target_x, screen_width - 1)
                )

                target_y = max(
                    0,
                    min(target_y, screen_height - 1)
                )

                # Smooth cursor movement
                if last_x is None:
                    last_x, last_y = target_x, target_y

                smooth_x = int(
                    last_x * 0.6 + target_x * 0.4
                )

                smooth_y = int(
                    last_y * 0.6 + target_y * 0.4
                )

                pyautogui.moveTo(
                    smooth_x,
                    smooth_y
                )

                last_x = smooth_x
                last_y = smooth_y

                status = "MOVING"

            elif open_palm:

                status = "PAUSED"

                last_x, last_y = None, None

            else:

                status = "READY"

                last_x, last_y = None, None

            # Display status
            cv2.putText(
                frame,
                "HANDSPEAK: " + status,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                "Pinch = Click | Open Palm = Pause",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 255, 255),
                1
            )

        else:

            cv2.putText(
                frame,
                "NO HAND DETECTED",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

            last_x, last_y = None, None

        # Show camera
        cv2.imshow(
            "HANDSPEAK - Mouse Control",
            frame
        )

        # Press Q to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Release resources
camera.release()
cv2.destroyAllWindows()

print("HANDSPEAK stopped successfully!")
