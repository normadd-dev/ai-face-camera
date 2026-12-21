import cv2
import mediapipe as mp

from pathlib import Path

# Locate project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate model and test photograph
MODEL_PATH = PROJECT_DIR / "models" / "face_landmarker.task"
IMAGE_PATH = PROJECT_DIR / "test_face.jpg"

# Initialise MediaPipe
BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
    running_mode=VisionRunningMode.IMAGE,
    num_faces=1,
    output_face_blendshapes=True,
    output_facial_transformation_matrixes=True
)

# Load photograph
image = cv2.imread(str(IMAGE_PATH))

if image is None:
    raise FileNotFoundError("Could not find test_face.jpg")

# Convert BGR to RGB
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Convert to MediaPipe image format
mp_image = mp.Image(
    image_format=mp.ImageFormat.SRGB,
    data=rgb_image
)

# Detect facial landmarks
with FaceLandmarker.create_from_options(options) as landmarker:

    result = landmarker.detect(mp_image)

    if result.face_landmarks:

        height, width = image.shape[:2]

        for face_landmarks in result.face_landmarks:

            for landmark in face_landmarks:

                x = int(landmark.x * width)
                y = int(landmark.y * height)

                cv2.circle(
                    image,
                    (x, y),
                    1,
                    (0, 255, 0),
                    -1
                )

        print("Faces detected:", len(result.face_landmarks))
        print("Landmarks detected:", len(result.face_landmarks[0]))

        if result.face_blendshapes:
            print(
                "Blendshape measurements:",
                len(result.face_blendshapes[0])
            )

        if result.facial_transformation_matrixes:
            print("Facial transformation matrix detected.")

    else:
        print("No face detected.")

# Display results
cv2.imshow("AI Face Camera - Facial Landmarks", image)

cv2.waitKey(0)
cv2.destroyAllWindows()