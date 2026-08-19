import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes import rotear

resultados = []

# 1. Health check
s, h, b = rotear("GET", "/", {}, "")
resultados.append(("GET /", s, "online" in b))

# 2. Listar trilhas
s, h, b = rotear("GET", "/api/v1/trilhas", {"x-api-key": "dio-dev-key-001"}, "")
r = json.loads(b)
resultados.append(("GET /api/v1/trilhas", s, r.get("total", 0) == 30))

# 3. Plano de estudo Java
s, h, b = rotear("GET", "/api/v1/trilha?tech=Java", {"x-api-key": "dio-dev-key-001"}, "")
r = json.loads(b)
resultados.append(("GET /api/v1/trilha?tech=Java", s, "Java" in r.get("trilha", {}).get("tecnologia", "")))

# 4. Desafio Java Intermediario
s, h, b = rotear("GET", "/api/v1/desafio?tech=Java&nivel=Intermediario", {"x-api-key": "dio-dev-key-001"}, "")
r = json.loads(b)
resultados.append(("GET /api/v1/desafio", s, "titulo" in r.get("desafio", {})))

# 5. Certificado
body = json.dumps({"nome": "Hitalo Silva", "trilha": "Java"})
s, h, b = rotear("POST", "/api/v1/certificado", {"x-api-key": "dio-dev-key-001", "content-type": "application/json"}, body)
r = json.loads(b)
resultados.append(("POST /api/v1/certificado", s, r.get("certificado", {}).get("id", "").startswith("DIO-")))

# 6. Auth SSO token
body = json.dumps({"usuario": "hitalo", "senha": "123"})
s, h, b = rotear("POST", "/api/v1/auth/token", {}, body)
r = json.loads(b)
resultados.append(("POST /api/v1/auth/token", s, bool(r.get("token"))))

# 7. Sem auth deve retornar 401
s, h, b = rotear("GET", "/api/v1/trilhas", {}, "")
resultados.append(("GET /trilhas sem auth → 401", s, s == 401))

# 8. Rota inexistente → 404
s, h, b = rotear("GET", "/rota-que-nao-existe", {"x-api-key": "dio-dev-key-001"}, "")
resultados.append(("GET /rota-invalida → 404", s, s == 404))

print()
print("=" * 60)
print("  DIO Explorer — MCP Service — Smoke Tests")
print("=" * 60)
passou = 0
for nome, status, ok in resultados:
    icone = "✅" if ok else "❌"
    print(f"  {icone} {nome} (HTTP {status})")
    if ok:
        passou += 1

total = len(resultados)
cobert = round((passou / total) * 100, 1)
print("=" * 60)
print(f"  Passou  : {passou}/{total}")
print(f"  Cobertura: {cobert}%")
print(f"  {'✅ TODOS OS ENDPOINTS OK!' if passou == total else '⚠️  Alguns endpoints falharam'}")
print("=" * 60)
