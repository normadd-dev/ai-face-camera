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

# Configure facial landmark detection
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

# Convert image to RGB
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

mp_image = mp.Image(
    image_format=mp.ImageFormat.SRGB,
    data=rgb_image
)

# Analyse facial expressions
with FaceLandmarker.create_from_options(options) as landmarker:

    result = landmarker.detect(mp_image)

    if result.face_blendshapes:

        blendshapes = result.face_blendshapes[0]

        # Sort measurements from highest to lowest
        sorted_blendshapes = sorted(
            blendshapes,
            key=lambda item: item.score,
            reverse=True
        )

        print("\n===== FACIAL EXPRESSION ANALYSIS =====")

        for category in sorted_blendshapes:

            print(
                f"{category.category_name}: "
                f"{category.score:.3f}"
            )

    else:
        print("No facial expressions detected.")

# Display photograph
cv2.imshow("AI Face Camera - Expression Analysis", image)

cv2.waitKey(0)
cv2.destroyAllWindows()