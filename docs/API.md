# API reference

Base endpoint: `/api/avatar`

## `GET /api/avatar`

Returns the current catalog:

```json
{
  "options": {
    "style": ["", "transparent", "circle"],
    "hair": ["", "no_hair", "big_hair"]
  },
  "defaults": {
    "top_kind": "hair",
    "skin_color": "#EDC092"
  },
  "counts": {
    "style": 12,
    "hair": 500
  },
  "component_combinations": "16836157433647822233600",
  "version": 1
}
```

`component_combinations` is a decimal string because its exact value is larger
than JavaScript's safe integer range. It counts component choices, including
optional “none” slots and the mutually exclusive hair/hat slot, but excludes
skin color.

The catalog response may be cached. Clients should not hardcode part IDs that are not present in `options`.

## `POST /api/avatar`

Accepts a JSON object and returns `image/svg+xml`.

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `style` | string | No | Face/base SVG identifier |
| `top_kind` | `"hair"` or `"hat"` | No | Defaults to `hair` |
| `top` | string | No | Must exist in the selected top catalog |
| `clothing` | string | No | Clothing identifier |
| `facial_hair` | string | No | Facial-hair identifier |
| `eyes` | string | No | Eye identifier |
| `eyebrows` | string | No | Eyebrow identifier |
| `mouth` | string | No | Mouth identifier |
| `nose` | string | No | Nose identifier |
| `accessory` | string | No | Accessory identifier |
| `necklace` | string | No | Necklace identifier |
| `skin_color` | hex color | No | Six digits, for example `#EDC092` |

An empty string means “none.” Omitted fields use the renderer’s empty/default behavior.

## Errors

Errors are JSON:

```json
{"error": "Unknown mouth part: 'NOT_A_REAL_PART'"}
```

| Status | Meaning |
| --- | --- |
| 400 | Invalid JSON, field, color, part, or body size |
| 422 | A required SVG unexpectedly disappeared from the deployment |
| 500 | Unhandled server error |

## CORS

The API sends `Access-Control-Allow-Origin: *`, allowing browser clients on other origins to call it.
