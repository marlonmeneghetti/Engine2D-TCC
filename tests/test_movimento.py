import math
import unittest

from engine2d import Ator
from tests.auxiliar import DT, criar_mundo, rodar


class TesteMovimento(unittest.TestCase):
    def setUp(self):
        self.engine, self.cena = criar_mundo()
        self.jogador = self.cena.adicionar(Ator(100, 100, 32, 32))
        self.jogador.andar(velocidade=200)

    def test_move_para_a_direita(self):
        rodar(self.engine, 60, {"direita"})
        self.assertAlmostEqual(self.jogador.x, 300, delta=1)
        self.assertAlmostEqual(self.jogador.y, 100)

    def test_move_nas_quatro_direcoes(self):
        for tecla, eixo, sinal in [("esquerda", "x", -1), ("cima", "y", -1), ("baixo", "y", 1)]:
            antes = getattr(self.jogador, eixo)
            rodar(self.engine, 10, {tecla})
            self.assertEqual(math.copysign(1, getattr(self.jogador, eixo) - antes), sinal, tecla)

    def test_wasd_tambem_funciona_por_padrao(self):
        rodar(self.engine, 30, {"d"})
        self.assertGreater(self.jogador.x, 100)

    def test_so_setas_ignora_wasd(self):
        self.jogador.andar(velocidade=200, teclas="setas")
        rodar(self.engine, 30, {"d"})
        self.assertEqual(self.jogador.x, 100)

    def test_para_quando_solta_a_tecla(self):
        rodar(self.engine, 10, {"direita"})
        x = self.jogador.x
        rodar(self.engine, 10)
        self.assertEqual(self.jogador.x, x)

    def test_diagonal_nao_e_mais_rapida(self):
        rodar(self.engine, 60, {"direita", "baixo"})
        distancia = math.hypot(self.jogador.x - 100, self.jogador.y - 100)
        self.assertAlmostEqual(distancia, 200, delta=2)

    def test_chamar_duas_vezes_substitui_o_comportamento(self):
        self.jogador.andar(velocidade=50)
        self.assertEqual(len(self.jogador.componentes), 1)
        rodar(self.engine, 60, {"direita"})
        self.assertAlmostEqual(self.jogador.x, 150, delta=1)

    def test_limitar_a_mantem_dentro_da_regiao(self):
        self.jogador.limitar_a(0, 0, 800, 600)
        rodar(self.engine, 300, {"direita", "baixo"})
        self.assertEqual(self.jogador.direita, 800)
        self.assertEqual(self.jogador.base, 600)

    def test_ator_fora_de_cena_gera_erro_claro(self):
        solta = Ator().andar()
        with self.assertRaises(RuntimeError):
            solta.atualizar(DT)
