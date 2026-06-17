"""Safe file actions: copy-only behavior with unique naming."""
from pathlib import Path
import shutil


class FileActions:
    def __init__(self, output_root: Path):
        self.output_root = Path(output_root)

    def _unique_path(self, dest: Path) -> Path:
        if not dest.exists():
            return dest
        stem = dest.stem
        suf = dest.suffix
        parent = dest.parent
        i = 1
        while True:
            candidate = parent / f"{stem}_duplicate_{i:03d}{suf}"
            if not candidate.exists():
                return candidate
            i += 1

    def copy_file(self, src: Path, dest_relative: Path) -> Path:
        dest = self.output_root / dest_relative
        dest_parent = dest.parent
        dest_parent.mkdir(parents=True, exist_ok=True)
        dest_unique = self._unique_path(dest)
        shutil.copy2(src, dest_unique)
        return dest_unique
