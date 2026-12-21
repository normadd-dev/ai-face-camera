import cv2
import mediapipe as mp

from pathlib import Path

from app.face_tracking.face_tracking_data import (
    FaceTrackingData,
    HeadPose,
    FacialExpression
)


class FaceTracker:

    def __init__(self):

        # Locate the MediaPipe model
        project_dir = Path(__file__).resolve().parents[2]

        self.model_path = (
            project_dir / "models" / "face_landmarker.task"
        )

        # MediaPipe components
        self.BaseOptions = mp.tasks.BaseOptions
        self.FaceLandmarker = mp.tasks.vision.FaceLandmarker
        self.FaceLandmarkerOptions = (
            mp.tasks.vision.FaceLandmarkerOptions
        )
        self.RunningMode = mp.tasks.vision.RunningMode

        self.landmarker = None
        self.last_timestamp_ms = -1

    def start(self):

        # Configure facial tracking
        options = self.FaceLandmarkerOptions(
            base_options=self.BaseOptions(
                model_asset_path=str(self.model_path)
            ),
            running_mode=self.RunningMode.VIDEO,
            num_faces=1,
            output_face_blendshapes=True,
            output_facial_transformation_matrixes=True
        )

        # Load the model
        self.landmarker = (
            self.FaceLandmarker.create_from_options(options)
        )

        print("Face tracking engine started.")

    def process_frame(self, frame, timestamp_ms):

        if self.landmarker is None:
            raise RuntimeError(
                "FaceTracker has not been started."
            )

        # Ensure timestamps always increase
        timestamp_ms = max(
            int(timestamp_ms),
            self.last_timestamp_ms + 1
        )

        self.last_timestamp_ms = timestamp_ms

        # Convert OpenCV BGR frame to RGB
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Prepare MediaPipe image
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Analyse the frame
        result = self.landmarker.detect_for_video(
            mp_image,
            timestamp_ms
        )

        # Create tracking data
        tracking_data = FaceTrackingData(
            face_detected=False,
            timestamp_ms=timestamp_ms
        )

        # Check whether a face was detected
        if not result.face_landmarks:
            return tracking_data

        tracking_data.face_detected = True

        # Extract facial landmarks
        tracking_data.landmarks = [
            (landmark.x, landmark.y, landmark.z)
            for landmark in result.face_landmarks[0]
        ]

        # Extract facial expressions
        if result.face_blendshapes:

            measurements = {
                item.category_name: item.score
                for item in result.face_blendshapes[0]
            }

            tracking_data.expressions = FacialExpression(
                measurements=measurements
            )

        # Extract head orientation
        if result.facial_transformation_matrixes:

            matrix = result.facial_transformation_matrixes[0]

            rotation_matrix = matrix[:3, :3]

            angles = cv2.RQDecomp3x3(
                rotation_matrix
            )[0]

            pitch, yaw, roll = angles

            tracking_data.head_pose = HeadPose(
                pitch=float(pitch),
                yaw=float(yaw),
                roll=float(roll)
            )

        return tracking_data

    def close(self):

        if self.landmarker is not None:

            self.landmarker.close()
            self.landmarker = None

            print("Face tracking engine stopped.")