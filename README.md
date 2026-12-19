# Exercício-Programa 2 — Corretor Ortográfico Baseado em Distância de Levenshtein

**Disciplina:** Projeto e Análise de Algoritmos  
**Professor:** Dr. Eduardo Takeo Ueda

**Integrantes:**
- Aline Riemer — RA: 832869
- Thiago Proença Idro — RA: 771064

## 1. Descrição

O programa implementa um corretor ortográfico baseado na distância de Levenshtein.

A partir de um texto de entrada e de um dicionário de palavras em português, o programa identifica palavras que não estão presentes no dicionário e apresenta até três sugestões de correção para cada ocorrência.

A distância de Levenshtein é calculada por programação dinâmica, considerando operações de inserção, remoção e substituição de caracteres, cada uma com custo 1.

O programa preserva a posição original das palavras, diferencia caracteres acentuados e não realiza correções automáticas.

## 2. Execução

O programa foi desenvolvido em Python 3.15.2.

Para executar, utilize o terminal na pasta do projeto:

```bash
python corretor.py br-utf8.txt entrada.txt saida.txt
```

Os argumentos representam:
- `br-utf8.txt`: dicionário fornecido pelo professor.
- `entrada.txt`: arquivo de texto que será analisado.
- `saida.txt`: arquivo no qual será gravado o relatório.

Todos os arquivos devem utilizar codificação UTF-8.

O relatório apresenta:
- `TOTAL_PALAVRAS`: quantidade total de ocorrências de palavras no texto.
- `TOTAL_DESCONHECIDAS`: quantidade de ocorrências ausentes do dicionário.
- Para cada ocorrência desconhecida: linha, coluna, palavra original e quantidade de sugestões.
- Para cada sugestão: palavra candidata e distância de Levenshtein.

As sugestões são ordenadas pela menor distância e, em caso de empate, pela ordem lexicográfica.

## 3. Análise da Complexidade

### A. Distância de Levenshtein

Sejam `m` e `n` os comprimentos das duas palavras comparadas.

A função utiliza uma tabela de programação dinâmica com `(m+1) × (n+1)` posições.

Cada posição é preenchida em tempo constante, considerando os resultados das posições anteriores.

- **Tempo:** Θ((m+1)(n+1)).
- **Espaço:** Θ((m+1)(n+1)).

### B. Complexidade do programa

Considere:
- `T`: quantidade de caracteres do texto.
- `P`: quantidade de ocorrências de palavras.
- `U`: quantidade de ocorrências desconhecidas.
- `U'`: quantidade de palavras desconhecidas distintas.
- `N`: quantidade de palavras distintas no dicionário.
- `L_D`: soma dos comprimentos das palavras do dicionário.
- `w`: comprimento de uma palavra desconhecida.
- `l`: comprimento da maior palavra do dicionário.
- `k`: quantidade de sugestões, com valor padrão 3.

**Carregamento do dicionário:** Θ(L_F), em que `L_F` é o tamanho do arquivo, considerando a leitura, normalização e inserção das palavras no conjunto.

**Extração das palavras:** Θ(T), pois o texto é percorrido uma única vez.

**Busca de sugestões:** para cada palavra desconhecida distinta, são calculadas as distâncias em relação às `N` palavras do dicionário. O custo é Θ((w+1)(L_D+N)). A seleção das melhores sugestões tem custo adicional Θ(N), pois `k=3` é constante.

**Geração do relatório:** o cache evita recalcular sugestões para palavras desconhecidas repetidas. O processamento das ocorrências e a montagem das sugestões possuem custo proporcional à quantidade de ocorrências e ao número de sugestões.

### C. Otimizações

Foi utilizado um conjunto (`set`) para armazenar o dicionário, permitindo consultas com custo esperado constante, desconsiderando o custo de normalização da palavra.

Também foi utilizado cache para armazenar as sugestões de palavras desconhecidas já processadas, evitando cálculos repetidos.

A seleção das melhores sugestões utiliza `heapq.nsmallest()`, mantendo apenas as três candidatas mais próximas durante a busca.