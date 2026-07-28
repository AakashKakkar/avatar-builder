#!/usr/bin/env python3
"""Validate enum-to-SVG references and SVG XML syntax."""

from pathlib import Path
import sys
from xml.etree import ElementTree

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from avatar_app.catalog import AVATAR_PACKAGE, ENUMS


def main():
    missing = []
    invalid = []
    declared_paths = set()

    for enum_class in ENUMS.values():
        for item in enum_class:
            if not item.value:
                continue
            path = AVATAR_PACKAGE / enum_class.__path__ / f"{item.value}.svg"
            declared_paths.add(path.resolve())
            if not path.is_file():
                missing.append(path)
                continue
            try:
                ElementTree.parse(path)
            except ElementTree.ParseError as exc:
                invalid.append((path, exc))

    all_assets = {
        path.resolve()
        for path in (AVATAR_PACKAGE / "avatar_parts").rglob("*.svg")
    }
    undeclared = sorted(all_assets - declared_paths)

    print(f"Declared SVG entries: {len(declared_paths)}")
    print(f"Missing declared SVGs: {len(missing)}")
    print(f"Invalid SVG/XML files: {len(invalid)}")
    print(f"SVG files without enum entries: {len(undeclared)}")

    for path in missing:
        print(f"WARNING missing: {path.relative_to(AVATAR_PACKAGE.parent)}")
    for path in undeclared[:30]:
        print(f"WARNING undeclared: {path.relative_to(AVATAR_PACKAGE.parent)}")
    if len(undeclared) > 30:
        print(f"WARNING undeclared: ... and {len(undeclared) - 30} more")
    for path, error in invalid:
        print(f"ERROR invalid XML: {path}: {error}")

    if invalid:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
