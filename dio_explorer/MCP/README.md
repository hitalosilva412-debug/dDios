# 🚀 DIO Explorer — MCP Service

Serviço HTTP local para expor os slash commands do **DIO Explorer** via API REST.
Pode ser acessado por HTTP, integrado com SSO (JWT) ou protegido por API Key.

---

## 📁 Estrutura

```
MCP/
├── server.py          → Servidor HTTP principal (stdlib puro, sem dependências)
├── routes.py          → Roteador central de todos os endpoints
├── handlers.py        → Lógica de negócio: /trilha, /desafio, /certificado
├── auth.py            → Autenticação: API Key e SSO JWT simulado
├── config.py          → Configurações centrais (env vars)
├── requirements.txt   → Dependências opcionais
├── .env.example       → Exemplo de variáveis de ambiente
└── README.md          → Este arquivo
```

---

## ▶️ Como iniciar o servidor

```bash
# Modo padrão (porta 8080, auth: apikey)
python server.py

# Porta customizada
python server.py --port 9000

# Modo sem autenticação (desenvolvimento)
python server.py --auth none

# Modo SSO (JWT)
python server.py --auth sso
```

---

## 🔐 Autenticação

### Modo `apikey` (padrão)
Envie o header `X-API-Key` em todas as requisições protegidas:

```bash
curl -H "X-API-Key: dio-dev-key-001" http://localhost:8080/api/v1/trilhas
```

Chaves de teste disponíveis: `dio-dev-key-001` | `dio-dev-key-002`

---

### Modo `sso` (JWT Bearer)

**1. Gere um token:**
```bash
curl -X POST http://localhost:8080/api/v1/auth/token \
  -H "Content-Type: application/json" \
  -d '{"usuario": "hitalo", "senha": "qualquer"}'
```

**2. Use o token:**
```bash
curl -H "Authorization: Bearer <token>" http://localhost:8080/api/v1/trilhas
```

---

## 📡 Endpoints

| Método | Rota | Auth | Descrição |
|--------|------|------|-----------|
| GET | `/` | ❌ | Health check |
| GET | `/api/v1/status` | ❌ | Status do serviço |
| GET | `/api/v1/docs` | ❌ | Documentação JSON |
| GET | `/api/v1/trilhas` | ✅ | Lista todas as trilhas |
| GET | `/api/v1/trilha?tech=Python` | ✅ | Plano de estudo |
| GET | `/api/v1/desafio?tech=Java&nivel=Avançado` | ✅ | Desafio de código |
| POST | `/api/v1/certificado` | ✅ | Gera certificado |
| POST | `/api/v1/auth/token` | ❌ | Gera token SSO |

---

## 🧪 Exemplos de uso

### `/trilha`
```bash
curl -H "X-API-Key: dio-dev-key-001" \
  "http://localhost:8080/api/v1/trilha?tech=Python"
```

### `/desafio`
```bash
curl -H "X-API-Key: dio-dev-key-001" \
  "http://localhost:8080/api/v1/desafio?tech=Java&nivel=Intermediário"
```

### `/certificado`
```bash
curl -X POST http://localhost:8080/api/v1/certificado \
  -H "X-API-Key: dio-dev-key-001" \
  -H "Content-Type: application/json" \
  -d '{"nome": "Hitalo Silva", "trilha": "Java"}'
```

---

## ⚙️ Variáveis de Ambiente

Copie `.env.example` para `.env` e ajuste:

```bash
cp .env.example .env
```

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `MCP_HOST` | `0.0.0.0` | Host do servidor |
| `MCP_PORT` | `8080` | Porta do servidor |
| `MCP_AUTH_MODE` | `apikey` | Modo de auth: none/apikey/sso |
| `MCP_API_KEYS` | `dio-dev-key-001,...` | Chaves válidas (separadas por vírgula) |
| `MCP_SSO_SECRET` | `dio-sso-...` | Secret para assinar tokens JWT |
| `MCP_RATE_LIMIT` | `60` | Requisições por minuto |

---

## 🌐 Integração futura

- [ ] Deploy em servidor cloud (AWS EC2, Railway, Render)
- [ ] Integração com OAuth2/OIDC real (Keycloak, Auth0)
- [ ] Banco de dados para persistir certificados
- [ ] Rate limiting por usuário
- [ ] Dashboard de monitoramento

---

> 🎓 Projeto fictício educacional — **DIO Explorer** | https://www.dio.me
