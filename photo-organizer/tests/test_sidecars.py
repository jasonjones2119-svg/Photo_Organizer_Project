from pathlib import Path
from photo_organizer.detectors.sidecars import detect_sidecar


def test_sidecar_recognizes_THM(tmp_path):
    v = tmp_path / "GX010123.MP4"
    v.write_text("")
    t = tmp_path / "GX010123.THM"
    t.write_text("")
    all_files = [v, t]
    r = detect_sidecar(t, all_files)
    assert r["category"] == "Sidecar_REVIEW"
    assert "probable" in (r.get("reason") or "") or r.get("matched_primary_file")
