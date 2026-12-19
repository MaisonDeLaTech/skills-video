"""Récepteur local : la page Flow (Chrome) envoie les médias ici, sans passer par les téléchargements Chrome
(évite le blocage « téléchargements multiples »).

python tools/serie_ia/receiver.py <dossier_cible> [--port 8765]
Dans la page : fetch(urlMedia).then(r=>r.blob()).then(b=>fetch('http://127.0.0.1:8765/save?name=s01.jpg',{method:'POST',body:b}))
"""
import argparse
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("--port", type=int, default=8765)
a = ap.parse_args()
OUT = Path(a.out)
OUT.mkdir(parents=True, exist_ok=True)


class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_POST(self):
        name = parse_qs(urlparse(self.path).query).get("name", ["x.bin"])[0]
        name = re.sub(r"[^\w.\-]", "_", name)
        data = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        (OUT / name).write_bytes(data)
        print("saved", name, len(data), flush=True)
        self.send_response(200)
        self._cors()
        self.end_headers()
        self.wfile.write(b"ok")


ThreadingHTTPServer(("127.0.0.1", a.port), H).serve_forever()
