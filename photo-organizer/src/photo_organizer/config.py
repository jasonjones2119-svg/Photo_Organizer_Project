"""Configuration loading and defaults."""
import json
from pathlib import Path


DEFAULTS = {
    "image_extensions": [
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".webp",
        ".heic",
        ".bmp",
        ".tiff",
        ".tif",
        ".raw",
        ".cr2",
        ".nef",
        ".arw",
        ".dng",
    ],
    "video_extensions": [
        ".mp4",
        ".mov",
        ".avi",
        ".mkv",
        ".webm",
        ".m4v",
        ".wmv",
    ],
    "sidecar_extensions": [".lrv", ".LRV", ".thm", ".THM", ".aae", ".AAE", ".xmp", ".XMP"],
    "output_folders": {
        "photos": "Photos_REVIEW",
        "videos": "Videos_REVIEW",
        "memes": "Memes_REVIEW_DELETE",
        "screenshots": "Screenshots_REVIEW",
        "duplicates": "Duplicates_REVIEW",
        "people": "People_REVIEW",
        "sidecars": "Sidecar_REVIEW",
        "documents": "Documents_REVIEW",
        "unsorted": "Unsorted_REVIEW",
        "reports": "Reports",
    },
    "dry_run_default": True,
    "copy_default": False,
    "limit_default": None,
}


def load_config(path: str | None):
    cfg = DEFAULTS.copy()
    if path:
        p = Path(path)
        if p.exists():
            data = json.loads(p.read_text())
            cfg.update(data)
    return cfg
