"""Health check server."""

from __future__ import annotations

import json
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from typing import Any

from app.logger import get_logger

log = get_logger(__name__)

_health_state: dict[str, Any] = {"status": "starting"}
_lock = threading.Lock()


def update_health(**kwargs: Any) -> None:
    with _lock:
        _health_state.update(kwargs)
        _health_state["status"] = "ok"


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/healthz":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            with _lock:
                body = json.dumps(_health_state).encode()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()
            
    def log_message(self, format, *args):
        pass


def start_health_server(port: int = 8080) -> None:
    server = HTTPServer(("0.0.0.0", port), _Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    log.info("Health server on :%d", port)
