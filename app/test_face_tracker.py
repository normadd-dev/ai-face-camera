import cv2
import time

from app.face_tracking.face_tracker import FaceTracker


# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise RuntimeError("Unable to access webcam.")


# Create face tracking engine
tracker = FaceTracker()

try:

    tracker.start()

    print("Live face tracking engine is running.")
    print("Press Q to stop.")

    start_time = time.perf_counter()
    frame_count = 0

    while True:

        success, frame = camera.read()

        if not success:
            print("Unable to retrieve webcam frame.")
            break

        # Generate timestamp
        timestamp_ms = int(
            (time.perf_counter() - start_time) * 1000
        )

        # Process webcam frame
        tracking_data = tracker.process_frame(
            frame,
            timestamp_ms
        )

        frame_count += 1

        if tracking_data.face_detected:

            # Display face detection status
            cv2.putText(
                frame,
                "Face detected",
                (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # Display number of landmarks
            cv2.putText(
                frame,
                f"Landmarks: {len(tracking_data.landmarks)}",
                (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # Display smile measurement
            smile = tracking_data.expressions.get_score(
                "mouthSmileLeft"
            )

            cv2.putText(
                frame,
                f"Smile: {smile:.2f}",
                (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # Display head orientation
            if tracking_data.head_pose:

                pose = tracking_data.head_pose

                cv2.putText(
                    frame,
                    f"Yaw: {pose.yaw:.1f}",
                    (20, 120),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Pitch: {pose.pitch:.1f}",
                    (20, 150),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Roll: {pose.roll:.1f}",
                    (20, 180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

        else:

            cv2.putText(
                frame,
                "No face detected",
                (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )

        # Draw facial landmarks
        if tracking_data.face_detected:

            height, width = frame.shape[:2]

            for x, y, z in tracking_data.landmarks:

                point_x = int(x * width)
                point_y = int(y * height)

                cv2.circle(
                    frame,
                    (point_x, point_y),
                    1,
                    (0, 255, 0),
                    -1
                )

        # Display webcam
        cv2.imshow(
            "AI Face Camera - Face Tracking Engine",
            frame
        )

        # Exit when Q is pressed
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    tracker.close()
    camera.release()
    cv2.destroyAllWindows()

    print("Face tracking test completed.")