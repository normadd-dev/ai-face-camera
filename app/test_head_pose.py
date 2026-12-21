import cv2
import mediapipe as mp
import time

from pathlib import Path

# Locate project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate MediaPipe model
MODEL_PATH = PROJECT_DIR / "models" / "face_landmarker.task"

# Initialise MediaPipe
BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

# Configure facial tracking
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

print("Live head pose estimation started.")
print("Move your head in different directions.")
print("Press Q to stop.")

start_time = time.perf_counter()
last_timestamp = -1

try:

    with FaceLandmarker.create_from_options(options) as landmarker:

        while True:

            success, frame = camera.read()

            if not success:
                print("Unable to retrieve webcam frame.")
                break

            # Convert webcam frame to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb_frame
            )

            # Generate increasing video timestamps
            elapsed_ms = int(
                (time.perf_counter() - start_time) * 1000
            )

            timestamp_ms = max(elapsed_ms, last_timestamp + 1)
            last_timestamp = timestamp_ms

            # Analyse frame
            result = landmarker.detect_for_video(
                mp_image,
                timestamp_ms
            )

            # Check for facial transformation matrix
            if result.facial_transformation_matrixes:

                transformation_matrix = (
                    result.facial_transformation_matrixes[0]
                )

                # Extract rotation matrix
                rotation_matrix = transformation_matrix[:3, :3]

                # Calculate approximate Euler angles
                angles = cv2.RQDecomp3x3(rotation_matrix)[0]

                pitch, yaw, roll = angles

                # Display measurements
                measurements = [
                    f"Pitch: {pitch:.1f} degrees",
                    f"Yaw: {yaw:.1f} degrees",
                    f"Roll: {roll:.1f} degrees"
                ]

                y_position = 40

                for measurement in measurements:

                    cv2.putText(
                        frame,
                        measurement,
                        (20, y_position),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 0),
                        2
                    )

                    y_position += 40

            else:

                cv2.putText(
                    frame,
                    "No face detected",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

            # Display webcam
            cv2.imshow(
                "AI Face Camera - Head Pose Estimation",
                frame
            )

            # Press Q to exit
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

finally:

    camera.release()
    cv2.destroyAllWindows()

    print("Head pose estimation stopped.")