"""Command-line interface for Photo Organizer."""
import argparse
from pathlib import Path
from .config import load_config
from .scanner import Scanner
from .reporter import Reporter


def build_parser():
    p = argparse.ArgumentParser(prog="photo-organizer")
    sub = p.add_subparsers(dest="cmd")

    scan = sub.add_parser("scan", help="Scan a source folder")
    scan.add_argument("--source", required=True, help="Source folder to scan")
    scan.add_argument("--output", required=True, help="Output folder for planned copies")
    scan.add_argument("--limit", type=int, default=None, help="Limit number of files to scan")
    scan.add_argument("--dry-run", action="store_true", help="Force dry-run (default)")
    scan.add_argument("--copy", action="store_true", help="Actually copy files to output (unsafe)")
    scan.add_argument("--config", default=None, help="Optional config JSON")

    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.cmd == "scan":
        cfg = load_config(args.config)
        # default dry-run unless --copy supplied
        dry_run = True
        if args.copy:
            dry_run = False
        if args.dry_run:
            dry_run = True

        source = Path(args.source)
        output = Path(args.output)

        scanner = Scanner(cfg)
        results = scanner.scan(source, limit=args.limit)

        reporter = Reporter(output / "Reports")
        reporter.write(results, dry_run=dry_run)

        # perform copy-only if requested
        if not dry_run:
            from .file_actions import FileActions

            fa = FileActions(output)
            for r in results:
                if r.get("action") in ("would_copy", "would_sort"):
                    fa.copy_file(Path(r["original_path"]), Path(r["planned_output_path"]))

        print(f"Scan complete. Reports written to: {reporter.reports_dir}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
