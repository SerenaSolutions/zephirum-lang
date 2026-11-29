#!/usr/bin/env python3
"""
MISSION CONTROL SERVER — serviço HTTP do executor (Gen 1, mínimo e auditável).

O painel (Serena Mission Control) planeja; este serviço EXECUTA, com:
  - token obrigatório (MISSION_TOKEN) — fail-closed: sem token, não sobe;
  - níveis de autonomia 1/2/3 do Executor (o nível 3 devolve needs_approval);
  - cadeia hash-linked devolvida inteira para auditoria;
  - limite de payload (64 KiB) e JSON estrito;
  - bind 127.0.0.1 por omissão (exposição externa é decisão explícita).

Uso:
  export MISSION_TOKEN=...          # nunca no chat, nunca no repo
  python3 mission_control_server.py --port 8765 --workspace /caminho

Endpoints:
  GET  /health   -> {"status":"ok", ...}
  POST /mission  -> {"tasks":[{id,cmd,level,depends_on}]} -> recibo selado
"""
import argparse
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mission_control import Executor

MAX_BODY = 64 * 1024
TOKEN = os.environ.get("MISSION_TOKEN", "")
WORKSPACE = os.getcwd()


class Handler(BaseHTTPRequestHandler):
    server_version = "MissionControl/1.0"

    def _send(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _authorized(self):
        auth = self.headers.get("Authorization", "")
        return bool(TOKEN) and auth == "Bearer " + TOKEN

    def do_GET(self):
        if self.path == "/health":
            return self._send(200, {"status": "ok", "service": "mission-control",
                                    "autonomy": "levels 1-3",
                                    "token_required": True})
        return self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/mission":
            return self._send(404, {"error": "not found"})
        if not self._authorized():
            return self._send(401, {"error": "missing or invalid token"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return self._send(400, {"error": "invalid Content-Length"})
        if length <= 0 or length > MAX_BODY:
            return self._send(400, {"error": "body must be 1..%d bytes" % MAX_BODY})
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return self._send(400, {"error": "invalid JSON"})
        tasks = payload.get("tasks")
        if not isinstance(tasks, list) or not tasks:
            return self._send(400, {"error": "tasks must be a non-empty list"})
        for t in tasks:
            if not isinstance(t, dict) or "id" not in t or "cmd" not in t:
                return self._send(400, {"error": "each task needs id and cmd"})
            if int(t.get("level", 1)) not in (1, 2, 3):
                return self._send(400, {"error": "level must be 1, 2 or 3"})
        ex = Executor(WORKSPACE)
        receipt = ex.run_mission(tasks)
        return self._send(200, {"receipt": receipt, "chain": ex.chain})

    def log_message(self, fmt, *args):
        sys.stderr.write("[mission-control] %s\n" % (fmt % args))


def main():
    global WORKSPACE
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--workspace", default=os.getcwd())
    a = ap.parse_args()
    if not TOKEN:
        print("REFUSED (§12): MISSION_TOKEN is not set — the service will not "
              "start without authentication", file=sys.stderr)
        return 2
    WORKSPACE = a.workspace
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    print("mission-control listening on 127.0.0.1:%d (workspace=%s)"
          % (a.port, WORKSPACE))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
