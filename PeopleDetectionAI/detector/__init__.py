from .object_detector import BaseDetector, ObjectDetector
from .people_detector import PeopleDetector
from .face_detector import FaceDetector
from .detector_factory import build_detector

__all__ = ["BaseDetector", "ObjectDetector", "PeopleDetector", "FaceDetector", "build_detector"]
