"""
=============================================================
  DIO Explorer — MCP Service
  auth.py — Autenticação: API Key e SSO (JWT simulado)
=============================================================
"""

import hashlib
import hmac
import json
import base64
import time
from config import AUTH_MODE, VALID_API_KEYS, SSO_SECRET, SSO_ISSUER


# ── Helpers JWT simples (sem lib externa) ─────────────────

def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()

def _b64url_decode(s: str) -> bytes:
    padding = 4 - len(s) % 4
    return base64.urlsafe_b64decode(s + "=" * padding)

def gerar_token_sso(usuario: str, roles: list = None) -> str:
    """Gera um JWT simulado para SSO."""
    header  = _b64url_encode(json.dumps({"alg": "HS256", "typ": "JWT"}).encode())
    payload = _b64url_encode(json.dumps({
        "sub":    usuario,
        "iss":    SSO_ISSUER,
        "roles":  roles or ["user"],
        "iat":    int(time.time()),
        "exp":    int(time.time()) + 3600,  # 1 hora
    }).encode())
    msg       = f"{header}.{payload}".encode()
    signature = _b64url_encode(
        hmac.new(SSO_SECRET.encode(), msg, hashlib.sha256).digest()
    )
    return f"{header}.{payload}.{signature}"

def validar_token_sso(token: str) -> dict:
    """Valida o JWT simulado. Retorna payload ou lança ValueError."""
    try:
        parts = token.split(".")
        if len(parts) != 3:
            raise ValueError("Token malformado")
        header, payload, signature = parts
        msg = f"{header}.{payload}".encode()
        expected = _b64url_encode(
            hmac.new(SSO_SECRET.encode(), msg, hashlib.sha256).digest()
        )
        if not hmac.compare_digest(expected, signature):
            raise ValueError("Assinatura inválida")
        data = json.loads(_b64url_decode(payload))
        if data.get("exp", 0) < time.time():
            raise ValueError("Token expirado")
        return data
    except Exception as e:
        raise ValueError(f"Token inválido: {e}")


# ── Validação de API Key ───────────────────────────────────

def validar_api_key(key: str) -> bool:
    """Verifica se a API Key está na lista de chaves válidas."""
    return key in VALID_API_KEYS


# ── Middleware de autenticação ────────────────────────────

def autenticar_requisicao(headers: dict) -> dict:
    """
    Verifica autenticação conforme AUTH_MODE.
    Retorna dict com { "ok": bool, "usuario": str, "erro": str }
    """
    if AUTH_MODE == "none":
        return {"ok": True, "usuario": "anonimo", "erro": None}

    if AUTH_MODE == "apikey":
        key = headers.get("X-API-Key") or headers.get("x-api-key", "")
        if validar_api_key(key):
            return {"ok": True, "usuario": f"apikey:{key[:8]}...", "erro": None}
        return {"ok": False, "usuario": None, "erro": "API Key inválida ou ausente"}

    if AUTH_MODE == "sso":
        auth_header = headers.get("Authorization") or headers.get("authorization", "")
        if not auth_header.startswith("Bearer "):
            return {"ok": False, "usuario": None, "erro": "Header Authorization ausente ou malformado"}
        token = auth_header[7:]
        try:
            payload = validar_token_sso(token)
            return {"ok": True, "usuario": payload["sub"], "erro": None}
        except ValueError as e:
            return {"ok": False, "usuario": None, "erro": str(e)}

    return {"ok": False, "usuario": None, "erro": f"Modo de autenticação desconhecido: {AUTH_MODE}"}
