import unittest

from engine2d import Ator
from tests.auxiliar import criar_mundo, rodar


class TesteColisao(unittest.TestCase):
    def setUp(self):
        self.engine, self.cena = criar_mundo()
        self.parede = self.cena.adicionar(Ator(200, 0, 20, 600), grupo="paredes")
        self.jogador = self.cena.adicionar(Ator(100, 100, 32, 32))
        self.jogador.andar(velocidade=200).bater_em(self.cena.grupo("paredes"))

    def test_nao_atravessa_parede(self):
        rodar(self.engine, 300, {"direita"})
        self.assertEqual(self.jogador.direita, 200)

    def test_desliza_ao_longo_da_parede_na_diagonal(self):
        y = self.jogador.y
        rodar(self.engine, 60, {"direita", "baixo"})
        self.assertEqual(self.jogador.direita, 200)
        self.assertGreater(self.jogador.y, y)

    def test_bloqueia_pela_esquerda(self):
        self.jogador.x = 300
        rodar(self.engine, 300, {"esquerda"})
        self.assertEqual(self.jogador.x, 220)

    def test_sem_bater_em_atravessa(self):
        livre = self.cena.adicionar(Ator(100, 300, 32, 32))
        livre.andar(velocidade=200)
        rodar(self.engine, 120, {"direita"})
        self.assertGreater(livre.x, 220)

    def test_objeto_rapido_nao_atravessa_parede_fina(self):
        fina = self.cena.adicionar(Ator(600, 0, 2, 600), grupo="paredes")
        rapido = self.cena.adicionar(Ator(400, 300, 10, 10))
        rapido.bater_em(fina)
        rapido.vx = 5000
        for _ in range(5):
            rapido.atualizar(0.05)
        self.assertEqual(rapido.direita, 600)

    def test_grupo_e_dinamico_e_ator_removida_deixa_de_bloquear(self):
        self.parede.remover()
        self.assertNotIn(self.parede, self.cena.grupo("paredes"))
        rodar(self.engine, 120, {"direita"})
        self.assertGreater(self.jogador.x, 220)

    def test_encostando_em_e_colide_com(self):
        moeda = self.cena.adicionar(Ator(110, 110, 10, 10), grupo="moedas")
        self.assertTrue(self.jogador.colide_com(moeda))
        self.assertEqual(self.jogador.encostando_em(self.cena.grupo("moedas")), [moeda])
        moeda.ativa = False
        self.assertEqual(self.jogador.encostando_em(self.cena.grupo("moedas")), [])

    def test_encostar_nao_conta_como_sobreposicao(self):
        a = Ator(0, 0, 10, 10)
        b = Ator(10, 0, 10, 10)
        self.assertFalse(a.colide_com(b))
