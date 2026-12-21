from dataclasses import dataclass, field
from typing import Optional


@dataclass
class HeadPose:
    """Stores the orientation of the user's head."""

    pitch: float = 0.0
    yaw: float = 0.0
    roll: float = 0.0


@dataclass
class FacialExpression:
    """Stores facial expression measurements."""

    measurements: dict[str, float] = field(default_factory=dict)

    def get_score(self, expression_name: str) -> float:
        return self.measurements.get(expression_name, 0.0)


@dataclass
class FaceTrackingData:
    """Stores all tracking information for one video frame."""

    face_detected: bool = False

    # Facial landmark coordinates (x, y, z)
    landmarks: list[tuple[float, float, float]] = field(
        default_factory=list
    )

    # Facial expression measurements
    expressions: FacialExpression = field(
        default_factory=FacialExpression
    )

    # Head orientation
    head_pose: Optional[HeadPose] = None

    # Video frame timestamp
    timestamp_ms: int = 0