import unittest

from engine2d import Camera, Cena, CenaNaoEncontrada, Jogo, Ator
from tests.auxiliar import DT, criar_mundo, rodar


class Registro(Cena):
    log = []

    def ao_entrar(self):
        Registro.log.append(("entrar", self.nome))

    def ao_sair(self):
        Registro.log.append(("sair", self.nome))


class Menu(Registro):
    nome = "menu"


class Fase(Registro):
    nome = "fase_1"


class TesteCenas(unittest.TestCase):
    def setUp(self):
        Registro.log = []
        self.engine = Jogo()
        self.engine.adicionar_cena("fase_1", Fase)

    def test_cena_inicial_recebe_engine_e_camera(self):
        self.engine.preparar(Menu())
        self.assertIs(self.engine.cena.engine, self.engine)
        self.assertIsInstance(self.engine.cena.camera, Camera)

    def test_troca_acontece_ao_final_do_quadro_sem_encerrar(self):
        self.engine.preparar(Menu())
        self.engine.ir_para("fase_1")
        self.assertEqual(self.engine.cena.nome, "menu")
        self.engine.passo(DT)
        self.assertEqual(self.engine.cena.nome, "fase_1")
        self.assertEqual(Registro.log, [("entrar", "menu"), ("sair", "menu"), ("entrar", "fase_1")])

    def test_fabrica_cria_cena_nova_a_cada_entrada(self):
        self.engine.preparar(Menu())
        self.engine.adicionar_cena("menu", Menu)
        self.engine.ir_para("fase_1")
        self.engine.passo(DT)
        primeira = self.engine.cena
        self.engine.ir_para("menu")
        self.engine.passo(DT)
        self.engine.ir_para("fase_1")
        self.engine.passo(DT)
        self.assertIsNot(self.engine.cena, primeira)

    def test_cena_inexistente_gera_erro_claro(self):
        with self.assertRaises(CenaNaoEncontrada) as ctx:
            self.engine.ir_para("fase_99")
        self.assertIn("fase_1", str(ctx.exception))

    def test_dados_sao_compartilhados_entre_cenas(self):
        self.engine.preparar(Menu())
        self.engine.mochila["pontos"] = 7
        self.engine.ir_para("fase_1")
        self.engine.passo(DT)
        self.assertEqual(self.engine.mochila["pontos"], 7)

    def test_registro_que_nao_e_cena_gera_erro(self):
        self.engine.adicionar_cena("ruim", lambda: 42)
        self.engine.preparar(Menu())
        self.engine.ir_para("ruim")
        with self.assertRaises(TypeError):
            self.engine.passo(DT)


class TesteAtoresNaCena(unittest.TestCase):
    def test_ao_atualizar_da_cena_e_da_ator(self):
        chamadas = []

        class MeuAtor(Ator):
            def ao_atualizar(self, dt):
                chamadas.append("ator")

        class MinhaCena(Cena):
            def ao_atualizar(self, dt):
                chamadas.append("cena")

        engine = Jogo()
        cena = MinhaCena()
        engine.preparar(cena)
        cena.adicionar(MeuAtor())
        rodar(engine, 1)
        self.assertEqual(chamadas, ["ator", "cena"])

    def test_ator_inativa_nao_atualiza(self):
        engine, cena = criar_mundo()
        e = cena.adicionar(Ator())
        e.vx = 100
        e.ativa = False
        rodar(engine, 10)
        self.assertEqual(e.x, 0)

    def test_remover_durante_a_atualizacao_e_seguro(self):
        class Efemera(Ator):
            def ao_atualizar(self, dt):
                self.remover()

        engine, cena = criar_mundo()
        cena.adicionar(Efemera())
        cena.adicionar(Efemera())
        rodar(engine, 2)
        self.assertEqual(cena.atores, [])


class TesteCamera(unittest.TestCase):
    def test_segue_e_centraliza_o_alvo(self):
        cam = Camera(800, 600)
        alvo = Ator(1000, 500, 40, 40)
        cam.seguir(alvo)
        self.assertEqual((cam.x, cam.y), (1020 - 400, 520 - 300))

    def test_respeita_limites_do_mundo(self):
        cam = Camera(800, 600)
        cam.limitar(0, 0, 2000, 1000)
        cam.seguir(Ator(0, 0, 40, 40))
        self.assertEqual((cam.x, cam.y), (0, 0))
        cam.seguir(Ator(1990, 990, 10, 10))
        self.assertEqual((cam.x, cam.y), (1200, 400))

    def test_suavizacao_aproxima_sem_pular(self):
        cam = Camera(800, 600)
        alvo = Ator(0, 0, 40, 40)
        cam.seguir(alvo, suavizacao=5)
        alvo.x = 1000
        inicio = cam.x
        cam.atualizar(DT)
        meta = alvo.centro_x - 400
        self.assertTrue(inicio < cam.x < meta)

    def test_camera_acompanha_na_cena(self):
        engine, cena = criar_mundo()
        jogador = cena.adicionar(Ator(0, 0, 40, 40)).andar(velocidade=200)
        cena.camera.seguir(jogador)
        rodar(engine, 60, {"direita"})
        self.assertAlmostEqual(cena.camera.x, jogador.centro_x - 400, delta=0.01)
