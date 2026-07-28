# Architecture

Avatar Builder deliberately keeps the rendering core independent from the web framework.

## Request flow

```text
Browser controls
      │ JSON
      ▼
POST /api/avatar
      │ validate part IDs and color
      ▼
avatar_app.service
      │ resolve typed enums
      ▼
avatar.Avatar
      │ compose SVG fragments
      ▼
Complete SVG response
      │
      ├── displayed directly
      ├── downloaded as SVG
      └── rasterized in-browser to PNG
```

## Boundaries

- `avatar/` is the rendering engine. It understands SVG templates and enum-backed parts, but not HTTP.
- `avatar_app/` is the application layer. It discovers valid assets and validates untrusted input.
- `api/` is the transport layer. It adds HTTP semantics, CORS, cache headers, and response codes.
- `src/` is the browser client. Components consume the catalog and emit renderer payloads.

## Catalog integrity

Some historical enum entries do not have a matching SVG. `avatar_app.catalog.available_options()` checks the filesystem and only publishes renderable values. This prevents a missing file from becoming a user-facing choice.

## Security model

- Part values must exist in the server-generated catalog.
- Skin color accepts only six-digit hexadecimal values.
- Request bodies are limited to 64 KB.
- API responses include `X-Content-Type-Options: nosniff`.
- Rendering does not accept uploaded files, filesystem paths, or remote URLs.

## Extensibility

The engine is enum-driven. A new category requires an enum, SVG insertion point in the base style, renderer wiring, catalog exposure, and a UI field. New values within an existing category only require an enum entry and SVG asset.
