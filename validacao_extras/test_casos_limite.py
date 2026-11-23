"""Casos-limite adicionais do Defesa Espacial para as duas versões.

Estes testes NÃO modificam a API nem os jogos. Executar separadamente da
suíte histórica de 125 testes para manter aquela linha de base identificável.
Sem pygame, os testes da implementação direta são marcados como ignorados.
"""

import importlib.util
import unittest

from jogos.defesa_espacial import dados as d
from tests.test_defesa_espacial import AdaptadorDireto, AdaptadorEngine

TEM_PYGAME = importlib.util.find_spec("pygame") is not None


class CasosLimite:
    def criar(self):
        raise NotImplementedError

    def partida(self):
        app = self.criar()
        app.passo(1, {"enter"}, dt=0)
        self.assertEqual(app.cena, "jogo")
        return app

    def test_cl01_limites_exatos_da_nave(self):
        app = self.partida()
        app.colocar_nave(0)
        app.passo(1, {"a"}, dt=1 / 60)
        self.assertAlmostEqual(app.posicao[0], 0, places=6)
        app.colocar_nave(d.LARGURA - d.NAVE_LARGURA)
        app.passo(1, {"d"}, dt=1 / 60)
        self.assertAlmostEqual(app.posicao[0], d.LARGURA - d.NAVE_LARGURA, places=6)

    def test_cl02_projetil_some_na_borda_exata(self):
        app = self.partida()
        app.colocar_tiro(10, -d.PROJETIL_ALTURA)
        app.passo(1, dt=0)
        self.assertEqual(len(app.projeteis), 0)
        app.colocar_tiro(10, -d.PROJETIL_ALTURA + 0.5)
        app.passo(1, dt=0)
        self.assertEqual(len(app.projeteis), 1)

    def test_cl03_encostar_lateralmente_nao_elimina_inimigo(self):
        app = self.partida()
        app.colocar_tiro(d.FORMACAO[0][0] + d.INIMIGO_LARGURA, d.FORMACAO[0][1] + 5)
        app.passo(1, dt=0)
        self.assertEqual(len(app.inimigos), 12)
        self.assertEqual(app.pontos, 0)

    def test_cl04_sobrepor_um_pixel_elimina_inimigo(self):
        app = self.partida()
        app.colocar_tiro(d.FORMACAO[0][0] + d.INIMIGO_LARGURA - 1, d.FORMACAO[0][1] + 5)
        app.passo(1, dt=0)
        self.assertEqual(len(app.inimigos), 11)
        self.assertEqual(app.pontos, 10)

    def test_cl05_encostar_na_nave_sem_sobrepor_nao_e_derrota(self):
        app = self.partida()
        app.colocar_inimigo(0, d.NAVE_INICIO[0], d.NAVE_INICIO[1] - d.INIMIGO_ALTURA)
        app.passo(1, dt=0)
        self.assertEqual(app.cena, "jogo")
        app.colocar_inimigo(0, d.NAVE_INICIO[0], d.NAVE_INICIO[1] - d.INIMIGO_ALTURA + 1)
        app.passo(1, dt=0)
        self.assertEqual(app.cena, "gameover")

    def test_cl06_linha_de_derrota_antes_e_no_limiar(self):
        app = self.partida()
        app.colocar_inimigo(0, 20, d.LINHA_DERROTA - d.INIMIGO_ALTURA - 1)
        app.passo(1, dt=0)
        self.assertEqual(app.cena, "jogo")
        app.colocar_inimigo(0, 20, d.LINHA_DERROTA - d.INIMIGO_ALTURA)
        app.passo(1, dt=0)
        self.assertEqual(app.cena, "gameover")

    def test_cl07_dois_projeteis_no_mesmo_inimigo_contam_um_ponto_so(self):
        app = self.partida()
        x, y = d.FORMACAO[0]
        app.colocar_tiro(x + 5, y + 5)
        app.colocar_tiro(x + 8, y + 5)
        app.passo(1, dt=0)
        self.assertEqual(len(app.inimigos), 11)
        self.assertEqual(app.pontos, 10)

    def test_cl08_vitoria_tem_prioridade_sobre_esc(self):
        app = self.partida()
        app.preparar_vitoria()
        app.passo(1, {"esc"}, dt=0)
        self.assertEqual(app.cena, "vitoria")
        self.assertEqual(app.pontos, 120)


class TesteCasosLimiteEngine(CasosLimite, unittest.TestCase):
    def criar(self):
        return AdaptadorEngine()


@unittest.skipUnless(TEM_PYGAME, "Pygame real não está instalado; verificar no Windows")
class TesteCasosLimiteDireto(CasosLimite, unittest.TestCase):
    def criar(self):
        return AdaptadorDireto()


if __name__ == "__main__":
    unittest.main(verbosity=2)
