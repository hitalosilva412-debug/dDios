"""
=============================================================
  DIO Explorer — MCP Service
  routes.py — Definição de todas as rotas da API
=============================================================

  GET  /                        → health check
  GET  /api/v1/status           → status do serviço
  GET  /api/v1/trilhas          → lista todas as trilhas
  GET  /api/v1/trilha?tech=X    → plano de estudo
  GET  /api/v1/desafio?tech=X&nivel=Y → desafio de código
  POST /api/v1/certificado      → gera certificado
  POST /api/v1/auth/token       → gera token SSO
  GET  /api/v1/docs             → documentação dos endpoints

=============================================================
"""

import json
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from urllib.parse import urlparse, parse_qs
from config import VERSION, APP_NAME
from auth import autenticar_requisicao, gerar_token_sso
from handlers import handle_trilha, handle_desafio, handle_certificado


def _json_response(data: dict, status: int = 200) -> tuple:
    """Retorna (status, headers, body) padronizados."""
    body = json.dumps(data, ensure_ascii=False, indent=2)
    headers = {
        "Content-Type":                "application/json; charset=utf-8",
        "Access-Control-Allow-Origin": "*",
        "X-Powered-By":                f"{APP_NAME} v{VERSION}",
    }
    return status, headers, body


def _exige_auth(headers: dict):
    """Retorna None se ok, ou tuple de erro se falhar."""
    auth = autenticar_requisicao(headers)
    if not auth["ok"]:
        return _json_response({"erro": auth["erro"], "dica": "Informe X-API-Key ou Bearer token"}, 401)
    return None


def rotear(method: str, path: str, headers: dict, body: str) -> tuple:
    """
    Roteador central.
    Recebe method, path completo (com query string), headers e body.
    Retorna (status_code, headers_dict, body_str).
    """
    parsed   = urlparse(path)
    rota     = parsed.path.rstrip("/")
    params   = parse_qs(parsed.query)

    def p(key): return params.get(key, [None])[0]

    # ── Health Check ─────────────────────────────────────
    if rota in ("", "/"):
        return _json_response({
            "servico": APP_NAME,
            "versao":  VERSION,
            "status":  "online 🟢",
            "docs":    "/api/v1/docs",
        })

    # ── Status ───────────────────────────────────────────
    if rota == "/api/v1/status":
        return _json_response({
            "status":  "online",
            "versao":  VERSION,
            "uptime":  "disponível",
            "endpoints": ["/api/v1/trilhas", "/api/v1/trilha",
                          "/api/v1/desafio", "/api/v1/certificado"],
        })

    # ── Documentação ─────────────────────────────────────
    if rota == "/api/v1/docs":
        return _json_response({
            "endpoints": [
                {"method": "GET",  "path": "/",                    "auth": False, "desc": "Health check"},
                {"method": "GET",  "path": "/api/v1/status",       "auth": False, "desc": "Status do serviço"},
                {"method": "GET",  "path": "/api/v1/trilhas",      "auth": True,  "desc": "Lista todas as trilhas"},
                {"method": "GET",  "path": "/api/v1/trilha",       "auth": True,  "desc": "Plano de estudo. Param: ?tech=Python"},
                {"method": "GET",  "path": "/api/v1/desafio",      "auth": True,  "desc": "Desafio de código. Params: ?tech=Java&nivel=Avançado"},
                {"method": "POST", "path": "/api/v1/certificado",  "auth": True,  "desc": "Gera certificado. Body JSON: {nome, trilha}"},
                {"method": "POST", "path": "/api/v1/auth/token",   "auth": False, "desc": "Gera token SSO. Body JSON: {usuario, senha}"},
            ],
            "autenticacao": {
                "apikey": "Header: X-API-Key: <sua-chave>",
                "sso":    "Header: Authorization: Bearer <token>",
                "chaves_teste": ["dio-dev-key-001", "dio-dev-key-002"],
            },
        })

    # ── Auth SSO: gerar token ────────────────────────────
    if rota == "/api/v1/auth/token" and method == "POST":
        try:
            data = json.loads(body or "{}")
        except json.JSONDecodeError:
            return _json_response({"erro": "Body JSON inválido"}, 400)
        usuario = data.get("usuario", "")
        senha   = data.get("senha", "")
        if not usuario:
            return _json_response({"erro": "Campo 'usuario' obrigatório"}, 400)
        # Em produção: validar senha no banco
        token = gerar_token_sso(usuario, roles=["user"])
        return _json_response({"token": token, "tipo": "Bearer", "expira_em": "3600s"}, 200)

    # ── Rotas protegidas ─────────────────────────────────
    erro_auth = _exige_auth(headers)
    if erro_auth:
        return erro_auth

    # GET /api/v1/trilhas — lista todas
    if rota == "/api/v1/trilhas" and method == "GET":
        import json as _j
        from config import TRILHAS_JSON
        with open(TRILHAS_JSON, encoding="utf-8-sig") as f:
            trilhas = _j.load(f)["trilhas"]
        resumo = [{"id": t["id"], "nome": t["nome"], "tecnologia": t["tecnologia"],
                   "nivel": t["nivel"], "xp": t["xp_total"]} for t in trilhas]
        return _json_response({"total": len(resumo), "trilhas": resumo})

    # GET /api/v1/trilha?tech=X
    if rota == "/api/v1/trilha" and method == "GET":
        tech = p("tech")
        resultado = handle_trilha(tech or "")
        return _json_response(resultado, resultado["status"])

    # GET /api/v1/desafio?tech=X&nivel=Y
    if rota == "/api/v1/desafio" and method == "GET":
        tech  = p("tech")
        nivel = p("nivel") or "Intermediário"
        resultado = handle_desafio(tech or "", nivel)
        return _json_response(resultado, resultado["status"])

    # POST /api/v1/certificado  body: {"nome": "...", "trilha": "..."}
    if rota == "/api/v1/certificado" and method == "POST":
        try:
            data = json.loads(body or "{}")
        except json.JSONDecodeError:
            return _json_response({"erro": "Body JSON inválido"}, 400)
        resultado = handle_certificado(
            data.get("nome", ""),
            data.get("trilha", ""),
        )
        return _json_response(resultado, resultado["status"])

    # ── 404 ──────────────────────────────────────────────
    return _json_response({"erro": f"Rota '{rota}' não encontrada", "docs": "/api/v1/docs"}, 404)
