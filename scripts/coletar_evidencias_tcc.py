"""Coleta logs reproduzíveis do TCC 2 sem alterar jogos ou engine.

Execute na pasta principal do projeto:
    python -m scripts.coletar_evidencias_tcc

O relatório gerado distingue testes aprovados, ignorados e falhos.
"""

from datetime import datetime
import hashlib
import importlib.metadata
import json
import platform
from pathlib import Path
import re
import subprocess
import sys

RAIZ = Path(__file__).resolve().parents[1]


def rodar(comando):
    try:
        resultado = subprocess.run(
            comando, cwd=RAIZ, text=True, encoding="utf-8", errors="replace",
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        )
        return {"comando": comando, "saida": resultado.stdout, "codigo_saida": resultado.returncode}
    except OSError as erro:
        return {"comando": comando, "saida": str(erro), "codigo_saida": None}


def hash_arquivo(caminho):
    return hashlib.sha256(caminho.read_bytes()).hexdigest()


def main():
    agora = datetime.now().astimezone()
    pasta = RAIZ / "evidencias_tcc2" / agora.strftime("%Y%m%d_%H%M%S")
    pasta.mkdir(parents=True, exist_ok=True)

    try:
        pygame_versao = importlib.metadata.version("pygame")
    except importlib.metadata.PackageNotFoundError:
        pygame_versao = "não instalado"

    ambiente = {
        "data_hora_local": agora.isoformat(timespec="seconds"),
        "sistema_operacional": platform.platform(),
        "python": sys.version.splitlines()[0],
        "pygame": pygame_versao,
        "git_commit": "não identificado",
        "api_igual_tag_v1_0_0": None,
    }
    head = rodar(["git", "rev-parse", "HEAD"])
    if head["codigo_saida"] == 0:
        ambiente["git_commit"] = head["saida"].strip()
    status = rodar(["git", "status", "--short"])
    (pasta / "estado_git.txt").write_text(status["saida"], encoding="utf-8")

    api_diff = rodar(["git", "diff", "--exit-code", "v1.0.0", "--", "engine2d/"])
    if api_diff["codigo_saida"] is not None:
        ambiente["api_igual_tag_v1_0_0"] = api_diff["codigo_saida"] == 0
    (pasta / "verificacao_api.txt").write_text(
        "git diff --exit-code v1.0.0 -- engine2d/\n" +
        f"codigo_saida={api_diff['codigo_saida']}\n" + api_diff["saida"], encoding="utf-8")

    testes = rodar([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"])
    (pasta / "testes_automatizados.txt").write_text(tests_msg := testes["saida"], encoding="utf-8")
    encontrados = re.search(r"Ran (\d+) tests?", tests_msg)
    ignorados = re.search(r"skipped=(\d+)", tests_msg)
    falhas = re.search(r"failures=(\d+)", tests_msg)
    erros = re.search(r"errors=(\d+)", tests_msg)
    total = int(encontrados.group(1)) if encontrados else None
    skips = int(ignorados.group(1)) if ignorados else 0
    fails = int(falhas.group(1)) if falhas else 0
    errs = int(erros.group(1)) if erros else 0
    resumo_testes = {
        "total": total,
        "aprovados": total - skips - fails - errs if total is not None else None,
        "ignorados": skips, "falhas": fails, "erros": errs,
        "codigo_saida": testes["codigo_saida"],
        "status": "completo" if skips == 0 and testes["codigo_saida"] == 0 else "incompleto"
    }

    metricas = rodar([sys.executable, "-m", "scripts.metricas_tcc"])
    (pasta / "metricas_saida.txt").write_text(metricas["saida"], encoding="utf-8")
    try:
        valores = json.loads(metricas["saida"])
        (pasta / "metricas.json").write_text(json.dumps(valores, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except json.JSONDecodeError:
        valores = None

    arquivos = sorted((RAIZ / "engine2d").glob("*.py"))
    hashes = {str(p.relative_to(RAIZ)).replace("\\", "/"): hash_arquivo(p) for p in arquivos}
    (pasta / "sha256_modulos_engine.json").write_text(
        json.dumps(hashes, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    registro = {"ambiente": ambiente, "testes": resumo_testes,
                "metricas_coletadas": valores is not None, "arquivo_hashes": "sha256_modulos_engine.json"}
    (pasta / "resumo_execucao.json").write_text(
        json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Evidências salvas em:", pasta)
    print("Ambiente:", ambiente)
    print("Testes:", resumo_testes)
    print("Métricas reproduzidas:", "sim" if valores is not None else "não")
    print("ATENÇÃO: este script não comprova execução gráfica ou FPS; faça os testes manuais separadamente.")
    if testes["codigo_saida"] != 0 or metricas["codigo_saida"] != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
