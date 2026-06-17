from photo_organizer.config import load_config, DEFAULTS


def test_load_default_config():
    cfg = load_config(None)
    assert cfg["dry_run_default"] is True
    assert "image_extensions" in cfg
