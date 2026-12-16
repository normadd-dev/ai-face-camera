import cv2

# Connect to the default webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not access webcam.")
else:
    print("Webcam connected successfully!")

    while True:
        success, frame = camera.read()

        if not success:
            print("Error: Could not read video frame.")
            break

        cv2.imshow("AI Face Camera - Webcam Test", frame)

        # Press Q to close the camera window
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

camera.release()
cv2.destroyAllWindows()
