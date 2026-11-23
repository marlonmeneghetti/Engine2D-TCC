"""Regressão para cache de fontes ao executar dois jogos na mesma sessão Python."""

import importlib.util
import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


@unittest.skipUnless(importlib.util.find_spec("pygame") is not None, "Pygame não instalado")
class TesteReinicioFontes(unittest.TestCase):
    def test_cache_recriado_apos_segunda_inicializacao(self):
        from engine2d import Texto
        from jogos.topdown.com_engine.jogo import criar_jogo

        primeiro = criar_jogo()
        primeiro.iniciar("jogo", max_quadros=2)
        self.assertIn(28, Texto._fontes)
        fonte_anterior = Texto._fontes[28]

        segundo = criar_jogo()
        segundo.iniciar("jogo", max_quadros=2)
        self.assertIn(28, Texto._fontes)
        self.assertIsNot(Texto._fontes[28], fonte_anterior)
