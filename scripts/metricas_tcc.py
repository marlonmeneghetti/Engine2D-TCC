"""Conta linhas de codigo das duas aplicacoes comparativas e da Engine2D.

Utilizacao: python -m scripts.metricas_tcc
           python -m scripts.metricas_tcc --json resultados_metricas.json

Contagem: linhas nao vazias de arquivos .py, exceto linhas que contem apenas
comentarios ou que pertencem a docstrings de modulos, classes e funcoes.
Dependencias, testes e recursos externos nao entram nos totais de LOC.
Os arquivos de dados compartilhados sao informados separadamente.
"""

import argparse
import ast
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def linhas_codigo(arquivo):
    texto = arquivo.read_text(encoding="utf-8")
    arvore = ast.parse(texto, filename=str(arquivo))
    linhas_docstrings = set()

    def visitar(no):
        corpo = getattr(no, "body", ())
        if (corpo and isinstance(corpo[0], ast.Expr)
                and isinstance(corpo[0].value, ast.Constant)
                and isinstance(corpo[0].value.value, str)):
            inicio = corpo[0].lineno
            fim = corpo[0].end_lineno
            linhas_docstrings.update(range(inicio, fim + 1))
        for filho in ast.iter_child_nodes(no):
            if isinstance(filho, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                visitar(filho)

    visitar(arvore)
    return sum(
        bool(linha.strip()) and not linha.lstrip().startswith("#")
        and numero not in linhas_docstrings
        for numero, linha in enumerate(texto.splitlines(), 1)
    )


def contar(caminho):
    origem = RAIZ / caminho
    arquivos = sorted(origem.rglob("*.py")) if origem.is_dir() else [origem]
    return sum(linhas_codigo(arquivo) for arquivo in arquivos)


def calcular():
    engine = contar("engine2d")
    dados = {"labirinto": contar("jogos/topdown/dados.py"),
             "defesa_espacial": contar("jogos/defesa_espacial/dados.py")}
    jogos = {
        "labirinto": {
            "engine2d": contar("jogos/topdown/com_engine"),
            "pygame_direto": contar("jogos/topdown/pygame_direto")
        },
        "defesa_espacial": {
            "engine2d": contar("jogos/defesa_espacial/com_engine"),
            "pygame_direto": contar("jogos/defesa_espacial/pygame_direto")
        }
    }
    for resultados in jogos.values():
        a = resultados["engine2d"]
        b = resultados["pygame_direto"]
        resultados["reducao_codigo_especifico_percentual"] = round(100 * (b-a)/b, 2)
    total_engine_jogos = sum(j["engine2d"] for j in jogos.values())
    total_direto = sum(j["pygame_direto"] for j in jogos.values())
    total_dados = sum(dados.values())
    return {
        "metodo": "AST: sem linhas em branco, comentarios de linha inteira e docstrings; arquivos .py",
        "engine2d_infraestrutura": engine,
        "dados_compartilhados": dados,
        "jogos": jogos,
        "acumulado": {
            "codigo_especifico_com_engine": total_engine_jogos,
            "codigo_especifico_pygame_direto": total_direto,
            "infraestrutura_mais_jogos_engine": engine + total_engine_jogos,
            "jogos_pygame_direto": total_direto,
            "dados_compartilhados_ambas_opcoes": total_dados,
            "custo_total_engine_incluindo_dados": engine + total_engine_jogos + total_dados,
            "custo_total_pygame_incluindo_dados": total_direto + total_dados,
            "diferenca_acumulada_incluindo_dados": engine + total_engine_jogos - total_direto,
        },
        "exclusoes": "testes, bibliotecas externas, docstrings e comentarios",
        "status": "Contagem de linhas reproduzida; resultados dos testes e renderizacao em RESULTADO_WINDOWS_20261123.md",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", metavar="ARQUIVO", help="Salvar resultado como JSON")
    args = parser.parse_args()
    resultado = calcular()
    texto = json.dumps(resultado, ensure_ascii=False, indent=2)
    if args.json:
        Path(args.json).write_text(texto + "\n", encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()
