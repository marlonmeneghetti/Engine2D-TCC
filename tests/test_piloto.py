import os
import unittest

from exemplos.piloto import criar_engine
from tests.auxiliar import rodar


class TestePilotoSemJanela(unittest.TestCase):
    """Fluxo completo da aplicação-piloto, sem abrir janela."""

    def setUp(self):
        self.engine = criar_engine()
        self.engine.preparar("menu")

    def test_menu_vai_para_a_fase_ao_apertar_enter(self):
        rodar(self.engine, 2, {"enter"})
        self.assertEqual(type(self.engine.cena).__name__, "Fase")

    def test_jogador_pousa_e_coleta_moeda(self):
        rodar(self.engine, 2, {"enter"})
        fase = self.engine.cena
        rodar(self.engine, 90)
        self.assertTrue(fase.jogador.no_chao)
        moeda = fase.grupo("moedas")[0]
        fase.jogador.x, fase.jogador.y = moeda.x, moeda.y
        rodar(self.engine, 1)
        self.assertEqual(self.engine.mochila["moedas"], 1)
        self.assertNotIn(moeda, fase.grupo("moedas"))

    def test_esc_volta_ao_menu_e_fase_reinicia_limpa(self):
        rodar(self.engine, 2, {"enter"})
        rodar(self.engine, 2, {"esc"})
        self.assertEqual(type(self.engine.cena).__name__, "Menu")
        rodar(self.engine, 2, {"enter"})
        self.assertEqual(len(self.engine.cena.grupo("moedas")), 5)

    def test_camera_nao_sai_do_mundo(self):
        rodar(self.engine, 2, {"enter"})
        rodar(self.engine, 600, {"direita"})
        cam = self.engine.cena.camera
        self.assertLessEqual(cam.x, 2000 - 800)
        self.assertGreaterEqual(cam.x, 0)


@unittest.skipUnless(
    __import__("importlib").util.find_spec("pygame"), "pygame não instalado"
)
class TesteComPygameReal(unittest.TestCase):
    """Executa o ciclo real (janela, desenho, texto, teclado) com driver de vídeo 'dummy'."""

    def setUp(self):
        os.environ["SDL_VIDEODRIVER"] = "dummy"
        os.environ["SDL_AUDIODRIVER"] = "dummy"

    def test_executa_60_quadros_do_menu(self):
        criar_engine().iniciar("menu", max_quadros=60)

    def test_executa_fase_desenhando_tudo(self):
        engine = criar_engine()
        engine.mochila["moedas"] = 0
        engine.iniciar("fase", max_quadros=60)

    def test_leitura_de_teclado_real(self):
        import pygame

        from engine2d.entrada import ler_teclado_pygame

        pygame.init()
        pygame.display.set_mode((100, 100))
        self.assertIsInstance(ler_teclado_pygame(), set)
        pygame.quit()
