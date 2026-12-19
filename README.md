# Exercício-Programa 1 — Corretor Ortográfico Baseado em Distância de Levenshtein

**Disciplina:** Projeto e Análise de Algoritmos  
**Professor:** Dr. Eduardo Takeo Ueda

**Integrantes:**
- Aline Riemer — RA: 832869
- Thiago Proença Idro — RA: 771064

## 1. Descrição

O programa resolve o problema do Skyline, determinando a silhueta formada por um conjunto de edifícios.

Cada edifício é representado por uma tripla `(e, h, d)`, em que:
- `e`: coordenada horizontal esquerda;
- `h`: altura do edifício;
- `d`: coordenada horizontal direita.

A saída é uma lista de pares `(x, h)`, indicando os pontos em que a altura da silhueta muda.

A implementação utiliza obrigatoriamente o paradigma de Divisão e Conquista.

## 2. Execução

O programa foi desenvolvido em Python 3.15.2.

Para executar, utilize o terminal na pasta do projeto:

```bash
py corretor.py br-utf8.txt.txt entrada.txt saida.txt
```

O arquivo de entrada deve conter:
-- texto a ser lido pelo código

O arquivo de saída contém:
-- Os duas primeiras linhas seguem o formato:
TOTAL_PALAVRAS p
TOTAL_DESCONHECIDAS q
// em que p é o número de palavras conhecidas pelo arquivo br-utf8 e
// q é o número de palavras desconhecidas pelo mesmo.

-- linha coluna palavra_original s // em que s é o número de sugestoes feitas pelo algoritmo

## 3. Análise da Complexidade

A. distanciaLevenshtein(a, b)   (|a| = m, |b| = n)
Tabela D[0..m][0..n], com (m+1) linhas e (n+1) colunas.

Inicialização: a coluna 0 (i = 0..m) e a linha 0 (j = 1..n) são preenchidas em tempo Θ(m + n + 1).

Preenchimento: são m·n iterações, cada uma com uma comparação de caracteres, três consultas à tabela, 
um mínimo e uma atualização, em Θ(1) por célula.

Tempo total: Θ(mn + m + n + 1) = Θ((m+1)(n+1)).
Para m, n >= 1, Θ(mn).

Espaço: a tabela usa (m+1)(n+1) posições; Θ((m+1)(n+1)).
Para m, n >= 1, Θ(mn).


Sem tabela, os mesmos subproblemas são recalculados várias vezes e o tempo é exponencial. 
Com a tabela, cada um dos (m+1)(n+1) estados é calculado uma única vez.

Variáveis do programa completo
----------------------------------------------------------
T    = n de caracteres do texto de entrada
P    = n de ocorrências de palavras no texto
U    = n de ocorrências desconhecidas (com repetições)
U'   = n de palavras desconhecidas distintas, em minúsculas (U' <= U)
N    = n de palavras distintas do dicionário (261476 no br-utf8.txt)
L_D  = soma dos comprimentos das N palavras distintas
L_F  = n de caracteres do arquivo do dicionário (L_F >= L_D)
w    = comprimento de uma palavra desconhecida
W'   = soma de (w + 1) sobre as U' desconhecidas distintas
       (W' <= T + U')
k    = n de sugestões (k = 3, constante)
l    = comprimento da maior palavra do dicionário


Custo de cada etapa

1) carregarDicionario
   Tempo: Θ(L_F). Cada linha sofre strip, lower, isalpha e inserção
   no conjunto, com custo proporcional ao tamanho da linha (esperado).
   Espaço: Θ(L_D) para o conjunto.

2) extrairPalavras
   Tempo: Θ(T): uma passada por caractere, com Θ(1) por caractere
   mais a cópia de cada palavra (soma <= T).
   Espaço: Θ(T) (as P triplas e o texto lido).

3) Consulta ao dicionário
   Para cada uma das P ocorrências: lower() e busca no conjunto, com
   custo esperado proporcional ao comprimento da palavra.
   Tempo total: Θ(T).

4) sugerirCorrecoes (uma palavra de comprimento w)
   Para cada uma das N candidatas x, uma tabela (w+1)(|x|+1):
     Σ (w+1)(|x|+1) = (w+1)(L_D + N)  (sem poda)
   Seleção das k melhores: cada candidata é comparada com a pior das
   k atuais e, se entra, a lista de k itens é reordenada em
   O(k log k) = Θ(1), pois k = 3. Custo extra: Θ(N).
   Tempo: Θ((w+1)(L_D + N)).
   Espaço: uma tabela por vez, no máximo (w+1)(l+1), liberada a cada
   cálculo, mais Θ(k) para as melhores.
   Observação: a ordem final (distância, depois string) é a ordem
   natural das tuplas, sem ordenação global do dicionário.

5) Relatório
   Com cache, sugerirCorrecoes roda uma vez por desconhecida
   distinta. Cada ocorrência só copia as k linhas do cache.
   Tempo: Θ(U·k). Espaço: Θ(U·k) linhas (cada linha com O(l)
   caracteres) mais Θ(U'·k) no cache (referências a palavras do
   dicionário).


D. Totais

Tempo:  Θ( L_F + T + W'·(L_D + N) + U·k )
        O termo dominante é W'·(L_D + N), das sugestões.
        Sem o cache, W' passaria a ser a soma de (w+1) sobre as U
        ocorrências, ou seja, até T + U.
Espaço: Θ( L_D + T + U·k + (w_max+1)(l+1) )
        dicionário + texto + relatório/cache + uma tabela.

Em termos médios: se l_médio é o comprimento médio das palavras do
dicionário, L_D = N·l_médio e o custo por desconhecida de tamanho w
é Θ(N·w·l_médio).


E. Efeito das otimizações

Cache: reduz o n de chamadas de sugerirCorrecoes de U para U'.
  Ganho proporcional à repetição de palavras desconhecidas.