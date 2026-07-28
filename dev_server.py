"""Zero-dependency local development server."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from api.avatar import handler as AvatarAPIHandler


ROOT = Path(__file__).resolve().parent


class DevelopmentHandler(AvatarAPIHandler, SimpleHTTPRequestHandler):
    def _is_avatar_api(self):
        return self.path.split("?", 1)[0] == "/api/avatar"

    def do_GET(self):
        if self._is_avatar_api():
            return AvatarAPIHandler.do_GET(self)
        return SimpleHTTPRequestHandler.do_GET(self)

    def do_POST(self):
        if self._is_avatar_api():
            return AvatarAPIHandler.do_POST(self)
        self.send_error(404)

    def do_OPTIONS(self):
        if self._is_avatar_api():
            return AvatarAPIHandler.do_OPTIONS(self)
        self.send_error(404)


if __name__ == "__main__":
    host, port = "127.0.0.1", 8765
    request_handler = partial(DevelopmentHandler, directory=str(ROOT))
    server = ThreadingHTTPServer((host, port), request_handler)
    print(f"Avatar Builder is running at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Avatar Builder")
    finally:
        server.server_close()
