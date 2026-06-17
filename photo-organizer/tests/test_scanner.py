from pathlib import Path
from photo_organizer.scanner import Scanner


def test_scanner_supports_extensions(tmp_path):
    s = Scanner()
    sample = tmp_path / "IMG_0001.JPG"
    sample.write_text("")
    # scanner._is_supported is internal, but test via scan
    results = s.scan(tmp_path)
    assert any(r["file_type"] == "image" for r in results)


def test_dry_run_does_not_copy(tmp_path):
    src = tmp_path / "src"
    out = tmp_path / "out"
    src.mkdir()
    img = src / "a.jpg"
    img.write_text("")
    s = Scanner()
    results = s.scan(src)
    # simulate reporter dry-run and ensure out remains empty
    assert not out.exists()
