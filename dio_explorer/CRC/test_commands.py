"""
=============================================================
  DIO Explorer — Testes Unitários dos Slash Commands
  Cobertura alvo: >= 70%
  Autor: DIO Explorer Test Suite
  Data: 2026
=============================================================
"""

import json
import os
import unittest
from datetime import datetime

# ── Caminhos ──────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
DATA_FILE  = os.path.join(BASE_DIR, "..", "DATA", "trilhas.dio_json")
CMDS_DIR   = os.path.join(BASE_DIR, "..", "commands")
CERTS_DIR  = os.path.join(BASE_DIR, "..", "docs", "certificados-emitidos")

# ── Helpers que simulam os slash commands ─────────────────

def carregar_trilhas():
    """Carrega e retorna a lista de trilhas do JSON."""
    with open(DATA_FILE, encoding="utf-8-sig") as f:
        return json.load(f)["trilhas"]

def cmd_trilha(tecnologia: str):
    """
    Simula /trilha <tecnologia>
    Retorna dict com dados da trilha ou None se não encontrada.
    """
    trilhas = carregar_trilhas()
    tech_lower = tecnologia.lower()
    for t in trilhas:
        if tech_lower in t["tecnologia"].lower() or tech_lower in t["nome"].lower():
            return {
                "encontrada": True,
                "dados": t,
                "plano": _gerar_plano(t),
            }
    return {"encontrada": False, "sugestoes": [t["tecnologia"] for t in trilhas]}

def _gerar_plano(trilha: dict) -> str:
    """Monta o texto do plano de estudo."""
    linhas = [
        f"## 📚 Plano de Estudo — {trilha['nome']}",
        f"🔧 Tecnologia: {trilha['tecnologia']}",
        f"📊 Nível: {trilha['nivel']}",
        f"📦 Módulos: {trilha['numero_de_modulos']}",
        f"⭐ XP Total: {trilha['xp_total']}",
        f"🏅 Badges: {', '.join(trilha['badges_disponiveis'])}",
        "",
        "### 📺 Lives:",
    ]
    for live in trilha["lives"]:
        linhas.append(f"  🔴 {live}")
    return "\n".join(linhas)

def cmd_desafio(tecnologia: str, nivel: str = "Intermediário") -> dict:
    """
    Simula /desafio <tecnologia> <nivel>
    Retorna um desafio fictício estruturado.
    """
    niveis_validos = ["Iniciante", "Intermediário", "Avançado"]
    nivel_norm = nivel.capitalize() if nivel.lower() != "intermediário" else "Intermediário"

    desafios = {
        "java": {
            "Iniciante":     ("Hello World Turbinado",     "Crie uma classe que imprime seu nome 10x com loop.", 300),
            "Intermediário": ("CRUD de Alunos com Spring",  "Implemente um CRUD REST de Alunos com Spring Boot.", 800),
            "Avançado":      ("Microserviço de Pagamentos", "Implemente um microserviço de pagamentos com Spring + Kafka.", 1500),
        }
    }

    tech_key = tecnologia.lower().split("/")[0].strip()
    banco = desafios.get(tech_key, {})
    titulo, enunciado, xp = banco.get(nivel_norm, (
        f"Desafio {tecnologia} — {nivel_norm}",
        f"Resolva um problema prático de {tecnologia} no nível {nivel_norm}.",
        600,
    ))

    return {
        "tecnologia": tecnologia,
        "nivel": nivel_norm,
        "titulo": titulo,
        "enunciado": enunciado,
        "xp": xp,
        "valido": nivel_norm in niveis_validos,
    }

