"""A local stand-in for the ImagineArt API, so the examples can be run without a key or credits."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class MockAPI:
    """`post` and `status` are queues of scripted (code, body) answers, used before the normal ones."""

    def __init__(self):
        self.post, self.status, self.requests = [], [], []
        mock = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def reply(self, code, body):
                raw = body if isinstance(body, bytes) else json.dumps(body).encode()
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                mock.requests.append(("POST", self.path, body, self.headers["Authorization"]))
                kind = self.path.split("/")[-2]
                if mock.post:
                    return self.reply(*mock.post.pop(0))
                self.reply(200, {"status": "success", "data": {"id": f"{kind}-1"}})

            def do_GET(self):
                mock.requests.append(("GET", self.path, None, self.headers.get("Authorization")))
                if self.path.startswith("/files/"):
                    return self.reply(200, b"fake-mp4")
                if mock.status:
                    return self.reply(*mock.status.pop(0))
                gen_id = self.path.split("/")[-2]
                kind = "images" if gen_id.startswith("image") else "videos"
                data = {"id": gen_id, "status": "completed", kind: [{"url": f"{mock.url}/files/{gen_id}"}]}
                self.reply(200, {"status": "success", "data": data})

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def posts(self):
        return [r for r in self.requests if r[0] == "POST"]

    def close(self):
        self.server.shutdown()
        self.server.server_close()
