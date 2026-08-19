"""
=============================================================
  DIO Explorer — MCP Service
  server.py — Servidor HTTP principal (stdlib puro)
  
  Uso:
      python server.py
      python server.py --port 9000
      python server.py --auth sso

  Variáveis de ambiente:
      MCP_HOST        (default: 0.0.0.0)
      MCP_PORT        (default: 8080)
      MCP_AUTH_MODE   (default: apikey)  → none | apikey | sso
      MCP_API_KEYS    (default: dio-dev-key-001,dio-dev-key-002)
=============================================================
"""

import sys
import os
import json
import argparse
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config
from routes import rotear


# ── Request Handler ───────────────────────────────────────

class MCPHandler(BaseHTTPRequestHandler):

    def log_message(self, fmt, *args):
        """Log customizado com timestamp."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{ts}] {self.address_string()} → {fmt % args}")

    def _handle(self, method: str):
        # Lê body (para POST)
        length = int(self.headers.get("Content-Length", 0))
        body   = self.rfile.read(length).decode("utf-8") if length else ""

        # Headers como dict
        headers = {k.lower(): v for k, v in self.headers.items()}

        # Chama o roteador
        path_full = self.path
        status, resp_headers, resp_body = rotear(method, path_full, headers, body)

        # Escreve resposta
        self.send_response(status)
        for k, v in resp_headers.items():
            self.send_header(k, v)
        encoded = resp_body.encode("utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def do_GET(self):    self._handle("GET")
    def do_POST(self):   self._handle("POST")
    def do_PUT(self):    self._handle("PUT")
    def do_DELETE(self): self._handle("DELETE")
    def do_OPTIONS(self):
        """Responde CORS preflight."""
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin",  "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-API-Key, Authorization")
        self.end_headers()


# ── Startup Banner ────────────────────────────────────────

def _banner():
    print("""
╔══════════════════════════════════════════════════════╗
║         DIO Explorer — MCP Service  v1.0.0           ║
║         Digital Innovation One  🚀                    ║
╠══════════════════════════════════════════════════════╣
║  Endpoints disponíveis:                              ║
║                                                      ║
║  GET  /                     → health check           ║
║  GET  /api/v1/status        → status                 ║
║  GET  /api/v1/docs          → documentação           ║
║  GET  /api/v1/trilhas       → lista trilhas 🔒        ║
║  GET  /api/v1/trilha        → plano de estudo 🔒      ║
║  GET  /api/v1/desafio       → desafio de código 🔒    ║
║  POST /api/v1/certificado   → certificado 🔒          ║
║  POST /api/v1/auth/token    → gerar token SSO        ║
║                                                      ║
║  🔒 = requer autenticação                            ║
╚══════════════════════════════════════════════════════╝
""")


# ── Main ──────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="DIO Explorer MCP Service")
    parser.add_argument("--host",  default=config.HOST)
    parser.add_argument("--port",  type=int, default=config.PORT)
    parser.add_argument("--auth",  choices=["none","apikey","sso"], default=config.AUTH_MODE)
    args = parser.parse_args()

    # Aplica overrides de CLI
    config.HOST      = args.host
    config.PORT      = args.port
    config.AUTH_MODE = args.auth

    _banner()
    print(f"  🌐 Host      : http://{args.host}:{args.port}")
    print(f"  🔐 Auth Mode : {args.auth}")
    print(f"  📁 Data File : {config.TRILHAS_JSON}")
    print(f"\n  Pressione Ctrl+C para encerrar\n")

    server = HTTPServer((args.host, args.port), MCPHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n  ⛔ Servidor encerrado pelo usuário.\n")
        server.server_close()


if __name__ == "__main__":
    main()
