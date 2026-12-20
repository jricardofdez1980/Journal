#!/usr/bin/env python3
"""Servidor local para Journal — habilita PWA y beforeinstallprompt."""
import http.server
import json
import os
import sys
import webbrowser
import threading

PORT = 8765
DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

    def do_PUT(self):
        """Soporte para PUT: escribe journal_db.json cuando la app guarda."""
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        target = os.path.join(DIR, os.path.basename(self.path))
        with open(target, "wb") as f:
            f.write(body)
        self.send_response(201)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, format, *args):
        pass  # silenciar logs

def run_server():
    os.chdir(DIR)
    srv = http.server.HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"📖 Journal servido en http://127.0.0.1:{PORT}/Journal_v4.30.htm")
    print(f"   Presiona Ctrl+C para detener\n")
    srv.serve_forever()

if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()
    webbrowser.open(f"http://127.0.0.1:{PORT}/Journal_v4.30.htm")
    print("Esperando conexiones...")
    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nServidor detenido.")
        sys.exit(0)
