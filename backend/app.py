"""Single-user workspace service. Run from the repository root."""
import json
import os
from . import repository
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4
from wsgiref.simple_server import make_server

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / "local-data" / "workspace.sqlite3"


def workspace(database):
    path = Path(database)
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS projects (
            id TEXT PRIMARY KEY, name TEXT NOT NULL CHECK(length(name) BETWEEN 1 AND 100),
            created_at TEXT NOT NULL)""")

        repository.schema(db)

    def route(env):
        host = env.get("HTTP_HOST", "")
        origin = env.get("HTTP_ORIGIN")
        if host.split(":")[0] not in {"127.0.0.1", "localhost"}:
            return "403 Forbidden", {"error": "Local requests only"}
        if origin and origin != "http://" + host:
            return "403 Forbidden", {"error": "Origin rejected"}
        endpoint = (env["REQUEST_METHOD"], env["PATH_INFO"])
        if endpoint == ("GET", "/workspace"):
            return "200 OK", (ROOT / "frontend" / "workspace.html").read_bytes()
        if endpoint[0]=="POST" and endpoint[1].startswith("/api/workspace/"):
            if env.get("CONTENT_TYPE","").split(";")[0]!="application/json":
                return "415 Unsupported Media Type", {"error":"Expected JSON"}
            try:
                length=int(env.get("CONTENT_LENGTH") or 0)
                if not 0<length<=65536:
                    return "413 Payload Too Large", {"error":"Expected up to 64 KiB"}
                request=repository.strict_json(env["wsgi.input"].read(length).decode("utf-8"))
                if not isinstance(request,dict):
                    raise ValueError("Expected JSON object")
                with closing(sqlite3.connect(path)) as db, db:
                    db.execute("BEGIN IMMEDIATE")
                    return "200 OK", repository.action(db,endpoint[1].split("/")[-1],request)
            except (ValueError, KeyError, TypeError, RecursionError, OverflowError) as exc:
                return "422 Unprocessable Entity", {"error":str(exc)[:180]}
        if endpoint == ("GET", "/"):
            return "200 OK", (ROOT / "frontend" / "index.html").read_bytes()
        if endpoint == ("GET", "/api/health"):
            return "200 OK", {"service": "ValidTrace", "status": "ready", "analysis": "portable", "backends": ["symbolic", "finite"], "native_z3": "unavailable"}
        if endpoint == ("POST", "/api/analysis"):
            return "503 Service Unavailable", {"status": "unavailable", "reason": "Verified solver engine unavailable"}
        if endpoint == ("GET", "/api/projects"):
            with closing(sqlite3.connect(path)) as db:
                db.row_factory = sqlite3.Row
                rows = db.execute("SELECT id,name,created_at FROM projects ORDER BY created_at DESC,id")
                return "200 OK", [dict(row) for row in rows]
        if endpoint != ("POST", "/api/projects"):
            return "404 Not Found", {"error": "Unknown resource"}
        if env.get("CONTENT_TYPE", "").split(";")[0] != "application/json":
            return "415 Unsupported Media Type", {"error": "Expected JSON"}
        try:
            length = int(env.get("CONTENT_LENGTH") or 0)
            if not 0 < length <= 4096:
                return "413 Payload Too Large", {"error": "Expected 1 to 4096 bytes"}
            data = repository.strict_json(env["wsgi.input"].read(length).decode("utf-8"))
            if not isinstance(data, dict) or set(data) != {"name"} or not isinstance(data["name"], str):
                raise ValueError
            name = data["name"].strip()
            if not 1 <= len(name) <= 100 or not name.isprintable():
                raise ValueError
        except (ValueError, UnicodeError, RecursionError):
            return "422 Unprocessable Entity", {"error": "Enter a project name of 1 to 100 printable characters"}
        project = dict(id=str(uuid4()), name=name, created_at=datetime.now(timezone.utc).isoformat())
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("INSERT INTO projects VALUES (:id,:name,:created_at)", project)
        return "201 Created", project

    def application(env, start_response):
        try:
            status, payload = route(env)
        except sqlite3.Error:
            status, payload = "503 Service Unavailable", {"error": "Workspace storage unavailable"}
        html = isinstance(payload, bytes)
        body = payload if html else json.dumps(payload).encode()
        start_response(status, [("Content-Type", "text/html; charset=utf-8" if html else "application/json"),
                                ("Content-Length", str(len(body))), ("Cache-Control", "no-store"),
                                ("X-Content-Type-Options", "nosniff"), ("X-Frame-Options", "DENY"),
                                ("Referrer-Policy", "no-referrer")])
        return [body]
    return application


def configured_app():
    return workspace(os.environ.get("VALIDTRACE_DB", DEFAULT_DB))


if __name__ == "__main__":
    with make_server("127.0.0.1", int(os.environ.get("VALIDTRACE_PORT", 8765)), configured_app()) as server:
        server.serve_forever()

