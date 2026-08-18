# Slash Command: /trilha

## Descrição
Recebe o nome de uma tecnologia e retorna um plano de estudo completo baseado nos módulos da trilha encontrada em `DATA/trilhas.dio_json`.

## Uso
```
/trilha <tecnologia>
```

## Exemplos
```
/trilha Python
/trilha AWS
/trilha React
```

## Comportamento
1. Lê o arquivo `DATA/trilhas.dio_json`
2. Busca a trilha que corresponde à tecnologia informada (busca parcial, case-insensitive)
3. Retorna um plano de estudo formatado com todos os módulos da trilha

## Prompt de Execução
```
Você é um assistente educacional da DIO (https://www.dio.me/).
O usuário quer estudar: {{tecnologia}}

Leia os dados da trilha em DATA/trilhas.dio_json e encontre a trilha correspondente.
Com base nos dados da trilha encontrada, gere um plano de estudo detalhado no seguinte formato:

---
## 📚 Plano de Estudo — {{nome_da_trilha}}

**🔧 Tecnologia:** {{tecnologia}}
**📊 Nível:** {{nivel}}
**📦 Total de Módulos:** {{numero_de_modulos}}
**⭐ XP Total:** {{xp_total}} XP
**🏅 Badges Disponíveis:** {{badges_disponiveis}}

---

### 🗓️ Cronograma de Estudos

| Semana | Módulo | Descrição | Carga Horária Estimada |
|--------|--------|-----------|----------------------|
| 1 | Módulo 1 — Introdução | Fundamentos e configuração do ambiente | 4h |
| 1 | Módulo 2 — Conceitos Básicos | Sintaxe e estruturas fundamentais | 5h |
| 2 | Módulo 3 — Prática Inicial | Exercícios e projetos guiados | 6h |
...continue para todos os módulos...

---

### 🎯 Objetivos por Fase

**Fase 1 — Fundamentos (Módulos 1 a 3)**
- Compreender os conceitos base da tecnologia
- Configurar o ambiente de desenvolvimento
- Realizar os primeiros projetos práticos

**Fase 2 — Desenvolvimento (Módulos 4 a 7)**
- Aprofundar conhecimentos intermediários
- Desenvolver projetos reais
- Participar das lives disponíveis: {{lives}}

**Fase 3 — Avançado e Certificação (Módulos finais)**
- Consolidar aprendizado avançado
- Conquistar as badges: {{badges_disponiveis}}
- Finalizar com projeto final para certificação

---

### 📺 Lives Recomendadas
{{#each lives}}
- 🔴 {{this}}
{{/each}}

---

### 💡 Dicas de Estudo
- Dedique no mínimo 1h por dia à trilha
- Pratique os desafios de código com o comando `/desafio {{tecnologia}}`
- Ao concluir, gere seu certificado com `/certificado {{seu_nome}} {{nome_da_trilha}}`

---
> 🚀 Boa sorte na sua jornada! **#DIO #Bora**
```

## Saída Esperada
Plano de estudo completo em Markdown com cronograma semanal, objetivos por fase, lives recomendadas e dicas de estudo.

## Erros Comuns
- Tecnologia não encontrada: sugerir tecnologias similares disponíveis no arquivo
- Arquivo não encontrado: informar que `DATA/trilhas.dio_json` não existe
