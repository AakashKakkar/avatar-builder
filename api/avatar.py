"""Public avatar catalog and rendering API."""

import json
from http.server import BaseHTTPRequestHandler

from avatar_app import catalog_response, render_avatar


MAX_BODY_BYTES = 64 * 1024


class handler(BaseHTTPRequestHandler):
    def _send(self, body, content_type, status=200, cache_control="no-store"):
        content = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", cache_control)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(content)

    def _json(self, value, status=200, cache_control="no-store"):
        self._send(
            json.dumps(value, separators=(",", ":")),
            "application/json; charset=utf-8",
            status,
            cache_control,
        )

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Max-Age", "86400")
        self.end_headers()

    def do_GET(self):
        self._json(
            catalog_response(),
            cache_control="public, max-age=300, s-maxage=3600",
        )

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > MAX_BODY_BYTES:
                raise ValueError("Request body must be between 1 byte and 64 KB")
            payload = json.loads(self.rfile.read(length))
            svg = render_avatar(payload)
            self._send(svg, "image/svg+xml; charset=utf-8")
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            self._json({"error": str(exc)}, status=400)
        except FileNotFoundError as exc:
            self._json(
                {"error": f"Required avatar asset is missing: {exc.filename}"},
                status=422,
            )
