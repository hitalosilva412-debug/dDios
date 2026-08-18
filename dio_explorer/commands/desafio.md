# Slash Command: /desafio

## Descrição
Gera um desafio de código aleatório baseado no nível e tecnologia escolhidos pelo usuário.

## Uso
```
/desafio <tecnologia> <nivel>
```

## Exemplos
```
/desafio Python Iniciante
/desafio JavaScript Intermediário
/desafio Java Avançado
```

## Comportamento
1. Recebe a tecnologia e o nível do usuário
2. Gera aleatoriamente um desafio de código compatível com o nível
3. Retorna o enunciado, dicas, critérios de avaliação e solução comentada

## Prompt de Execução
```
Você é um instrutor de programação da DIO (https://www.dio.me/).
Gere um desafio de código com as seguintes especificações:

- Tecnologia: {{tecnologia}}
- Nível: {{nivel}}

Formate o desafio exatamente assim:

---
## 💻 Desafio DIO — {{tecnologia}} | Nível: {{nivel}}

**🎯 Título:** {{titulo_do_desafio}}
**⏱️ Tempo Estimado:** {{tempo_estimado}}
**⭐ XP ao Completar:** {{xp_ganho}} XP
**🏅 Badge Desbloqueável:** {{badge_relacionada}}

---

### 📋 Enunciado
{{descricao_detalhada_do_desafio}}

### 📥 Entrada
{{formato_de_entrada}}

### 📤 Saída Esperada
{{formato_de_saida}}

### 🧪 Exemplos de Teste

**Exemplo 1:**
- Entrada: {{exemplo_entrada_1}}
- Saída: {{exemplo_saida_1}}

**Exemplo 2:**
- Entrada: {{exemplo_entrada_2}}
- Saída: {{exemplo_saida_2}}

**Exemplo 3 (caso extremo):**
- Entrada: {{exemplo_entrada_3}}
- Saída: {{exemplo_saida_3}}

---

### 💡 Dicas
> 💡 Dica 1: {{dica_1}}
> 💡 Dica 2: {{dica_2}}
> 💡 Dica 3: {{dica_3}}

---

### 📊 Critérios de Avaliação
| Critério | Peso |
|----------|------|
| Corretude da solução | 40% |
| Boas práticas de código | 20% |
| Eficiência/Performance | 20% |
| Legibilidade e comentários | 20% |

---

### ✅ Solução Comentada
```{{linguagem}}
{{solucao_comentada_passo_a_passo}}
```

---

### 🔗 Recursos Recomendados
- {{recurso_1}}
- {{recurso_2}}
- {{recurso_3}}

---
> 🚀 Concluiu o desafio? Gere seu certificado com `/certificado <seu_nome> <trilha>`
```

## Níveis de Dificuldade

### Iniciante
- Algoritmos básicos (loops, condicionais, funções simples)
- Manipulação de strings e arrays
- Lógica de programação fundamental

### Intermediário
- Estruturas de dados (listas, dicionários, árvores)
- POO e design patterns básicos
- APIs e integrações simples

### Avançado
- Algoritmos complexos (grafos, DP, backtracking)
- Arquitetura de sistemas
- Otimização e performance

## Saída Esperada
Desafio completo com enunciado, exemplos de teste, dicas, critérios de avaliação e solução comentada.
