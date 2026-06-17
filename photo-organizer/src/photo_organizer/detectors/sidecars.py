"""Detect camera sidecar files and relationships."""
from pathlib import Path
from typing import List

VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".webm", ".m4v", ".wmv"}
THUMB_EXTS = {".thm", ".THM"}
LRV_EXTS = {".lrv", ".LRV"}
AAE_EXTS = {".aae", ".AAE"}
XMP_EXTS = {".xmp", ".XMP"}


def detect_sidecar(path: Path, all_files: List[Path]):
    ext = path.suffix
    lower = ext.lower()
    category = None
    reason = None
    matched = None
    confidence = 0.6

    if ext in THUMB_EXTS:
        category = "Sidecar_REVIEW"
        reason = "Thumbnail sidecar (.THM)"
    elif ext in LRV_EXTS:
        category = "Sidecar_REVIEW"
        reason = "Low-resolution video proxy (.LRV)"
    elif ext in AAE_EXTS:
        category = "Sidecar_REVIEW"
        reason = "Apple adjustment sidecar (.AAE)"
    elif ext in XMP_EXTS:
        category = "Sidecar_REVIEW"
        reason = "Metadata sidecar (.XMP)"

    # Try to find matching primary file by base name
    base = path.stem
    for f in all_files:
        if f.stem == base and f.suffix.lower() in VIDEO_EXTS:
            matched = str(f)
            reason = (reason or "Sidecar") + f"; probable match: {f.name}"
            confidence = 0.85
            break

    return {
        "category": category,
        "confidence": confidence,
        "reason": reason,
        "matched_primary_file": matched,
    }
