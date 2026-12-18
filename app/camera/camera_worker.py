from PySide6.QtCore import QThread, Signal

from app.camera.camera_manager import CameraManager


class CameraWorker(QThread):

    # Sends captured video frames to the main application
    frame_ready = Signal(object)

    # Reports camera errors
    camera_error = Signal(str)

    def __init__(self, camera_index=0):
        super().__init__()

        self.camera_index = camera_index
        self.running = False
        self.camera_manager = None

    def run(self):

        # Create and start the camera inside this thread
        self.camera_manager = CameraManager(self.camera_index)

        if not self.camera_manager.start():
            self.camera_error.emit(
                "Unable to access webcam. Check your camera connection."
            )
            self.camera_manager = None
            return

        self.running = True

        # Continuously capture frames
        while self.running:

            frame = self.camera_manager.read_frame()

            if frame is None:
                self.camera_error.emit(
                    "Unable to retrieve a webcam frame."
                )
                break

            self.frame_ready.emit(frame)

        # Release the webcam when the thread stops
        self.camera_manager.stop()
        self.camera_manager = None

    def stop(self):

        # Request the background thread to stop
        self.running = False