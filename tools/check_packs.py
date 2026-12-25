"""Check pack metadata and artwork references using the Python standard library."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS = {"manifest", "inputs", "outputs", "layout", "capabilities"}
ASSET = re.compile(r"assets/[a-zA-Z0-9_-]+\.(png|jpe?g)", re.IGNORECASE)


def read_document(folder, name):
    path = folder / f"{name}.json"
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 4 * 1024 * 1024:
        raise ValueError(f"Expected a JSON file up to 4 MiB at {path.name}")
    doc = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(doc, dict):
        raise ValueError(f"{path.name} must contain an object")
    return doc


def check_artwork(folder, layout, ids):
    bake = layout.get("bake", {})
    names = [layout.get("background"), bake.get("plate"), bake.get("hub")]
    for layer in ("bodies", "rotors", "masks"):
        for key, name in bake.get(layer, {}).items():
            if key not in ids:
                raise ValueError(f"Unknown control {key} in bake.{layer}")
            names.append(name)
    for name in names:
        if name is None:
            continue
        if not isinstance(name, str) or not ASSET.fullmatch(name):
            raise ValueError(f"Invalid artwork reference {name!r}")
        image = folder / name
        if image.parent.is_symlink() or image.is_symlink() or not image.is_file():
            raise ValueError(f"Missing or linked artwork {name}")
        if image.stat().st_size > 32 * 1024 * 1024:
            raise ValueError(f"Artwork exceeds 32 MiB at {name}")


def check_pack(folder):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Expected a pack directory")
    docs = {name: read_document(folder, name) for name in sorted(DOCUMENTS)}
    manifest = docs["manifest"]
    if manifest.get("format") != 1:
        raise ValueError("Expected manifest format 1")
    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,80}", manifest["id"]):
        raise ValueError("Invalid pack ID")
    if not re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]):
        raise ValueError("Expected a three-part version")
    if not manifest["name"].strip() or not manifest["license"].strip():
        raise ValueError("Name and license are required")
    layout = docs["layout"]
    if layout.get("unit") != "mm":
        raise ValueError("Use millimetres for catalog layouts")
    if not all(50 <= layout[key] <= 2000 for key in ("width", "height")):
        raise ValueError("Invalid chassis width or depth")
    controls = layout["controls"]
    if not isinstance(controls, list) or len(controls) > 512:
        raise ValueError("Expected at most 512 controls")
    ids = set()
    for part in controls:
        key = part["id"]
        if not key.strip() or key in ids:
            raise ValueError(f"Empty or duplicate control ID {key!r}")
        if not all(0.5 <= part[d] <= 1000 for d in ("w", "h")):
            raise ValueError(f"Invalid dimensions for {key}")
        if part.get("shape") == "circle" and part["w"] != part["h"]:
            raise ValueError(f"Diameter mismatch for {key}")
        ids.add(key)
    check_artwork(folder, layout, ids)
    return manifest["id"], len(ids)


def main():
    packs = set()
    errors = []
    for group in ("packs", "examples"):
        parent = ROOT / group
        if parent.is_symlink() or not parent.is_dir():
            errors.append(f"Missing or linked {group} directory")
            continue
        for folder in sorted(parent.iterdir()):
            if folder.name in {"README.md", ".gitkeep"}:
                continue
            try:
                pack_id, count = check_pack(folder)
                if pack_id in packs:
                    raise ValueError(f"Duplicate pack ID {pack_id}")
                packs.add(pack_id)
                print(f"{group}/{folder.name} ({count} controls)")
            except (ValueError, TypeError, AttributeError, OSError, KeyError) as error:
                errors.append(f"{group}/{folder.name} — {error}")
    if not packs:
        errors.append("No packs found")
    for message in errors:
        print(message, file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
