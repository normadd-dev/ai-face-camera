import cv2
import openvino as ov
from pathlib import Path

# Locate project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_DIR / "models" / "face-detection-retail-0004.xml"
IMAGE_PATH = PROJECT_DIR / "test_face.jpg"

# Load the AI model
core = ov.Core()
model = core.read_model(MODEL_PATH)

# Compile model for CPU
compiled_model = core.compile_model(model, "CPU")

# Load photograph
image = cv2.imread(str(IMAGE_PATH))

if image is None:
    raise FileNotFoundError("Could not find test_face.jpg")

# Resize image to model input size
resized_image = cv2.resize(image, (300, 300))

# Convert image from HWC to NCHW format
input_image = resized_image.transpose(2, 0, 1)

# Add batch dimension
input_image = input_image.reshape(1, 3, 300, 300)

# Run AI inference
results = compiled_model([input_image])

# Retrieve detections
detections = results[compiled_model.output(0)]

# Get original image dimensions
height, width = image.shape[:2]

face_count = 0

# Process detection results
for detection in detections[0][0]:

    confidence = detection[2]

    if confidence > 0.5:

        xmin = int(detection[3] * width)
        ymin = int(detection[4] * height)
        xmax = int(detection[5] * width)
        ymax = int(detection[6] * height)

        # Draw rectangle around detected face
        cv2.rectangle(
            image,
            (xmin, ymin),
            (xmax, ymax),
            (0, 255, 0),
            2
        )

        face_count += 1

# Display result
print("Faces detected:", face_count)

cv2.imshow("AI Face Detection", image)

cv2.waitKey(0)
cv2.destroyAllWindows()