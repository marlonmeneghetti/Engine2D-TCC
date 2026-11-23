"""Executa no Windows uma coleta auditável: 125 testes, casos-limite e PNGs.

Não altera a Engine2D nem os jogos. Todos os logs são persistidos com data/hora,
e sem a expressão 'aprovado' para testes ignorados. A execução da suíte
é real, mas as capturas automáticas correspondem a cenas preparadas.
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
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def executar(args, pasta, nome):
    try:
        result = subprocess.run(args, cwd=ROOT, encoding="utf-8", errors="replace",
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        saida = result.stdout
        ret = result.returncode
    except OSError as error:
        saida, ret = repr(error), None
    (pasta / nome).write_text("COMANDO: " + " ".join(str(x) for x in args) + "\n\n" + saida,
                              encoding="utf-8")
    return {"saida": saida, "codigo_saida": ret}


def interpretar(testes):
    msg = testes["saida"]
    total_m = re.search(r"Ran (\d+) tests?", msg)
    def numero(chave):
        m = re.search(fr"{chave}=(\d+)", msg)
        return int(m.group(1)) if m else 0
    total = int(total_m.group(1)) if total_m else None
    ignorados, falhas, erros = numero("skipped"), numero("failures"), numero("errors")
    return {"total": total, "aprovados": total - ignorados - falhas - erros if total is not None else None,
            "ignorados": ignorados, "falhas": falhas, "erros": erros,
            "codigo_saida": testes["codigo_saida"],
            "concluida_sem_falhas": testes["codigo_saida"] == 0,
            "todos_executados": testes["codigo_saida"] == 0 and ignorados == 0}


def main():
    agora = datetime.now().astimezone()
    destino = ROOT / "evidencias_tcc2" / ("WINDOWS_" + agora.strftime("%Y%m%d_%H%M%S"))
    destino.mkdir(parents=True, exist_ok=True)
    try:
        pygame_version = importlib.metadata.version("pygame")
    except importlib.metadata.PackageNotFoundError:
        pygame_version = "NAO_INSTALADO"
    metadados = {
        "data_hora_local": agora.isoformat(timespec="seconds"),
        "plataforma": platform.platform(),
        "python": sys.version.replace("\n", " "),
        "pygame": pygame_version,
        "criterio_tempos": "Somente atividades novas com registro de início/fim; não retrospectivo",
        "capturas": "Telas renderizadas automaticamente não substituem capturas manuais",
    }
    githead = executar(["git", "rev-parse", "HEAD"], destino, "git_commit.txt")
    metadados["git_commit"] = githead["saida"].strip() if githead["codigo_saida"] == 0 else "indisponivel"
    executar(["git", "status", "--short"], destino, "git_status.txt")
    api = executar(["git", "diff", "--exit-code", "v1.0.0", "--", "engine2d/"],
                   destino, "api_diff_v1.0.0.txt")
    metadados["api_sem_diferencas_nos_arquivos_rastreados"] = (
        None if api["codigo_saida"] is None else api["codigo_saida"] == 0
    )
    if api["codigo_saida"] is None:
        metadados["api_verificacao"] = "nao_executada_git_ausente"
    # Diferenciar arquivos novos que não aparecem no comando git diff.
    lista = executar(["git", "ls-tree", "-r", "--name-only", "v1.0.0", "engine2d"], destino,
                     "arquivos_tag.txt")
    if lista["codigo_saida"] == 0:
        arquivos_tag = set(lista["saida"].splitlines())
        arquivos_atuais = {p.relative_to(ROOT).as_posix() for p in (ROOT / "engine2d").glob("*.py")}
        metadados["api_arquivos_python_iguais_tag"] = arquivos_atuais == arquivos_tag
    # Registros completos em stdout e em texto.
    testes = executar([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"],
                      destino, "suite_125_testes.txt")
    limites = executar([sys.executable, "-m", "unittest", "validacao_extras.test_casos_limite", "-v"],
                       destino, "casos_limite.txt")
    regressao = executar([sys.executable, "-m", "unittest", "validacao_extras.test_reinicio_fontes", "-v"],
                        destino, "regressao_fontes.txt")
    metricas = executar([sys.executable, "-m", "scripts.metricas_tcc"], destino, "metricas.txt")
    if metricas["codigo_saida"] == 0:
        try:
            (destino / "metricas.json").write_text(
                json.dumps(json.loads(metricas["saida"]), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        except (ValueError, TypeError):
            pass
    png = executar([sys.executable, "-m", "scripts.capturar_cenas_tcc", str(destino / "capturas_automaticas")],
                   destino, "capturas_log.txt")
    hashes = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted((ROOT / "engine2d").glob("*.py"))}
    (destino / "hashes_engine.json").write_text(json.dumps(hashes, indent=2) + "\n", encoding="utf-8")
    resultado = {
        "ambiente": metadados,
        "suite_original": interpretar(testes),
        "casos_limite_adicionais": interpretar(limites),
        "regressao_fontes": interpretar(regressao),
        "metricas_ok": metricas["codigo_saida"] == 0,
        "capturas_automaticas_ok": png["codigo_saida"] == 0,
        "observacao": "Capturas manuais, análise de critérios visuais e tempo de desenvolvimento ainda exigem registro pelo autor."
    }
    (destino / "RESUMO.json").write_text(json.dumps(resultado, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (destino / "LEIA_RESULTADOS.txt").write_text(
        "RESULTADOS DA VALIDAÇÃO DO TCC 2\n\n"
        f"Pygame: {pygame_version}\n"
        f"Suite original: {resultado['suite_original']}\n"
        f"Casos-limite: {resultado['casos_limite_adicionais']}\n"
        f"Regressão das fontes: {resultado['regressao_fontes']}\n"
        "\nImportante: Skipped/ignorado não é aprovado. Veja os logs completos.\n"
        "As capturas automatizadas usam o renderizador real de Pygame com cenas preparadas.\n",
        encoding="utf-8")
    arquivo_zip = destino.with_suffix(".zip")
    with zipfile.ZipFile(arquivo_zip, "w", zipfile.ZIP_DEFLATED) as arq:
        for p in sorted(destino.rglob("*")):
            if p.is_file():
                arq.write(p, arcname=p.relative_to(destino.parent))
    print("\nEVIDENCIAS:", destino)
    print("ZIP PARA ENVIAR:", arquivo_zip)
    print("PYGAME:", pygame_version)
    print("SUITE ORIGINAL:", resultado["suite_original"])
    print("CASOS LIMITE:", resultado["casos_limite_adicionais"])
    print("REGRESSAO FONTES:", resultado["regressao_fontes"])
    if any(r != 0 for r in [testes["codigo_saida"], limites["codigo_saida"], regressao["codigo_saida"], metricas["codigo_saida"], png["codigo_saida"]]):
        print("ATENCAO: Uma ou mais etapas falharam. Guarde o ZIP e os logs originais.")
        return 1
    if pygame_version == "NAO_INSTALADO":
        print("ATENCAO: faltou o Pygame real; rode novamente no Windows com ele instalado.")
        return 2
    print("Coleta finalizada. Confirme manualmente os criterios e as capturas de jogo real.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
