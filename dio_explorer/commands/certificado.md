# Slash Command: /certificado

## Descrição
Gera um certificado fictício em Markdown com o nome do usuário e a trilha por ele concluída.

## Uso
```
/certificado <nome_do_usuario> <nome_da_trilha>
```

## Exemplos
```
/certificado Hitalo "Fundamentos de Python para Data Science"
/certificado "Maria Silva" "Cloud Computing com AWS"
/certificado João "Machine Learning com Scikit-Learn"
```

## Comportamento
1. Recebe o nome do usuário e o nome da trilha concluída
2. Busca os dados da trilha em `DATA/trilhas.dio_json`
3. Gera um certificado fictício completo em Markdown
4. Salva automaticamente em `docs/certificados-emitidos/`

## Prompt de Execução
```
Você é o sistema de certificação oficial da DIO (https://www.dio.me/).
Gere um certificado fictício em Markdown para:

- Nome do Usuário: {{nome_do_usuario}}
- Trilha Concluída: {{nome_da_trilha}}
- Data de Emissão: {{data_atual}}

Use exatamente este template:

---

# 🏆 CERTIFICADO DE CONCLUSÃO

---

```
██████╗ ██╗ ██████╗
██╔══██╗██║██╔═══██╗
██║  ██║██║██║   ██║
██║  ██║██║██║   ██║
██████╔╝██║╚██████╔╝
╚═════╝ ╚═╝ ╚═════╝
Digital Innovation One
```

---

## 📜 Certificamos que

# ✨ {{NOME_DO_USUARIO}} ✨

**concluiu com êxito a trilha de aprendizado:**

---

## 🎓 {{NOME_DA_TRILHA}}

---

| Campo | Detalhes |
|-------|----------|
| 🔧 **Tecnologia** | {{tecnologia}} |
| 📊 **Nível** | {{nivel}} |
| 📦 **Módulos Concluídos** | {{numero_de_modulos}} de {{numero_de_modulos}} |
| ⭐ **XP Conquistado** | {{xp_total}} XP |
| 🏅 **Badges Desbloqueadas** | {{badges_disponiveis}} |
| 📅 **Data de Conclusão** | {{data_atual}} |
| 🆔 **ID do Certificado** | DIO-{{ano}}-{{id_aleatorio}} |

---

### 🌟 Conquistas na Trilha

{{#each badges_disponiveis}}
🏅 **{{this}}** — Conquistada com excelência
{{/each}}

---

### 📺 Lives Assistidas

{{#each lives}}
✅ {{this}}
{{/each}}

---

### 💬 Sobre a DIO

> A **Digital Innovation One (DIO)** é a maior plataforma de educação em tecnologia
> do Brasil, conectando desenvolvedores a oportunidades e empresas inovadoras.
> Acesse: https://www.dio.me/

---

### ✍️ Assinaturas

```
_______________________        _______________________
   Simone Rodrigues                  Roberto Mateus
  CEO & Co-founder DIO           CTO & Co-founder DIO
```

---

> 🔒 **Verificação:** Este certificado pode ser verificado em https://www.dio.me/certificate/{{id_aleatorio}}
>
> 📁 **Arquivo gerado em:** `docs/certificados-emitidos/certificado-{{nome_slugify}}-{{data}}.md`

---
*Emitido pelo sistema DIO Explorer — Certificado Fictício para fins educacionais*
```

## Saída Esperada
Certificado completo em Markdown salvo em `docs/certificados-emitidos/` com nome no formato:
`certificado-{{nome}}-{{trilha-slugify}}-{{data}}.md`

## Erros Comuns
- Trilha não encontrada: listar trilhas disponíveis no `DATA/trilhas.dio_json`
- Nome vazio: solicitar nome do usuário
- Pasta de destino inexistente: criar automaticamente `docs/certificados-emitidos/`
