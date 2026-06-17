"""Starter screenshot detector using names and folders."""
from pathlib import Path


SCREENSHOT_KEYWORDS = {"screenshot", "screenshots", "screen_shot", "screen-shot"}


def detect_screenshot(path: Path):
    name = path.name.lower()
    parts = {p.lower() for p in path.parts}
    if any(k in name for k in SCREENSHOT_KEYWORDS) or parts & SCREENSHOT_KEYWORDS:
        return {"category": "Screenshots_REVIEW", "confidence": 0.7, "reason": "filename or folder suggests screenshot"}
    return {"category": None}
