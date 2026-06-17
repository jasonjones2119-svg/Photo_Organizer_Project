"""Starter meme detector based on filenames and folder names."""
from pathlib import Path


MEME_KEYWORDS = {"meme", "memes", "reaction", "funny", "lol", "mfw"}


def detect_meme(path: Path):
    name = path.name.lower()
    parts = {p.lower() for p in path.parts}
    if any(k in name for k in MEME_KEYWORDS) or parts & MEME_KEYWORDS:
        return {"category": "Memes_REVIEW_DELETE", "confidence": 0.6, "reason": "filename or folder suggests meme"}
    return {"category": None}
