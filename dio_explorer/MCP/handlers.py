"""
=============================================================
  DIO Explorer — MCP Service
  handlers.py — Lógica dos endpoints /trilha /desafio /certificado
=============================================================
"""

import json
import os
import random
from datetime import datetime
from config import TRILHAS_JSON, CERTS_DIR


# ── Helpers ───────────────────────────────────────────────

def _carregar_trilhas() -> list:
    with open(TRILHAS_JSON, encoding="utf-8-sig") as f:
        return json.load(f)["trilhas"]

def _buscar_trilha(tecnologia: str) -> dict | None:
    for t in _carregar_trilhas():
        if tecnologia.lower() in t["tecnologia"].lower() or \
           tecnologia.lower() in t["nome"].lower():
            return t
    return None


# ── Handler: /trilha ──────────────────────────────────────

def handle_trilha(tecnologia: str) -> dict:
    """Retorna plano de estudo da trilha solicitada."""
    if not tecnologia:
        return {"status": 400, "erro": "Parâmetro 'tecnologia' é obrigatório"}

    trilha = _buscar_trilha(tecnologia)
    if not trilha:
        todas = [t["tecnologia"] for t in _carregar_trilhas()]
        return {
            "status": 404,
            "erro": f"Trilha '{tecnologia}' não encontrada",
            "sugestoes": todas,
        }

    modulos = []
    semana, carga = 1, 0
    for i in range(1, trilha["numero_de_modulos"] + 1):
        h = random.randint(3, 6)
        carga += h
        if i > 2 and i % 2 == 1:
            semana += 1
        modulos.append({
            "semana": semana,
            "modulo": i,
            "titulo": f"Módulo {i} — {trilha['tecnologia'].split('/')[0].strip()} na Prática Pt.{i}",
            "carga_horaria": f"{h}h",
        })

    return {
        "status": 200,
        "trilha": {
            "id":              trilha["id"],
            "nome":            trilha["nome"],
            "tecnologia":      trilha["tecnologia"],
            "nivel":           trilha["nivel"],
            "modulos":         trilha["numero_de_modulos"],
            "xp_total":        trilha["xp_total"],
            "badges":          trilha["badges_disponiveis"],
            "lives":           trilha["lives"],
            "promocao_vitalicia": trilha["promocoes_vitalicias"],
        },
        "cronograma": modulos,
        "carga_total": f"{carga}h",
    }


# ── Handler: /desafio ─────────────────────────────────────

_DESAFIOS = {
    "iniciante":    [
        "Crie uma função que inverte uma string sem usar slice reverso.",
        "Dado um array de números, retorne apenas os pares.",
        "Implemente um contador de palavras em uma frase.",
    ],
    "intermediário": [
        "Implemente uma pilha (Stack) com push, pop e peek usando POO.",
        "Crie uma API simples com dois endpoints GET e POST.",
        "Implemente o algoritmo de busca binária.",
    ],
    "avançado": [
        "Implemente o algoritmo de Dijkstra para menor caminho.",
        "Crie um sistema de cache LRU com capacidade configurável.",
        "Implemente um rate limiter token-bucket thread-safe.",
    ],
}

def handle_desafio(tecnologia: str, nivel: str = "Intermediário") -> dict:
    """Gera um desafio aleatório de código."""
    if not tecnologia:
        return {"status": 400, "erro": "Parâmetro 'tecnologia' é obrigatório"}

    nivel_key = nivel.lower().replace("á", "a").replace("é", "e").replace("ó", "o")
    # normaliza
    mapa = {"iniciante": "Iniciante", "intermediario": "Intermediário", "avancado": "Avançado"}
    nivel_norm = mapa.get(nivel_key, "Intermediário")
    banco = _DESAFIOS.get(nivel_norm.lower().replace("á","a").replace("é","e").replace("ó","o"), _DESAFIOS["intermediário"])
    enunciado = random.choice(banco)
    xp_map = {"Iniciante": 300, "Intermediário": 700, "Avançado": 1400}

    return {
        "status": 200,
        "desafio": {
            "tecnologia":   tecnologia,
            "nivel":        nivel_norm,
            "titulo":       f"Desafio {tecnologia} — {nivel_norm}",
            "enunciado":    enunciado,
            "xp":           xp_map.get(nivel_norm, 700),
            "tempo_estimado": {"Iniciante": "30min", "Intermediário": "1h", "Avançado": "2h"}.get(nivel_norm, "1h"),
            "dicas": [
                "Leia o enunciado com calma antes de codificar.",
                "Comece pelo caso mais simples (happy path).",
                "Trate os edge cases por último.",
            ],
        },
    }


# ── Handler: /certificado ─────────────────────────────────

def handle_certificado(nome_usuario: str, nome_trilha: str) -> dict:
    """Gera e salva certificado fictício em Markdown."""
    if not nome_usuario or not nome_trilha:
        return {"status": 400, "erro": "Parâmetros 'nome_usuario' e 'nome_trilha' são obrigatórios"}

    trilha = _buscar_trilha(nome_trilha)
    if not trilha:
        return {"status": 404, "erro": f"Trilha '{nome_trilha}' não encontrada"}

    cert_id   = f"DIO-2026-{abs(hash(nome_usuario + nome_trilha)) % 99999999:08d}"
    data_hoje = datetime.now().strftime("%d/%m/%Y")
    slug      = nome_usuario.lower().replace(" ", "-")
    data_slug = datetime.now().strftime("%Y%m%d")

    conteudo = f"""# 🏆 CERTIFICADO DE CONCLUSÃO — DIO Explorer

---

## 📜 Certificamos que

# ✨ {nome_usuario.upper()} ✨

**concluiu com êxito a trilha:**

## 🎓 {trilha['nome']}

| Campo | Detalhes |
|-------|----------|
| 🔧 Tecnologia | {trilha['tecnologia']} |
| 📊 Nível | {trilha['nivel']} |
| 📦 Módulos | {trilha['numero_de_modulos']}/{trilha['numero_de_modulos']} ✅ |
| ⭐ XP | {trilha['xp_total']} XP |
| 🏅 Badges | {' • '.join(trilha['badges_disponiveis'])} |
| 📅 Conclusão | {data_hoje} |
| 🆔 ID | {cert_id} |

### 📺 Lives Assistidas
{"".join(f"  ✅ {l}{chr(10)}" for l in trilha['lives'])}

---
> 🔒 Verificação: https://www.dio.me/certificate/{cert_id}
> 🌐 https://www.dio.me

_Gerado pelo DIO Explorer MCP Service — Certificado Fictício_
"""
    os.makedirs(CERTS_DIR, exist_ok=True)
    filepath = os.path.join(CERTS_DIR, f"certificado-{slug}-{data_slug}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(conteudo)

    return {
        "status": 201,
        "certificado": {
            "id":       cert_id,
            "usuario":  nome_usuario,
            "trilha":   trilha["nome"],
            "xp":       trilha["xp_total"],
            "badges":   trilha["badges_disponiveis"],
            "data":     data_hoje,
            "arquivo":  filepath,
            "verificacao": f"https://www.dio.me/certificate/{cert_id}",
        },
    }
