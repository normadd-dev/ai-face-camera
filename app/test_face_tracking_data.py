from app.face_tracking.face_tracking_data import (
    FaceTrackingData,
    HeadPose,
    FacialExpression
)

# Create head pose information
head_pose = HeadPose(
    pitch=3.2,
    yaw=12.5,
    roll=-1.4
)

# Create facial expression information
expressions = FacialExpression(
    measurements={
        "mouthSmileLeft": 0.85,
        "eyeBlinkLeft": 0.10,
        "jawOpen": 0.25
    }
)

# Create complete facial tracking data
tracking_data = FaceTrackingData(
    face_detected=True,
    landmarks=[
        (0.45, 0.32, 0.01),
        (0.50, 0.35, 0.02),
        (0.55, 0.38, 0.01)
    ],
    expressions=expressions,
    head_pose=head_pose,
    timestamp_ms=1000
)

# Display the results
print("\n===== FACIAL TRACKING DATA =====")

print("Face detected:", tracking_data.face_detected)

print("Landmarks:", len(tracking_data.landmarks))

print(
    "Smile score:",
    tracking_data.expressions.get_score("mouthSmileLeft")
)

print("Head pitch:", tracking_data.head_pose.pitch)
print("Head yaw:", tracking_data.head_pose.yaw)
print("Head roll:", tracking_data.head_pose.roll)

print("Timestamp:", tracking_data.timestamp_ms)

print("\nFacial tracking data test successful!")