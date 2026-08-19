# 🚀 DIO Explorer

> Ecossistema educacional fictício inspirado na [Digital Innovation One](https://www.dio.me/) com slash commands, API REST e gerador de certificados.

---

## ⚡ Início Rápido

```bash
# Clone o repositório
git clone https://github.com/hitalosilva412-debug/dDios.git
cd dDios

# Inicie o MCP Service
cd dio_explorer/MCP
python server.py
```

---

## 🎯 Slash Commands (no chat do Bob)

| Comando | Exemplo | O que faz |
|---------|---------|-----------|
| `/trilha` | `/trilha Python` | Plano de estudo completo |
| `/desafio` | `/desafio Java Avançado` | Desafio de código |
| `/certificado` | `/certificado Hitalo Java` | Certificado em Markdown |

---

## 📡 API REST (MCP Service)

```bash
# Health check
curl http://localhost:8080/

# Plano de estudo
curl -H "X-API-Key: dio-dev-key-001" \
  "http://localhost:8080/api/v1/trilha?tech=Python"

# Desafio de código
curl -H "X-API-Key: dio-dev-key-001" \
  "http://localhost:8080/api/v1/desafio?tech=Java&nivel=Avançado"

# Gerar certificado
curl -X POST http://localhost:8080/api/v1/certificado \
  -H "X-API-Key: dio-dev-key-001" \
  -H "Content-Type: application/json" \
  -d '{"nome": "Hitalo Silva", "trilha": "Java"}'
```

---

## 📁 Estrutura

```
dDios/
├── .bobignore
├── README.md
└── dio_explorer/
    ├── commands/        → /trilha  /desafio  /certificado
    ├── DATA/            → trilhas.dio_json (30 trilhas)
    ├── CRC/             → testes unitários (21 testes, 100%)
    ├── docs/            → DOCUMENTACAO.md + certificados
    └── MCP/             → API REST (HTTP/SSO/APIKey)
```

---

## 📖 Documentação Completa

👉 [`dio_explorer/docs/DOCUMENTACAO.md`](dio_explorer/docs/DOCUMENTACAO.md)

---

> 🎓 Projeto fictício educacional — **DIO Explorer v1.0.0**
