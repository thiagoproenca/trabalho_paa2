"""
Integrantes:
- Aline Riemer — RA: 832869
- Thiago Proença Idro — RA: 771064
"""
import sys
import heapq

def  carregarDicionario(caminho):
    """Carrega e normaliza as palavras do dicionário."""
    dicionario = set()

    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavra = linha.strip().lower()

            if palavra and palavra.isalpha():
                dicionario.add(palavra)

    return dicionario


def extrairPalavras(texto):
    """Extrai palavras e suas posições no texto."""
    palavras = []

    for numero_linha, linha in enumerate(texto.splitlines(), start=1):
        inicio = None

        for coluna, caractere in enumerate(linha, start=1):
            if caractere.isalpha():
                if inicio is None:
                    inicio = coluna

            else:
                if inicio is not None:
                    palavra = linha[ (inicio - 1) : (coluna - 1) ]
                    palavras.append((numero_linha, inicio, palavra))
                    inicio = None

        if inicio is not None:
            palavra = linha[ (inicio - 1): ]
            palavras.append((numero_linha, inicio, palavra))

    return palavras


def distanciaLevenshtein(a, b):
    """Calcula a distância de Levenshtein usando programação dinâmica."""
    m = len(a)
    n = len(b)

    tabela = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        tabela[i][0] = i

    for j in range(n + 1):
        tabela[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            custo = 0 if a[i - 1] == b[j - 1] else 1

            tabela [i][j] = min(
                tabela[i-1][j] + 1,
                tabela[i][j-1] + 1,
                tabela[i-1][j-1] + custo
            )

    return tabela[m][n]


def sugerirCorrecoes(palavra, dicionario, k=3):
    """Retorna as k palavras mais próximas do dicionário."""
    melhores = heapq.nsmallest(k, ( (distanciaLevenshtein(palavra, candidata), candidata) for candidata in dicionario ))

    return [ (candidata, distancia) for distancia, candidata in melhores ]


def gerarRelatorio(palavras, dicionario):
    cache = {}
    blocos = []
    desconhecidas = 0

    for numero_linha, coluna, palavra in palavras:
        minuscula = palavra.lower()
        if minuscula in dicionario:
            continue
        desconhecidas += 1
        if minuscula not in cache:
            cache[minuscula] = sugerirCorrecoes(minuscula, dicionario)
        sugestoes = cache[minuscula]

        blocos.append(f"{numero_linha} {coluna} {palavra} {len(sugestoes)}")
        for candidata, distancia in sugestoes:
            blocos.append(f"{candidata} {distancia}")

    linhas = [f"TOTAL_PALAVRAS {len(palavras)}",
              f"TOTAL_DESCONHECIDAS {desconhecidas}"] + blocos
    return "\n".join(linhas) + "\n"

def main():
    if len(sys.argv) != 4:
        print("Uso: python corretor.py br-utf-8.txt entrada.txt saida.txt")
        sys.exit(1)

    caminho_dicionario = sys.argv[1]
    caminho_entrada = sys.argv[2]
    caminho_saida = sys.argv[3]

    try:
        dicionario = carregarDicionario(caminho_dicionario)

        with open(caminho_entrada, "r", encoding="utf-8") as arquivo:
            texto = arquivo.read()

        palavras = extrairPalavras(texto)

        relatorio = gerarRelatorio(palavras, dicionario)

        with open(caminho_saida, "w", encoding="utf-8") as arquivo:
            arquivo.write(relatorio)

    except FileNotFoundError as erro:
        print(f"Erro: arquivo não encontrado: {erro.filename}")
        sys.exit(1)
    except UnicodeDecodeError:
        print("Erro: não foi possível ler o arquivo com UTF-8.")
        sys.exit(1)


if __name__ == "__main__":
    main()