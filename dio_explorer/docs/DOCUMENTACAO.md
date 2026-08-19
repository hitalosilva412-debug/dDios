# 📘 DIO Explorer — Documentação Completa do Projeto

> **Versão:** 1.0.0 | **Autor:** Hitalo Silva | **Repositório:** https://github.com/hitalosilva412-debug/dDios

---

## 📋 Índice

1. [Visão Geral](#1-visão-geral)
2. [Estrutura do Projeto](#2-estrutura-do-projeto)
3. [Dados — trilhas.dio_json](#3-dados--trilhasdio_json)
4. [Slash Commands](#4-slash-commands)
   - [/trilha](#41-trilha)
   - [/desafio](#42-desafio)
   - [/certificado](#43-certificado)
5. [MCP Service — API REST](#5-mcp-service--api-rest)
   - [Autenticação](#51-autenticação)
   - [Endpoints](#52-endpoints)
   - [Exemplos de uso com curl](#53-exemplos-de-uso-com-curl)
6. [Testes Unitários](#6-testes-unitários)
7. [Configuração e Variáveis de Ambiente](#7-configuração-e-variáveis-de-ambiente)
8. [Dicas para Profissionais](#8-dicas-para-profissionais)
9. [Roadmap Futuro](#9-roadmap-futuro)
10. [Glossário](#10-glossário)

---

## 1. Visão Geral

O **DIO Explorer** é um projeto educacional fictício inspirado na plataforma [Digital Innovation One](https://www.dio.me/). Ele simula um ecossistema completo de trilhas de aprendizado, desafios de código e certificados — tudo acessível via:

- **Slash Commands** no chat do Bob (IA local)
- **API REST** via MCP Service (HTTP/SSO/API Key)
- **Arquivos locais** para offline

```
┌─────────────────────────────────────────────────┐
│                  DIO Explorer                   │
│                                                 │
│  /trilha ──────→ Plano de Estudo                │
│  /desafio ─────→ Desafio de Código              │
│  /certificado ─→ Certificado em Markdown        │
│                                                 │
│  MCP Service ──→ API REST (HTTP/SSO/API Key)    │
│  DATA ─────────→ 30 trilhas fictícias (JSON)    │
│  CRC ──────────→ Testes Unitários               │
└─────────────────────────────────────────────────┘
```

---

## 2. Estrutura do Projeto

```
dDios/
│
├── .bobignore                          → Arquivos ignorados pelo Bob
├── helloworld.md                       → Arquivo inicial do repo
│
└── dio_explorer/
    │
    ├── commands/                       → Slash commands do Bob (locais)
    │   ├── trilha.md                   → /trilha <tecnologia>
    │   ├── desafio.md                  → /desafio <tecnologia> <nivel>
    │   └── certificado.md              → /certificado <nome> <trilha>
    │
    ├── DATA/                           → Fonte de dados
    │   └── trilhas.dio_json            → 30 trilhas fictícias
    │
    ├── CRC/                            → Controle de Qualidade (QA)
    │   ├── test_commands.py            → 21 testes unitários (100% cobertura)
    │   └── resultado_testes.txt        → Log dos resultados dos testes
    │
    ├── docs/                           → Documentação e certificados
    │   ├── DOCUMENTACAO.md             → Este arquivo
    │   └── certificados-emitidos/      → Certificados gerados em Markdown
    │
    └── MCP/                            → MCP Service (API REST)
        ├── server.py                   → Servidor HTTP principal
        ├── routes.py                   → Roteador de endpoints
        ├── handlers.py                 → Lógica de negócio
        ├── auth.py                     → Autenticação API Key / SSO JWT
        ├── config.py                   → Configurações e variáveis
        ├── smoke_test.py               → Smoke tests dos endpoints
        ├── requirements.txt            → Dependências Python
        ├── .env.example                → Exemplo de variáveis de ambiente
        └── README.md                   → Documentação do MCP Service
```

---

## 3. Dados — trilhas.dio_json

**Localização:** `dio_explorer/DATA/trilhas.dio_json`

Contém **30 trilhas fictícias** com os seguintes campos:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | int | Identificador único da trilha |
| `nome` | string | Nome completo da trilha |
| `tecnologia` | string | Tecnologia principal |
| `nivel` | string | `Iniciante` / `Intermediário` / `Avançado` |
| `numero_de_modulos` | int | Quantidade de módulos |
| `xp_total` | int | XP total ao concluir |
| `badges_disponiveis` | array | Lista de badges desbloqueáveis |
| `promocoes_vitalicias` | bool | Se há acesso vitalício |
| `lives` | array | Lives disponíveis na trilha |

**Exemplo de entrada:**
```json
{
  "id": 1,
  "nome": "Fundamentos de Python para Data Science",
  "tecnologia": "Python",
  "nivel": "Iniciante",
  "numero_de_modulos": 8,
  "xp_total": 4500,
  "badges_disponiveis": ["Python Starter", "Data Explorer", "Code Beginner"],
  "promocoes_vitalicias": true,
  "lives": ["Live: Introdução ao Python", "Live: Python para Dados", "Live: Boas Práticas em Python"]
}
```

**Tecnologias disponíveis:**

| # | Tecnologia | Nível | Módulos | XP |
|---|-----------|-------|---------|-----|
| 1 | Python | Iniciante | 8 | 4.500 |
| 2 | JavaScript | Intermediário | 14 | 9.800 |
| 3 | Python / Scikit-Learn | Avançado | 12 | 11.200 |
| 4 | AWS | Intermediário | 10 | 8.700 |
| 5 | GitHub Actions / Docker | Intermediário | 9 | 7.600 |
| 6 | SQL / MongoDB | Iniciante | 7 | 4.200 |
| 7 | Flutter / Dart | Intermediário | 11 | 8.900 |
| 8 | Python / TensorFlow | Avançado | 15 | 13.500 |
| 9 | Java / Spring Boot | Intermediário | 13 | 10.200 |
| 10 | Linux / Kali Linux | Avançado | 16 | 14.800 |
| 11 | Python / Apache Spark | Avançado | 14 | 12.600 |
| 12 | React / TypeScript | Intermediário | 12 | 9.400 |
| 13 | Solidity / Ethereum | Avançado | 10 | 11.800 |
| 14 | Linux / Bash | Iniciante | 6 | 3.800 |
| 15 | Docker / Kubernetes | Avançado | 18 | 16.200 |
| 16 | Power BI / DAX | Iniciante | 8 | 5.100 |
| 17 | Unity / C# | Intermediário | 13 | 10.500 |
| 18 | Node.js / Express | Intermediário | 10 | 8.200 |
| 19 | Python / OpenCV | Avançado | 11 | 10.900 |
| 20 | Microsoft Azure | Iniciante | 9 | 6.300 |
| 21 | C# / .NET | Intermediário | 11 | 8.800 |
| 22 | Python / Pandas | Iniciante | 7 | 4.700 |
| 23 | Swift / SwiftUI | Intermediário | 12 | 9.600 |
| 24 | Terraform / AWS | Avançado | 13 | 12.100 |
| 25 | JavaScript / Cypress | Intermediário | 9 | 7.200 |
| 26 | Python / Hugging Face | Avançado | 14 | 13.900 |
| 27 | Python / FastAPI | Intermediário | 10 | 8.400 |
| 28 | AWS / IAM | Avançado | 11 | 10.600 |
| 29 | Scratch / Lógica | Iniciante | 5 | 2.800 |
| 30 | ChatGPT / LLMs | Intermediário | 10 | 8.000 |

---

## 4. Slash Commands

Os slash commands ficam em `.bob/commands/` e são executados diretamente no chat do Bob.

> ⚠️ São **locais ao projeto** — só funcionam com este workspace ativo no Bob.

---

### 4.1 `/trilha`

**Arquivo:** `.bob/commands/trilha.md`

**Descrição:** Recebe o nome de uma tecnologia e retorna um plano de estudo completo com cronograma semanal, objetivos por fase e lives recomendadas.

**Sintaxe:**
```
/trilha <tecnologia>
```

**Exemplos:**
```
/trilha Python
/trilha Java
/trilha AWS
/trilha React
/trilha Docker
```

**O que retorna:**
- 📋 Nome, nível, módulos, XP e badges da trilha
- 🗓️ Cronograma semanal com carga horária por módulo
- 🎯 Objetivos divididos em 3 fases
- 📺 Lives recomendadas
- 💡 Dicas de estudo

**Dica profissional:**
> Use `/trilha` como primeiro passo ao iniciar um projeto ou ao orientar um aluno. A busca é **parcial e case-insensitive**: `/trilha python` e `/trilha PYTHON` retornam o mesmo resultado.

---

### 4.2 `/desafio`

**Arquivo:** `.bob/commands/desafio.md`

**Descrição:** Gera um desafio de código aleatório baseado na tecnologia e nível escolhidos.

**Sintaxe:**
```
/desafio <tecnologia> <nivel>
```

**Exemplos:**
```
/desafio Python Iniciante
/desafio JavaScript Intermediário
/desafio Java Avançado
/desafio Docker Intermediário
```

**Níveis disponíveis:**

| Nível | Tipo de desafio | Tempo estimado | XP |
|-------|----------------|----------------|----|
| Iniciante | Loops, condicionais, strings | 20–30 min | ~300 XP |
| Intermediário | POO, APIs, estruturas de dados | 1h | ~700 XP |
| Avançado | Grafos, DP, arquitetura, otimização | 2h | ~1400 XP |

**O que retorna:**
- 🎯 Título e enunciado do desafio
- 📥 Formato de entrada e saída
- 🧪 3 casos de teste (básico, intermediário, edge case)
- 💡 3 dicas progressivas
- 📊 Critérios de avaliação
- ✅ Solução comentada

**Dica profissional:**
> Se não informar o nível, o padrão é **Intermediário**. Use `/desafio` após `/trilha` para reforçar o aprendizado de cada módulo com prática.

---

### 4.3 `/certificado`

**Arquivo:** `.bob/commands/certificado.md`

**Descrição:** Gera um certificado fictício em Markdown com nome do usuário e trilha concluída.

**Sintaxe:**
```
/certificado <nome_do_usuario> <nome_da_trilha>
```

**Exemplos:**
```
/certificado Hitalo "Python para Data Science"
/certificado "Maria Silva" "Cloud Computing com AWS"
/certificado João Java
```

**O que retorna:**
- 🏆 Certificado completo em Markdown com logo DIO em ASCII
- 📊 Tabela com detalhes da trilha (XP, badges, módulos, data)
- 📺 Lista de lives assistidas
- 🔒 ID único de verificação
- 💾 Arquivo salvo em `docs/certificados-emitidos/`

**Dica profissional:**
> Os certificados são salvos automaticamente em `docs/certificados-emitidos/` com o formato `certificado-<nome>-<data>.md`. Ideal para portfólio ou apresentação.

---

## 5. MCP Service — API REST

**Localização:** `dio_explorer/MCP/`

Servidor HTTP puro em Python (sem frameworks externos) que expõe todos os comandos do DIO Explorer via API REST.

### 5.1 Autenticação

O serviço suporta **3 modos de autenticação** configuráveis:

#### Modo `apikey` (padrão)
```bash
# Header obrigatório em todas as rotas protegidas:
X-API-Key: dio-dev-key-001

# Chaves de teste disponíveis:
# dio-dev-key-001
# dio-dev-key-002
```

#### Modo `sso` (JWT Bearer)
```bash
# 1. Gere um token:
curl -X POST http://localhost:8080/api/v1/auth/token \
  -H "Content-Type: application/json" \
  -d '{"usuario": "hitalo", "senha": "qualquer"}'

# Resposta:
# { "token": "eyJ...", "tipo": "Bearer", "expira_em": "3600s" }

# 2. Use o token:
curl -H "Authorization: Bearer eyJ..." http://localhost:8080/api/v1/trilhas
```

#### Modo `none` (desenvolvimento)
```bash
# Sem autenticação — apenas para dev local
python server.py --auth none
```

---

### 5.2 Endpoints

| Método | Rota | Auth | Descrição |
|--------|------|------|-----------|
| GET | `/` | ❌ | Health check |
| GET | `/api/v1/status` | ❌ | Status e versão |
| GET | `/api/v1/docs` | ❌ | Documentação JSON dos endpoints |
| GET | `/api/v1/trilhas` | ✅ | Lista todas as 30 trilhas |
| GET | `/api/v1/trilha?tech=X` | ✅ | Plano de estudo da trilha |
| GET | `/api/v1/desafio?tech=X&nivel=Y` | ✅ | Desafio de código |
| POST | `/api/v1/certificado` | ✅ | Gera e salva certificado |
| POST | `/api/v1/auth/token` | ❌ | Gera token SSO |

**Códigos de resposta:**

| Código | Significado |
|--------|-------------|
| 200 | Sucesso |
| 201 | Criado (certificado gerado) |
| 400 | Parâmetro inválido ou ausente |
| 401 | Não autenticado |
| 404 | Trilha ou rota não encontrada |

---

### 5.3 Exemplos de uso com curl

**Health Check:**
```bash
curl http://localhost:8080/
```

**Listar trilhas:**
```bash
curl -H "X-API-Key: dio-dev-key-001" \
  http://localhost:8080/api/v1/trilhas
```

**Plano de estudo — Python:**
```bash
curl -H "X-API-Key: dio-dev-key-001" \
  "http://localhost:8080/api/v1/trilha?tech=Python"
```

**Desafio Java Avançado:**
```bash
curl -H "X-API-Key: dio-dev-key-001" \
  "http://localhost:8080/api/v1/desafio?tech=Java&nivel=Avançado"
```

**Gerar certificado:**
```bash
curl -X POST http://localhost:8080/api/v1/certificado \
  -H "X-API-Key: dio-dev-key-001" \
  -H "Content-Type: application/json" \
  -d '{"nome": "Hitalo Silva", "trilha": "Java"}'
```

**Iniciar o servidor:**
```bash
cd dio_explorer/MCP

# Padrão (porta 8080, auth: apikey)
python server.py

# Porta customizada
python server.py --port 9000

# Sem autenticação
python server.py --auth none

# SSO
python server.py --auth sso
```

---

## 6. Testes Unitários

**Localização:** `dio_explorer/CRC/test_commands.py`
**Resultado:** `dio_explorer/CRC/resultado_testes.txt`

### Suíte de testes

| Classe | Testes | O que valida |
|--------|--------|-------------|
| `TestCarregarTrilhas` | 3 | JSON carrega, tem 30 trilhas, campos obrigatórios |
| `TestCmdTrilha` | 7 | Java/Python encontrados, busca case-insensitive, not found, sugestões, plano gerado |
| `TestCmdDesafio` | 5 | Java intermediário, XP > 0, nível inválido, padrão intermediário, enunciado |
| `TestCmdCertificado` | 6 | Emissão, nome/trilha no conteúdo, ID DIO-, arquivo criado, not found |
| **Total** | **21** | **100% aprovação** |

**Como executar os testes:**
```bash
cd dio_explorer/CRC
python test_commands.py

# Resultado gravado automaticamente em:
# dio_explorer/CRC/resultado_testes.txt
```

**Meta de cobertura:** 70% (atingida: **100%**)

---

### Smoke Tests do MCP Service

**Localização:** `dio_explorer/MCP/smoke_test.py`

```bash
cd dio_explorer/MCP
python smoke_test.py
```

| Teste | Status esperado |
|-------|----------------|
| GET / | 200 |
| GET /api/v1/trilhas (com auth) | 200 |
| GET /api/v1/trilha?tech=Java | 200 |
| GET /api/v1/desafio | 200 |
| POST /api/v1/certificado | 201 |
| POST /api/v1/auth/token | 200 |
| GET /trilhas sem auth | 401 |
| GET /rota-invalida | 404 |

---

## 7. Configuração e Variáveis de Ambiente

Copie o arquivo `.env.example` para `.env`:
```bash
cp dio_explorer/MCP/.env.example dio_explorer/MCP/.env
```

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `MCP_HOST` | `0.0.0.0` | Host do servidor |
| `MCP_PORT` | `8080` | Porta do servidor |
| `MCP_DEBUG` | `true` | Modo debug |
| `MCP_AUTH_MODE` | `apikey` | Modo de auth: `none` / `apikey` / `sso` |
| `MCP_API_KEYS` | `dio-dev-key-001,dio-dev-key-002` | Chaves válidas (vírgula) |
| `MCP_SSO_SECRET` | `dio-sso-super-secret-2026` | Secret JWT |
| `MCP_SSO_ISSUER` | `https://sso.dio.me` | Issuer JWT |
| `MCP_CORS_ORIGINS` | `*` | Origens CORS permitidas |
| `MCP_RATE_LIMIT` | `60` | Requests/minuto por IP |

### .bobignore
O arquivo `.bobignore` na raiz garante que o Bob ignore:
```
node_modules/     → dependências JS
.env / .env.*     → credenciais
data_cache/       → cache temporário
progresso/        → dados de progresso
docs/certificados-emitidos/ → certificados gerados
*.tmp             → arquivos temporários
*.log             → logs
```

---

## 8. Dicas para Profissionais

### 🔧 Extensão dos dados
Para adicionar novas trilhas, edite `DATA/trilhas.dio_json` seguindo o schema existente. O MCP Service e os slash commands usam busca dinâmica — nenhum código precisa ser alterado.

### 🔐 Segurança em produção
- Substitua `MCP_SSO_SECRET` por uma chave aleatória forte (mínimo 32 chars)
- Use `MCP_AUTH_MODE=sso` em produção
- Nunca comite o arquivo `.env` (já está no `.bobignore`)
- Em produção, substitua `VALID_API_KEYS` por um banco de dados ou vault (AWS Secrets Manager, HashiCorp Vault)

### 🚀 Deploy em cloud
```bash
# Railway / Render / Heroku
MCP_HOST=0.0.0.0
MCP_PORT=$PORT   # variável injetada pelo provider

# Docker (futuro)
docker build -t dio-explorer-mcp .
docker run -p 8080:8080 --env-file .env dio-explorer-mcp
```

### 🧪 Boas práticas de teste
- Execute os testes unitários antes de cada `git push`
- Use `smoke_test.py` para validar o servidor após deploy
- Adicione novos testes ao `test_commands.py` para cada nova funcionalidade

### 📡 Integração com frontends
O MCP Service responde JSON com CORS habilitado (`*`). Pode ser consumido diretamente por:
- React / Vue / Angular
- Postman / Insomnia
- Aplicativos mobile (Flutter, React Native)
- Outros microserviços

### 💡 Workflow recomendado para novos alunos
```
1. /trilha <tecnologia>     → Entenda o plano completo
2. /desafio <tech> Iniciante → Pratique os fundamentos
3. /desafio <tech> Intermediário → Avance
4. /certificado <nome> <trilha> → Celebre a conquista
```

---

## 9. Roadmap Futuro

- [ ] **Banco de dados** — Substituir JSON por SQLite ou PostgreSQL
- [ ] **Dashboard web** — Interface visual para as trilhas
- [ ] **Progresso do aluno** — Salvar módulos concluídos por usuário
- [ ] **Notificações** — Email ao emitir certificado
- [ ] **Docker** — Containerizar o MCP Service
- [ ] **CI/CD** — GitHub Actions para rodar testes automaticamente
- [ ] **OAuth2 real** — Integrar com Google, GitHub ou Keycloak
- [ ] **Rate limiting** — Por IP e por usuário
- [ ] **Novos comandos** — `/ranking`, `/badge`, `/progresso`
- [ ] **Deploy cloud** — Railway, Render ou AWS EC2

---

## 10. Glossário

| Termo | Significado |
|-------|------------|
| **DIO** | Digital Innovation One — plataforma educacional |
| **MCP** | Model Context Protocol / serviço de API local |
| **Slash Command** | Comando iniciado com `/` no chat do Bob |
| **SSO** | Single Sign-On — autenticação centralizada |
| **JWT** | JSON Web Token — token de autenticação stateless |
| **API Key** | Chave de acesso à API |
| **XP** | Experience Points — pontos de experiência |
| **Badge** | Emblema/conquista desbloqueada ao completar etapas |
| **CRC** | Controle e Revisão de Código (pasta de testes) |
| **Smoke Test** | Teste rápido para verificar se o sistema está no ar |
| **.bobignore** | Arquivo que instrui o Bob a ignorar certos arquivos |

---

> 📌 **Última atualização:** 2026 | **Projeto:** DIO Explorer v1.0.0
>
> 🌐 Inspirado em [https://www.dio.me](https://www.dio.me) — _Projeto fictício educacional_
