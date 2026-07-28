# Adding avatar parts

## 1. Choose a category

Existing categories and their SVG locations are declared with `__path__` in `avatar/enums/*.py`.

Examples:

- hair: `avatar/avatar_parts/top/hair`
- clothing: `avatar/avatar_parts/clothes`
- eyes: `avatar/avatar_parts/eyes`
- mouth: `avatar/avatar_parts/mouth`

## 2. Prepare the SVG

- Keep the artwork inside the coordinate system used by the target category.
- Preserve the expected insertion-point IDs used by the renderer.
- Avoid scripts, external images, remote fonts, and remote URLs.
- Use a unique, stable filename containing only letters, numbers, and underscores.
- Optimize the SVG without flattening IDs that the renderer needs.

## 3. Add the enum value

Add a member to the category’s enum:

```python
MY_NEW_HAIR = "MY_NEW_HAIR"
```

Then add:

```text
avatar/avatar_parts/top/hair/MY_NEW_HAIR.svg
```

The enum value and filename must match exactly.

## 4. Validate

```bash
python3 scripts/check_assets.py
python3 -m unittest discover -s tests
```

The asset check reports:

- enum entries with missing files;
- malformed SVG/XML;
- SVG files that are not represented by an enum.

Historical unmatched files are reported as warnings so contributors can clean them up incrementally. New changes should not increase any warning count.

## 5. Test visually

Run `python3 dev_server.py`, select the new part, and test:

- desktop and mobile layouts;
- SVG download;
- PNG download;
- combinations with accessories and facial hair where relevant.
