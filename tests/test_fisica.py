import unittest

from engine2d import Ator
from tests.auxiliar import criar_mundo, rodar


class TestePlataforma(unittest.TestCase):
    def setUp(self):
        self.engine, self.cena = criar_mundo()
        self.chao = self.cena.adicionar(Ator(0, 500, 800, 20), grupo="plataformas")
        self.jogador = self.cena.adicionar(Ator(100, 300, 32, 32))
        self.jogador.modo_plataforma(gravidade=900, salto=500).bater_em(self.cena.grupo("plataformas"))

    def test_gravidade_atua_enquanto_nao_esta_apoiado(self):
        rodar(self.engine, 10)
        self.assertGreater(self.jogador.y, 300)
        self.assertFalse(self.jogador.no_chao)

    def test_pousa_no_chao_e_fica_parado(self):
        rodar(self.engine, 180)
        self.assertEqual(self.jogador.base, 500)
        self.assertTrue(self.jogador.no_chao)
        y = self.jogador.y
        rodar(self.engine, 60)
        self.assertEqual(self.jogador.y, y)

    def test_salta_somente_no_chao(self):
        rodar(self.engine, 10)
        self.assertFalse(self.jogador.no_chao)
        rodar(self.engine, 1, {"espaco"})
        self.assertGreater(self.jogador.vy, 0)

    def test_salto_atinge_altura_esperada_e_volta_ao_chao(self):
        rodar(self.engine, 180)
        rodar(self.engine, 1, {"espaco"})
        topo = self.jogador.y
        for _ in range(120):
            rodar(self.engine, 1)
            topo = min(topo, self.jogador.y)
        altura = 500 - 32 - topo
        self.assertAlmostEqual(altura, 500**2 / (2 * 900), delta=10)
        self.assertEqual(self.jogador.base, 500)

    def test_movimento_lateral_na_plataforma(self):
        rodar(self.engine, 180)
        x = self.jogador.x
        rodar(self.engine, 30, {"direita"})
        self.assertAlmostEqual(self.jogador.x, x + 100, delta=1)
        self.assertTrue(self.jogador.no_chao)

    def test_bate_a_cabeca_no_teto(self):
        self.cena.adicionar(Ator(0, 400, 800, 20), grupo="plataformas")
        self.jogador.y = 500 - 32
        rodar(self.engine, 5)
        self.assertTrue(self.jogador.no_chao)
        rodar(self.engine, 1, {"espaco"})
        topo = self.jogador.y
        for _ in range(30):
            rodar(self.engine, 1)
            topo = min(topo, self.jogador.y)
        self.assertEqual(topo, 420)

    def test_velocidade_de_queda_e_limitada(self):
        self.jogador.y = -100000
        rodar(self.engine, 120)
        self.assertLessEqual(self.jogador.vy, 1200)
