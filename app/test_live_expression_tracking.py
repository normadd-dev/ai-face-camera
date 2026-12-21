import cv2
import mediapipe as mp
import time

from pathlib import Path

# Locate project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate facial landmark model
MODEL_PATH = PROJECT_DIR / "models" / "face_landmarker.task"

# Initialise MediaPipe
BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

# Configure real-time facial tracking
options = FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
    running_mode=VisionRunningMode.VIDEO,
    num_faces=1,
    output_face_blendshapes=True,
    output_facial_transformation_matrixes=True
)

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise RuntimeError("Unable to access webcam.")

# Track processing time
start_time = time.perf_counter()
frame_count = 0

print("Live facial expression tracking started.")
print("Press Q to stop.")

try:
    with FaceLandmarker.create_from_options(options) as landmarker:

        while True:

            success, frame = camera.read()

            if not success:
                print("Unable to retrieve webcam frame.")
                break

            # Convert webcam image to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb_frame
            )

            # Generate timestamp in milliseconds
            timestamp_ms = int(
                (time.perf_counter() - start_time) * 1000
            )

            # Analyse current video frame
            result = landmarker.detect_for_video(
                mp_image,
                timestamp_ms
            )

            # Count processed frames
            frame_count += 1

            if result.face_landmarks and result.face_blendshapes:

                # Draw facial landmarks
                height, width = frame.shape[:2]

                for landmark in result.face_landmarks[0]:

                    x = int(landmark.x * width)
                    y = int(landmark.y * height)

                    cv2.circle(
                        frame,
                        (x, y),
                        1,
                        (0, 255, 0),
                        -1
                    )

                # Retrieve expression measurements
                expressions = {
                    item.category_name: item.score
                    for item in result.face_blendshapes[0]
                }

                # Display selected expressions
                measurements = [
                    ("Left Blink", "eyeBlinkLeft"),
                    ("Right Blink", "eyeBlinkRight"),
                    ("Smile", "mouthSmileLeft"),
                    ("Mouth Open", "jawOpen"),
                    ("Eyebrow Raise", "browInnerUp")
                ]

                y_position = 30

                for label, category in measurements:

                    score = expressions.get(category, 0.0)

                    text = f"{label}: {score:.2f}"

                    cv2.putText(
                        frame,
                        text,
                        (15, y_position),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.65,
                        (0, 255, 0),
                        2
                    )

                    y_position += 30

            else:

                cv2.putText(
                    frame,
                    "No face detected",
                    (15, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

            # Calculate approximate processing FPS
            elapsed_time = time.perf_counter() - start_time

            fps = frame_count / elapsed_time if elapsed_time > 0 else 0

            cv2.putText(
                frame,
                f"Processing FPS: {fps:.1f}",
                (15, frame.shape[0] - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )

            # Display webcam feed
            cv2.imshow(
                "AI Face Camera - Live Expression Tracking",
                frame
            )

            # Press Q to exit
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

finally:

    camera.release()
    cv2.destroyAllWindows()

    print("Live facial expression tracking stopped.")