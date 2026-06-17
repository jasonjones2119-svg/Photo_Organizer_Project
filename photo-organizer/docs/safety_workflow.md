# Safety Workflow

1. Build the app and review the README.
2. Create synthetic sample data in a temp folder (do not use real photos).
3. Run a dry-run scan on the sample data and inspect reports.
4. Run a limited scan (e.g., --limit 100) on a copy of a small set of real files.
5. Review reports and planned copy destinations under `output/`.
6. Only when satisfied, re-run with `--copy` to actually copy files to `output/`.
7. Never enable any automatic deletion.

Keep originals unchanged and keep backups of important media.
