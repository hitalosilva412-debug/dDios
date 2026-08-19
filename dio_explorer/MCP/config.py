"""
=============================================================
  DIO Explorer — MCP Service
  config.py — Configurações centrais do servidor
=============================================================
"""

import os

# ── Servidor ──────────────────────────────────────────────
HOST        = os.getenv("MCP_HOST", "0.0.0.0")
PORT        = int(os.getenv("MCP_PORT", 8080))
DEBUG       = os.getenv("MCP_DEBUG", "true").lower() == "true"
APP_NAME    = "DIO Explorer MCP Service"
VERSION     = "1.0.0"

# ── Autenticação ──────────────────────────────────────────
# Modo: "apikey" | "sso" | "none"
AUTH_MODE   = os.getenv("MCP_AUTH_MODE", "apikey")

# API Keys válidas (em produção use banco de dados ou vault)
VALID_API_KEYS = set(
    os.getenv("MCP_API_KEYS", "dio-dev-key-001,dio-dev-key-002").split(",")
)

# SSO — simulado (em produção integrar com OAuth2/OIDC)
SSO_SECRET  = os.getenv("MCP_SSO_SECRET", "dio-sso-super-secret-2026")
SSO_ISSUER  = os.getenv("MCP_SSO_ISSUER", "https://sso.dio.me")

# ── Caminhos de dados ─────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
DATA_DIR    = os.path.join(BASE_DIR, "..", "DATA")
CERTS_DIR   = os.path.join(BASE_DIR, "..", "docs", "certificados-emitidos")
TRILHAS_JSON = os.path.join(DATA_DIR, "trilhas.dio_json")

# ── CORS ──────────────────────────────────────────────────
CORS_ORIGINS = os.getenv("MCP_CORS_ORIGINS", "*")

# ── Rate Limiting ─────────────────────────────────────────
RATE_LIMIT_PER_MINUTE = int(os.getenv("MCP_RATE_LIMIT", 60))
