"""Cronometragem de NOVAS atividades do TCC, com pausa e registro de erros distintos.

Uso: python -m scripts.registrar_sessao_tcc
Não reconstrói, nem estima, o tempo já gasto no desenvolvimento dos jogos.
"""

import csv
from datetime import datetime
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parents[1]
DESTINO = ROOT / "evidencias_tcc2" / "REGISTRO_SESSOES_CONTROLADAS.csv"
CAMPOS = ["inicio_local", "fim_local", "atividade", "duracao_ativa_minutos",
          "minutos_pausados", "numero_erros_distintos", "descricao_erros",
          "correcao_ou_resultado", "evidencia_ou_commit"]


def agora():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def principal():
    print("REGISTRO CONTROLADO - SOMENTE ATIVIDADES DAQUI PARA FRENTE")
    atividade = input("Atividade a medir (ex.: revisar colisão, executar testes): ").strip()
    if not atividade:
        print("Sem atividade. Nenhum registro criado.")
        return
    input("Pressione ENTER para começar a cronometração: ")
    inicio = agora()
    marco = time.perf_counter()
    pausado = False
    ativo = 0.0
    pausa = 0.0
    print("Comandos: P + ENTER = pausar, R + ENTER = retomar, F + ENTER = finalizar")
    while True:
        comando = input("Comando [P/R/F]: ").strip().lower()
        atual = time.perf_counter()
        if comando == "p" and not pausado:
            ativo += atual - marco
            marco = atual
            pausado = True
            print("Pausado.")
        elif comando == "r" and pausado:
            pausa += atual - marco
            marco = atual
            pausado = False
            print("Retomado.")
        elif comando == "f":
            if pausado: pausa += atual - marco
            else: ativo += atual - marco
            break
        else:
            print("Comando não aplicável nesse momento.")
    fim = agora()
    while True:
        try:
            erros = int(input("Quantos ERROS DISTINTOS foram observados? [0, 1, 2...]: "))
            if erros < 0: raise ValueError
            break
        except ValueError:
            print("Digite um número inteiro não negativo.")
    desc = input("Descrição dos erros (ou 'nenhum'): ").strip()
    resultado = input("Correção/resultado da atividade: ").strip()
    evidencia = input("Arquivo, log ou commit que comprova (se houver): ").strip()
    linha = dict(zip(CAMPOS,[inicio, fim, atividade, round(ativo/60, 3), round(pausa/60, 3),
                            erros, desc, resultado, evidencia]))
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    novo = not DESTINO.exists()
    with DESTINO.open("a", encoding="utf-8-sig", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        if novo: escritor.writeheader()
        escritor.writerow(linha)
    print("Registro salvo:", DESTINO)
    print("Duração ativa em minutos:", linha["duracao_ativa_minutos"])


if __name__ == "__main__":
    principal()
