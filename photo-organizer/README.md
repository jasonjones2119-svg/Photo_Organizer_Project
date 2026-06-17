# Photo Organizer

A local photo & video organizer focused on safe, dry-run-first operations.

What it does
- Scans a source folder for photos, videos, and camera sidecars
- Detects candidate memes, screenshots, duplicates, and sidecar relationships
- Plans safe output categories under an `output/` folder
- Generates CSV and JSON reports describing planned actions

What it does NOT do (yet)
- Modifies or deletes original files
- Automatically process any real photo folders without explicit non-dry-run copy
- Perform face recognition (placeholder provided)

Safety rules (read me!)
- Default mode is a dry-run. No copying occurs unless `--copy` provided.
- The tool will never delete originals.
- Do not commit photos, videos, or generated reports to Git (see `.gitignore`).

Quickstart (local install)
1. Create a venv and activate

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install in editable mode

```bash
pip install -e .
```

3. Run help

```bash
photo-organizer --help
```

Dry-run scan example (safe):

```bash
photo-organizer scan --source ./tests/sample_inputs --output ./output --dry-run
```

Limit to 100 files (dry-run):

```bash
photo-organizer scan --source ./tests/sample_inputs --output ./output --limit 100
```

Copy mode (will copy planned files into `output/`):

```bash
photo-organizer scan --source ./tests/sample_inputs --output ./output --copy
```

Why `.gitignore` exists
- We intentionally ignore common photo/video/media extensions and output/report folders so private media is never committed.

About sidecar files
- `.LRV` — low-resolution video proxies
- `.THM` — camera thumbnail files
- `.AAE` — Apple photo adjustment sidecars
- `.XMP` — metadata sidecars
