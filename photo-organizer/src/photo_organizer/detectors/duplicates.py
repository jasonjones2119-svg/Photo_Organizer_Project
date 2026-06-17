"""Starter duplicate detector using exact file hashing."""
from pathlib import Path
import hashlib


def file_hash(path: Path, chunk_size=65536):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()


def detect_duplicates(path: Path, seen_hashes: dict):
    try:
        h = file_hash(path)
    except Exception:
        return {"is_duplicate": False}

    if h in seen_hashes:
        return {"is_duplicate": True, "matched": seen_hashes[h], "hash": h}
    else:
        seen_hashes[h] = str(path)
        return {"is_duplicate": False, "hash": h}