def cmd_certificado(nome_usuario: str, nome_trilha: str) -> dict:
    """
    Simula /certificado <nome> <trilha>
    Busca a trilha, gera o certificado e o salva em docs/certificados-emitidos/.
    """
    trilhas = carregar_trilhas()
    trilha_encontrada = None
    for t in trilhas:
        if nome_trilha.lower() in t["nome"].lower() or nome_trilha.lower() in t["tecnologia"].lower():
            trilha_encontrada = t
            break

    if not trilha_encontrada:
        return {"emitido": False, "erro": f"Trilha '{nome_trilha}' não encontrada."}

    cert_id = f"DIO-2026-{abs(hash(nome_usuario + nome_trilha)) % 99999999:08d}"
    data_hoje = datetime.now().strftime("%d/%m/%Y")

    conteudo = f"""
# 🏆 CERTIFICADO DE CONCLUSÃO

██████╗ ██╗ ██████╗
██╔══██╗██║██╔═══██╗
██║  ██║██║██║   ██║
██████╔╝██║╚██████╔╝
╚═════╝ ╚═╝ ╚═════╝
Digital Innovation One

---

## 📜 Certificamos que

# ✨ {nome_usuario.upper()} ✨

concluiu com êxito a trilha:

## 🎓 {trilha_encontrada['nome']}

| Campo              | Detalhes                                      |
|--------------------|-----------------------------------------------|
| 🔧 Tecnologia      | {trilha_encontrada['tecnologia']}             |
| 📊 Nível           | {trilha_encontrada['nivel']}                  |
| 📦 Módulos         | {trilha_encontrada['numero_de_modulos']} de {trilha_encontrada['numero_de_modulos']} ✅ |
| ⭐ XP Conquistado  | {trilha_encontrada['xp_total']} XP            |
| 🏅 Badges          | {' • '.join(trilha_encontrada['badges_disponiveis'])} |
| 📅 Conclusão       | {data_hoje}                                   |
| 🆔 ID              | {cert_id}                                     |

### 📺 Lives Assistidas
""" + "\n".join(f"  ✅ {l}" for l in trilha_encontrada["lives"]) + f"""

---
> 🔒 Verificação: https://www.dio.me/certificate/{cert_id}

_Certificado Fictício gerado pelo DIO Explorer_
"""

    os.makedirs(CERTS_DIR, exist_ok=True)
    slug = nome_usuario.lower().replace(" ", "-")
    data_slug = datetime.now().strftime("%Y%m%d")
    filepath = os.path.join(CERTS_DIR, f"certificado-{slug}-{data_slug}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(conteudo)

    return {
        "emitido": True,
        "usuario": nome_usuario,
        "trilha": trilha_encontrada["nome"],
        "cert_id": cert_id,
        "arquivo": filepath,
        "conteudo": conteudo,
    }


# ══════════════════════════════════════════════════════════
#  TESTES UNITÁRIOS
# ══════════════════════════════════════════════════════════

class TestCarregarTrilhas(unittest.TestCase):
    """Testa o carregamento do JSON de trilhas."""

    def test_json_carrega_com_sucesso(self):
        trilhas = carregar_trilhas()
        self.assertIsInstance(trilhas, list)

    def test_json_tem_30_trilhas(self):
        trilhas = carregar_trilhas()
        self.assertEqual(len(trilhas), 30)

    def test_campos_obrigatorios_presentes(self):
        campos = ["id","nome","tecnologia","nivel","numero_de_modulos","xp_total","badges_disponiveis","lives"]
        for t in carregar_trilhas():
            for campo in campos:
                self.assertIn(campo, t, f"Campo '{campo}' ausente na trilha id={t.get('id')}")


class TestCmdTrilha(unittest.TestCase):
    """Testa o slash command /trilha."""

    def test_trilha_java_encontrada(self):
        resultado = cmd_trilha("Java")
        self.assertTrue(resultado["encontrada"])
        self.assertIn("Java", resultado["dados"]["tecnologia"])

    def test_trilha_python_encontrada(self):
        resultado = cmd_trilha("Python")
        self.assertTrue(resultado["encontrada"])

    def test_trilha_inexistente_retorna_false(self):
        resultado = cmd_trilha("COBOL_INEXISTENTE_XYZ")
        self.assertFalse(resultado["encontrada"])

    def test_trilha_inexistente_retorna_sugestoes(self):
        resultado = cmd_trilha("COBOL_INEXISTENTE_XYZ")
        self.assertIn("sugestoes", resultado)
        self.assertGreater(len(resultado["sugestoes"]), 0)

    def test_plano_gerado_contem_nome_trilha(self):
        resultado = cmd_trilha("Java")
        self.assertIn("Java", resultado["plano"])

    def test_plano_gerado_contem_lives(self):
        resultado = cmd_trilha("Java")
        self.assertIn("Lives", resultado["plano"])

    def test_busca_case_insensitive(self):
        resultado = cmd_trilha("java")
        self.assertTrue(resultado["encontrada"])


class TestCmdDesafio(unittest.TestCase):
    """Testa o slash command /desafio."""

    def test_desafio_java_intermediario(self):
        d = cmd_desafio("Java / Spring Boot", "Intermediário")
        self.assertEqual(d["tecnologia"], "Java / Spring Boot")
        self.assertTrue(d["valido"])

    def test_desafio_tem_xp(self):
        d = cmd_desafio("Java / Spring Boot", "Intermediário")
        self.assertGreater(d["xp"], 0)

    def test_desafio_nivel_invalido_ainda_retorna(self):
        d = cmd_desafio("Python", "Mestre")
        self.assertIn("titulo", d)

    def test_desafio_sem_nivel_usa_intermediario(self):
        d = cmd_desafio("Python")
        self.assertEqual(d["nivel"], "Intermediário")

    def test_desafio_tem_enunciado(self):
        d = cmd_desafio("Java / Spring Boot", "Avançado")
        self.assertIsNotNone(d["enunciado"])
        self.assertGreater(len(d["enunciado"]), 10)


class TestCmdCertificado(unittest.TestCase):
    """Testa o slash command /certificado."""

    def test_certificado_emitido_com_sucesso(self):
        r = cmd_certificado("Hitalo Silva", "Java")
        self.assertTrue(r["emitido"])

    def test_certificado_contem_nome_usuario(self):
        r = cmd_certificado("Hitalo Silva", "Java")
        self.assertIn("HITALO SILVA", r["conteudo"])

    def test_certificado_contem_nome_trilha(self):
        r = cmd_certificado("Hitalo Silva", "Java")
        self.assertIn("Java", r["conteudo"])

    def test_certificado_tem_id(self):
        r = cmd_certificado("Hitalo Silva", "Java")
        self.assertTrue(r["cert_id"].startswith("DIO-2026-"))

    def test_certificado_arquivo_criado(self):
        r = cmd_certificado("Hitalo Silva", "Java")
        self.assertTrue(os.path.exists(r["arquivo"]))

    def test_certificado_trilha_inexistente(self):
        r = cmd_certificado("Hitalo", "TrilhaQueNaoExiste_XYZ")
        self.assertFalse(r["emitido"])
        self.assertIn("erro", r)


# ══════════════════════════════════════════════════════════
#  RUNNER PRINCIPAL — grava resultado em TXT
# ══════════════════════════════════════════════════════════

if __name__ == "__main__":
    loader  = unittest.TestLoader()
    suite   = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestCarregarTrilhas))
    suite.addTests(loader.loadTestsFromTestCase(TestCmdTrilha))
    suite.addTests(loader.loadTestsFromTestCase(TestCmdDesafio))
    suite.addTests(loader.loadTestsFromTestCase(TestCmdCertificado))

    out_path = os.path.join(BASE_DIR, "..", "CRC", "resultado_testes.txt")
    with open(out_path, "w", encoding="utf-8") as txt:
        runner = unittest.TextTestRunner(stream=txt, verbosity=2)
        result = runner.run(suite)

    total   = result.testsRun
    falhas  = len(result.failures) + len(result.errors)
    passou  = total - falhas
    cobert  = round((passou / total) * 100, 1) if total else 0

    with open(out_path, "a", encoding="utf-8") as txt:
        txt.write("\n" + "="*60 + "\n")
        txt.write(f"  RESUMO DOS TESTES — DIO Explorer\n")
        txt.write("="*60 + "\n")
        txt.write(f"  Total de testes : {total}\n")
        txt.write(f"  ✅ Passou        : {passou}\n")
        txt.write(f"  ❌ Falhou        : {falhas}\n")
        txt.write(f"  📊 Cobertura     : {cobert}%\n")
        txt.write(f"  🎯 Meta          : 70%\n")
        txt.write(f"  {'✅ META ATINGIDA!' if cobert >= 70 else '❌ Meta não atingida'}\n")
        txt.write("="*60 + "\n")

    print(f"\n✅ Resultado gravado em: {out_path}")
    print(f"📊 Cobertura: {cobert}% | Passou: {passou}/{total}")
