"""Scanner that walks source tree and applies detectors."""
from pathlib import Path
from typing import List
from .config import DEFAULTS
from .detectors.sidecars import detect_sidecar
from .detectors.duplicates import detect_duplicates
from .detectors.memes import detect_meme
from .detectors.screenshots import detect_screenshot


class Scanner:
    def __init__(self, config=None):
        self.config = config or DEFAULTS
        self.image_exts = {e.lower() for e in self.config["image_extensions"]}
        self.video_exts = {e.lower() for e in self.config["video_extensions"]}
        self.sidecar_exts = {e for e in self.config["sidecar_extensions"]}
        self.output_names = self.config["output_folders"]

    def _is_supported(self, p: Path):
        ext = p.suffix.lower()
        if ext in self.image_exts:
            return "image"
        if ext in self.video_exts:
            return "video"
        if ext in {s.lower() for s in self.sidecar_exts}:
            return "sidecar"
        return None

    def scan(self, source: Path, limit: int | None = None) -> List[dict]:
        source = Path(source)
        files = []
        for p in source.rglob("*"):
            if p.is_file():
                if self._is_supported(p):
                    files.append(p)
                    if limit and len(files) >= limit:
                        break

        results = []
        seen_hashes = {}

        # first pass: duplicates and sidecar matching need full list
        for p in files:
            ftype = self._is_supported(p)
            entry = {
                "original_path": str(p),
                "file_type": ftype,
                "category": None,
                "confidence": 0.0,
                "reason": None,
                "action": "would_copy",
                "planned_output_path": None,
                "matched_primary_file": None,
            }

            # duplicates
            dup = detect_duplicates(p, seen_hashes)
            if dup.get("is_duplicate"):
                entry["category"] = self.output_names.get("duplicates")
                entry["confidence"] = 0.95
                entry["reason"] = f"Exact duplicate of {dup.get('matched')}"
                results.append(entry)
                continue

            # sidecar
            if ftype == "sidecar":
                sd = detect_sidecar(p, files)
                entry["category"] = sd.get("category") or self.output_names.get("sidecars")
                entry["confidence"] = sd.get("confidence", 0.6)
                entry["reason"] = sd.get("reason")
                entry["matched_primary_file"] = sd.get("matched_primary_file")
                results.append(entry)
                continue

            # memes
            m = detect_meme(p)
            if m.get("category"):
                entry["category"] = m["category"]
                entry["confidence"] = m["confidence"]
                entry["reason"] = m["reason"]
                results.append(entry)
                continue

            # screenshots
            s = detect_screenshot(p)
            if s.get("category"):
                entry["category"] = s["category"]
                entry["confidence"] = s["confidence"]
                entry["reason"] = s["reason"]
                results.append(entry)
                continue

            # default categorize by type
            if ftype == "image":
                entry["category"] = self.output_names.get("photos")
                entry["confidence"] = 0.5
            elif ftype == "video":
                entry["category"] = self.output_names.get("videos")
                entry["confidence"] = 0.5
            else:
                entry["category"] = self.output_names.get("unsorted")
                entry["confidence"] = 0.1

            # planned output path: place under category with original filename
            entry["planned_output_path"] = f"{entry['category']}/{p.name}"

            results.append(entry)

        # ensure every entry has planned_output_path
        for e in results:
            if not e.get("planned_output_path"):
                name = Path(e["original_path"]).name
                cat = e.get("category") or self.output_names.get("unsorted")
                e["planned_output_path"] = f"{cat}/{name}"

        return results
