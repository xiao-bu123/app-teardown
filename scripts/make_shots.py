# -*- coding: utf-8 -*-
"""Convert project PNG screenshots to JPEGs and write pages.json.

Usage (from a research project directory):
    python scripts/make_shots.py
    python scripts/make_shots.py manifest.json --width 900 --quality 84
    python scripts/make_shots.py manifest.json --overwrite

All inputs and outputs must resolve inside the current project directory.
Existing outputs are protected unless --overwrite is explicitly supplied.
"""
import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

from PIL import Image


_WINDOWS_RESERVED = {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"}
_WINDOWS_RESERVED.update(f"COM{i}" for i in range(1, 10))
_WINDOWS_RESERVED.update(f"LPT{i}" for i in range(1, 10))


def _within(path, root):
    try:
        return os.path.normcase(os.path.commonpath([str(path), str(root)])) == os.path.normcase(str(root))
    except ValueError:
        return False


def _project_path(root, value, label, *, must_exist=False, expect_directory=False):
    if not isinstance(value, (str, os.PathLike)) or not os.fspath(value).strip():
        raise ValueError(f"{label} must be a non-empty path")
    raw = Path(value)
    if ".." in raw.parts:
        raise ValueError(f"{label} must not contain '..' path components: {value}")
    candidate = raw if raw.is_absolute() else root / raw
    try:
        resolved = candidate.resolve(strict=must_exist)
    except (OSError, RuntimeError) as exc:
        raise ValueError(f"cannot resolve {label} {value!s}: {exc}") from exc
    if not _within(resolved, root):
        raise ValueError(f"{label} resolves outside the project directory: {value}")
    if must_exist:
        if expect_directory and not resolved.is_dir():
            raise ValueError(f"{label} is not a directory: {value}")
        if not expect_directory and not resolved.is_file():
            raise ValueError(f"{label} is not a file: {value}")
    return resolved


def _safe_name(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("manifest item 'name' must be a non-empty string")
    name = value.strip()
    if name in {".", ".."} or "/" in name or "\\" in name:
        raise ValueError(f"unsafe output name: {value!r}")
    if any(ord(char) < 32 or char in '<>:"|?*' for char in name):
        raise ValueError(f"output name contains an invalid filename character: {value!r}")
    if name.endswith((".", " ")) or name.casefold().endswith(".jpg"):
        raise ValueError(f"output name must be a filename stem without a trailing dot/space or .jpg suffix: {value!r}")
    if name.split(".", 1)[0].upper() in _WINDOWS_RESERVED:
        raise ValueError(f"output name is reserved by Windows: {value!r}")
    return name


def _read_manifest(root, manifest_arg):
    if manifest_arg:
        manifest_path = _project_path(root, manifest_arg, "manifest", must_exist=True)
        try:
            with manifest_path.open("r", encoding="utf-8-sig") as stream:
                items = json.load(stream)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON in manifest {manifest_path}: {exc}") from exc
        except OSError as exc:
            raise ValueError(f"cannot read manifest {manifest_path}: {exc}") from exc
        if not isinstance(items, list):
            raise ValueError("manifest root must be a JSON array")
    else:
        pngs = sorted(root.glob("*.png"), key=lambda path: path.name.casefold())
        items = [
            {
                "src": path.name,
                "name": f"{index:02d}_{path.stem}",
                "caption": path.stem,
            }
            for index, path in enumerate(pngs, 1)
        ]
        print(f"No manifest supplied; scanning {len(items)} PNG file(s) in the project root.")
    return items


def _validate_image(path):
    if path.suffix.casefold() != ".png":
        raise ValueError(f"image source must be a PNG file: {path}")
    try:
        with Image.open(path) as image:
            image.verify()
    except Exception as exc:
        raise ValueError(f"cannot read image {path}: {type(exc).__name__}: {exc}") from exc


def _collect_items(root, items, width):
    if not isinstance(items, list):
        raise ValueError("manifest root must be a JSON array")
    planned = []
    seen_names = set()
    for index, item in enumerate(items, 1):
        if not isinstance(item, dict):
            raise ValueError(f"manifest item {index} must be a JSON object")
        if "src" not in item or "name" not in item:
            raise ValueError(f"manifest item {index} requires 'src' and 'name'")
        src = _project_path(root, item["src"], f"manifest item {index} src", must_exist=True)
        name = _safe_name(item["name"])
        key = os.path.normcase(name + ".jpg")
        if key in seen_names:
            raise ValueError(f"duplicate output name in manifest: {name}.jpg")
        seen_names.add(key)
        caption = item.get("caption", name)
        if not isinstance(caption, str):
            raise ValueError(f"manifest item {index} caption must be a string")
        _validate_image(src)
        try:
            with Image.open(src) as image:
                image.load()
                output_height = max(1, int(image.height * width / image.width))
        except Exception as exc:
            raise ValueError(f"cannot decode image {src}: {type(exc).__name__}: {exc}") from exc
        planned.append(
            {
                "src_path": src,
                "src_label": src.relative_to(root).as_posix(),
                "name": name,
                "caption": caption,
                "width": width,
                "height": output_height,
            }
        )
    return planned


def _preflight_targets(targets, overwrite, *, log_overwrite=True):
    existing = []
    for target in targets:
        if os.path.lexists(str(target)):
            if target.is_dir():
                raise ValueError(f"output target is a directory: {target}")
            if not overwrite:
                existing.append(target)
    if existing:
        paths = ", ".join(str(path) for path in existing)
        raise FileExistsError(f"output already exists; pass --overwrite to replace: {paths}")
    if log_overwrite and overwrite and any(os.path.lexists(str(path)) for path in targets):
        print("--overwrite enabled; existing output file(s) will be replaced.")


def run(args):
    if args.width <= 0:
        raise ValueError("--width must be greater than 0")
    if not 1 <= args.quality <= 95:
        raise ValueError("--quality must be between 1 and 95")

    root = Path.cwd().resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"project root is not a directory: {root}")
    out_dir = _project_path(root, args.out, "--out")
    items = _read_manifest(root, args.manifest)
    planned = _collect_items(root, items, args.width)

    pages_path = _project_path(root, "pages.json", "pages.json output")
    image_targets = [_project_path(root, out_dir / f"{item['name']}.jpg", "JPEG output") for item in planned]
    _preflight_targets([*image_targets, pages_path], args.overwrite)

    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_dir = _project_path(root, out_dir, "--out", must_exist=True, expect_directory=True)
        image_targets = [out_dir / f"{item['name']}.jpg" for item in planned]
        pages_path = _project_path(root, "pages.json", "pages.json output")
        _preflight_targets([*image_targets, pages_path], args.overwrite, log_overwrite=False)

        with tempfile.TemporaryDirectory(prefix=".make-shots-", dir=root) as stage_name:
            stage = Path(stage_name)
            metadata = []
            for index, (item, target) in enumerate(zip(planned, image_targets)):
                staged = stage / f"{index:04d}.jpg"
                try:
                    with Image.open(item["src_path"]) as image:
                        rgb = image.convert("RGB")
                        resized = rgb.resize(
                            (item["width"], item["height"]),
                            getattr(Image, "Resampling", Image).LANCZOS,
                        )
                        resized.save(staged, "JPEG", quality=args.quality, optimize=True, progressive=True)
                except Exception as exc:
                    raise ValueError(f"cannot convert image {item['src_path']}: {type(exc).__name__}: {exc}") from exc
                metadata.append(
                    {
                        "name": item["name"],
                        "caption": item["caption"],
                        "src": item["src_label"],
                        "w": item["width"],
                        "h": item["height"],
                        "bytes": staged.stat().st_size,
                    }
                )

            staged_pages = stage / "pages.json"
            with staged_pages.open("w", encoding="utf-8", newline="\n") as stream:
                json.dump(metadata, stream, ensure_ascii=False, indent=1)
                stream.write("\n")

            final_targets = [*image_targets, pages_path]
            _preflight_targets(final_targets, args.overwrite, log_overwrite=False)
            staged_targets = [stage / f"{index:04d}.jpg" for index in range(len(image_targets))]
            staged_targets.append(staged_pages)
            for staged, target in zip(staged_targets, final_targets):
                os.replace(staged, target)
    except OSError as exc:
        raise ValueError(f"filesystem operation failed: {exc}") from exc

    print(f"images: {len(metadata)}  total MB: {sum(item['bytes'] for item in metadata) / 1048576:.2f}")
    print(f"pages: {pages_path}")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", default=None, help="project-local JSON manifest")
    parser.add_argument("--width", type=int, default=1000)
    parser.add_argument("--quality", type=int, default=84)
    parser.add_argument("--out", default="shots", help="project-local output directory")
    parser.add_argument("--overwrite", action="store_true", help="replace existing JPG/pages.json outputs")
    args = parser.parse_args()
    try:
        return run(args)
    except (ValueError, FileExistsError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
