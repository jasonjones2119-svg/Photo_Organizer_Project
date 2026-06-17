"""Detectors package."""
from .duplicates import detect_duplicates
from .sidecars import detect_sidecar
from .memes import detect_meme
from .screenshots import detect_screenshot
from .faces import detect_faces

__all__ = [
    "detect_duplicates",
    "detect_sidecar",
    "detect_meme",
    "detect_screenshot",
    "detect_faces",
]
