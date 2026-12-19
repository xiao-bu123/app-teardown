# -*- coding: utf-8 -*-
"""Build a single-file HTML report and Markdown backups from project JSON.

Usage (from a research project directory):
    python scripts/build_report.py
    python scripts/build_report.py templates/report.json --root .
    python scripts/build_report.py report.json --root . --overwrite

The report JSON, referenced screenshots and all outputs must remain inside the
selected project root. Existing HTML/Markdown outputs require --overwrite.
"""
import argparse
import json
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report_lib  # noqa: E402


def load(path, root):
    report_path = report_lib.resolve_project_path(root, path, "report JSON", must_exist=True)
    try:
        with report_path.open("r", encoding="utf-8-sig") as stream:
            obj = json.load(stream)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in report file {report_path}: {exc}") from exc
    except OSError as exc:
        raise ValueError(f"cannot read report file {report_path}: {exc}") from exc
    if not isinstance(obj, dict):
        raise ValueError("report JSON root must be an object")
    return SimpleNamespace(**obj)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json", nargs="?", default=os.path.join("templates", "report.json"))
    parser.add_argument("--root", default=".", help="project directory (the explicit file-access boundary)")
    parser.add_argument("-o", "--out", default=None, help="project-local HTML path (default <slug>.html)")
    parser.add_argument("--shots", default=None, help="project-local screenshot directory (default shots)")
    parser.add_argument("--overwrite", action="store_true", help="replace existing HTML and Markdown outputs")
    args = parser.parse_args()
    try:
        root = report_lib.resolve_project_root(args.root)
        data = load(args.json, root)
        report_lib.build(
            data,
            root,
            out_html=args.out,
            img_dir=args.shots,
            overwrite=args.overwrite,
        )
    except (ValueError, FileExistsError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
