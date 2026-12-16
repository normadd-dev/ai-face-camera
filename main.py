
import sys
import time
import cv2

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QFrame
)

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap

from app.camera.camera_manager import CameraManager


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Face Camera")
        self.setMinimumSize(1100, 700)

        # Camera manager
        self.camera_manager = CameraManager()

        # FPS calculation variable
        self.frame_count = 0
        self.fps_start_time = time.time()

        # Timer for retrieving camera frames
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_camera_frame)

        # Main application container
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        # Sidebar
        sidebar = QWidget()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("background-color: #202020;")

        sidebar_layout = QVBoxLayout(sidebar)

        logo = QLabel("AI FACE CAMERA")
        logo.setStyleSheet("""
            color: white;
            font-size: 20px;
            font-weight: bold;
            padding: 15px;
        """)

        sidebar_layout.addWidget(logo)

        navigation_items = [
            "Dashboard",
            "Transformations",
            "Recordings",
            "Settings"
        ]

        for item in navigation_items:
            button = QPushButton(item)

            button.setStyleSheet("""
                QPushButton {
                    color: white;
                    background-color: transparent;
                    border: none;
                    padding: 15px;
                    text-align: left;
                    font-size: 14px;
                }

                QPushButton:hover {
                    background-color: #353535;
                }
            """)

            sidebar_layout.addWidget(button)

        sidebar_layout.addStretch()

        # Main content
        content = QWidget()
        content.setStyleSheet("background-color: #151515;")

        content_layout = QVBoxLayout(content)

        heading = QLabel("Dashboard")
        heading.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        content_layout.addWidget(heading)

        description = QLabel(
            "Manage your camera and face transformations."
        )

        description.setStyleSheet("color: #aaaaaa;")

        content_layout.addWidget(description)

        # Camera preview panels
        preview_layout = QHBoxLayout()

        original_panel = QFrame()
        original_panel.setStyleSheet(
            "background-color: #252525; border-radius: 10px;"
        )

        original_layout = QVBoxLayout(original_panel)

        original_title = QLabel("Original Camera")
        original_title.setStyleSheet(
            "color: white; font-size: 18px; font-weight: bold;"
        )

        original_layout.addWidget(original_title)

        # FPS Counter
        self.fps_label = QLabel("FPS: 0")
        self.fps_label.setStyleSheet(
            "color: #00ff88; font-size: 14px; font-weight: bold;"
        )

        original_layout.addWidget(self.fps_label)

        self.camera_preview = QLabel("Webcam preview will appear here")
        self.camera_preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.camera_preview.setStyleSheet("color: #aaaaaa;")

        original_layout.addWidget(self.camera_preview)

        transformed_panel = QFrame()
        transformed_panel.setStyleSheet(
            "background-color: #252525; border-radius: 10px;"
        )

        transformed_layout = QVBoxLayout(transformed_panel)

        transformed_title = QLabel("AI Transformation")
        transformed_title.setStyleSheet(
            "color: white; font-size: 18px; font-weight: bold;"
        )

        transformed_layout.addWidget(transformed_title)

        transformed_preview = QLabel(
            "Transformed preview will appear here"
        )

        transformed_preview.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        transformed_preview.setStyleSheet("color: #aaaaaa;")

        transformed_layout.addWidget(transformed_preview)

        preview_layout.addWidget(original_panel)
        preview_layout.addWidget(transformed_panel)

        content_layout.addLayout(preview_layout)

        # Camera controls
        controls_layout = QHBoxLayout()

        start_button = QPushButton("Start Camera")
        stop_button = QPushButton("Stop Camera")

        start_button.clicked.connect(self.start_camera)
        stop_button.clicked.connect(self.stop_camera)

        controls_layout.addWidget(start_button)
        controls_layout.addWidget(stop_button)

        content_layout.addLayout(controls_layout)

        content_layout.addStretch()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

    def start_camera(self):

        if self.camera_manager.start():
            self.camera_preview.setText("Starting camera...")
            self.timer.start(30)

        else:
            self.camera_preview.setText(
                "Unable to access webcam. Check your camera connection."
            )

    def update_camera_frame(self):

        frame = self.camera_manager.read_frame()

        if frame is None:
            return

        # calculate FPS
        self.frame_count += 1
        elapsed_time = time.time() - self.fps_start_time

        if elapsed_time >= 1.0:
            fps = self.frame_count / elapsed_time

            self.fps_label.setText(f"FPS: {fps:.1f}")

            self.frame_count = 0
            self.fps_start_time = time.time()

        # OpenCV uses BGR; Qt expects RGB.
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        height, width, channels = frame.shape
        bytes_per_line = channels * width

        image = QImage(
            frame.data,
            width,
            height,
            bytes_per_line,
            QImage.Format.Format_RGB888
        )

        pixmap = QPixmap.fromImage(image)

        self.camera_preview.setPixmap(
            pixmap.scaled(
                self.camera_preview.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )

    def stop_camera(self):

        self.timer.stop()
        self.camera_manager.stop()

        self.camera_preview.clear()
        self.camera_preview.setText("Webcam preview will appear here")

    def closeEvent(self, event):

        self.stop_camera()
        event.accept()


app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())
