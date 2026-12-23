import time
import numpy as np
import openvino as ov

from pathlib import Path


# Locate project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate GHOST model
MODEL_PATH = (
    PROJECT_DIR
    / "models"
    / "face_swapper"
    / "ghost"
    / "ghost_1_256.onnx"
)


print("Initialising OpenVINO...")

core = ov.Core()

print("Loading GHOST model...")

model = core.read_model(MODEL_PATH)

print("Compiling GHOST for Intel CPU...")

compiled_model = core.compile_model(model, "CPU")


# Create test inputs
target_image = np.zeros(
    (1, 3, 256, 256),
    dtype=np.float32
)

source_embedding = np.zeros(
    (1, 512),
    dtype=np.float32
)


print("Running GHOST inference...")

start_time = time.perf_counter()

results = compiled_model(
    {
        "target": target_image,
        "source": source_embedding
    }
)

end_time = time.perf_counter()


# Display results
print("\n===== GHOST INFERENCE RESULTS =====")

print("Inference successful!")

print(
    "Processing time:",
    round((end_time - start_time) * 1000, 2),
    "milliseconds"
)

for index, output in enumerate(results.values()):

    print(
        f"Output {index}:",
        output.shape
    )

print("\nGHOST inference test completed!")