"""Salva PNGs produzidos pelos renderizadores REAIS do Pygame e da Engine2D.

As cenas são preparadas artificialmente para a coleta visual. As imagens NÃO
comprovam que o usuário chegou a cada tela jogando; essa evidência é manual.
"""
import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

from pathlib import Path
import sys


def gerar(destino):
    import pygame
    from jogos.topdown import dados as lab
    from jogos.defesa_espacial import dados as defesa

    pygame.init()
    destino.mkdir(parents=True, exist_ok=True)
    manifest = []
    try:
        for jogo_nome, dados, engine_mod, direto_mod in [
            ("labirinto", lab, "jogos.topdown.com_engine.jogo", "jogos.topdown.pygame_direto.jogo"),
            ("defesa_espacial", defesa, "jogos.defesa_espacial.com_engine.jogo", "jogos.defesa_espacial.pygame_direto.jogo"),
        ]:
            from importlib import import_module
            superficie = pygame.display.set_mode((dados.LARGURA, dados.ALTURA))
            for tipo, modulo in [("engine", engine_mod), ("pygame_direto", direto_mod)]:
                m = import_module(modulo)
                for cena in ("menu", "jogo", "gameover", "vitoria"):
                    if tipo == "engine":
                        app = m.criar_jogo()
                        app.preparar(cena)
                        if jogo_nome == "defesa_espacial":
                            # A CenaDefesa reinicia os pontos em ao_entrar().
                            # Definir o estado APOS preparar() evita diferencas artificiais.
                            pontos = 120 if cena == "vitoria" else (10 if cena == "gameover" else 0)
                            app.mochila["pontos"] = pontos
                        app.cena.desenhar(superficie)
                    else:
                        app = m.JogoDireto()
                        mudar = app.trocar_cena if jogo_nome == "labirinto" else app.mudar_cena
                        mudar(cena)
                        if jogo_nome == "defesa_espacial":
                            pontos = 120 if cena == "vitoria" else (10 if cena == "gameover" else 0)
                            app.pontos = pontos
                        app.desenhar(superficie)
                    nome = f"{jogo_nome}_{tipo}_{cena}.png"
                    pygame.image.save(superficie, str(destino / nome))
                    manifest.append(nome)
    finally:
        pygame.quit()
    (destino / "LEIA_ME.txt").write_text(
        "Capturas técnicas geradas com o Pygame real por preparação programática das cenas.\n"
        "NÃO demonstram que as condições de vitória/derrota foram alcançadas manualmente.\n"
        "Para comprovar jogabilidade, mantenha também capturas manuais e registros de execução.\n",
        encoding="utf-8",
    )
    return manifest


if __name__ == "__main__":
    raiz = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("evidencias_tcc2") / "capturas_automaticas"
    imagens = gerar(raiz)
    print("Capturas técnicas geradas:", len(imagens), "em", raiz)
