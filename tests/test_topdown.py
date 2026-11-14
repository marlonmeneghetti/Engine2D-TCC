"""Critérios de aceitação do Labirinto (jogos/topdown/ESPECIFICACAO.md).

Os mesmos testes rodam contra a versão com Engine2D e a versão em Pygame direto, por meio de
adaptadores. A versão direta exige Pygame instalado (usa pygame.Rect).
"""

import importlib.util
import math
import os
import types
import unittest
from collections import defaultdict

from jogos.topdown import dados as d
from tests.auxiliar import DT

TEM_PYGAME = importlib.util.find_spec("pygame") is not None
MOEDAS_TODAS = len(d.MOEDAS)


class AdaptadorEngine:
    NOMES_CENAS = {"CenaMenu": "menu", "CenaLabirinto": "jogo", "CenaFimDeJogo": "gameover", "CenaVitoria": "vitoria"}

    def __init__(self):
        from jogos.topdown.com_engine.jogo import criar_jogo

        self.jogo = criar_jogo()
        self.jogo.preparar("menu")

    def passo(self, quadros=1, teclas=()):
        for _ in range(quadros):
            self.jogo.entrada.atualizar(set(teclas))
            self.jogo.passo(DT)

    def apertar(self, tecla):
        self.passo(1, {tecla})
        self.passo(1)

    @property
    def cena(self):
        return self.NOMES_CENAS[type(self.jogo.cena).__name__]

    @property
    def posicao(self):
        return self.jogo.cena.jogador.x, self.jogo.cena.jogador.y

    def colocar(self, x, y):
        self.jogo.cena.jogador.x, self.jogo.cena.jogador.y = x, y

    @property
    def coletadas(self):
        return self.jogo.mochila["moedas"]

    @property
    def moedas_restantes(self):
        return len(self.jogo.cena.grupo("moedas"))

    @property
    def inimigos(self):
        return [(i.x, i.y) for i in self.jogo.cena.grupo("inimigos")]


class AdaptadorDireto:
    def __init__(self):
        import pygame

        from jogos.topdown.pygame_direto.jogo import JogoDireto

        self.codigos = {
            "enter": pygame.K_RETURN, "esc": pygame.K_ESCAPE, "direita": pygame.K_RIGHT,
            "esquerda": pygame.K_LEFT, "cima": pygame.K_UP, "baixo": pygame.K_DOWN,
            "w": pygame.K_w, "a": pygame.K_a, "s": pygame.K_s, "d": pygame.K_d,
        }
        self.jogo = JogoDireto()

    def passo(self, quadros=1, teclas=()):
        pressionadas = defaultdict(bool)
        for nome in teclas:
            pressionadas[self.codigos[nome]] = True
        for _ in range(quadros):
            self.jogo.atualizar(DT, pressionadas)

    def apertar(self, tecla):
        self.jogo.tecla_apertada(self.codigos[tecla])
        self.passo(1)

    @property
    def cena(self):
        return self.jogo.cena

    @property
    def posicao(self):
        return self.jogo.jogador_x, self.jogo.jogador_y

    def colocar(self, x, y):
        self.jogo.jogador_x, self.jogo.jogador_y = x, y

    @property
    def coletadas(self):
        return self.jogo.coletadas

    @property
    def moedas_restantes(self):
        return len(self.jogo.moedas)

    @property
    def inimigos(self):
        return [(i["x"], i["y"]) for i in self.jogo.inimigos]


class Criterios:
    """Cada método test_* é um critério de aceitação; subclasses definem `criar`."""

    def criar(self):
        raise NotImplementedError

    def partida(self):
        jogo = self.criar()
        jogo.apertar("enter")
        return jogo

    def vencer(self, jogo):
        for x, y in d.MOEDAS:
            jogo.colocar(x, y)
            jogo.passo(1)
        jogo.colocar(d.SAIDA[0], d.SAIDA[1])
        jogo.passo(1)

    def test_c1_menu_enter_inicia_o_jogo(self):
        jogo = self.criar()
        self.assertEqual(jogo.cena, "menu")
        jogo.apertar("enter")
        self.assertEqual(jogo.cena, "jogo")
        self.assertEqual(jogo.posicao, d.JOGADOR_INICIO)

    def test_c2_move_nas_quatro_direcoes_a_200_px_por_segundo(self):
        x0, y0 = d.JOGADOR_INICIO
        for tecla, esperado in [("direita", (x0 + 40, y0)), ("baixo", (x0, y0 + 40)),
                                ("esquerda", (x0 - 20, y0)), ("cima", (x0, y0 - 20))]:
            jogo = self.partida()
            jogo.passo(12 if tecla in ("direita", "baixo") else 6, {tecla})
            self.assertAlmostEqual(jogo.posicao[0], esperado[0], delta=1, msg=tecla)
            self.assertAlmostEqual(jogo.posicao[1], esperado[1], delta=1, msg=tecla)

    def test_c2_wasd_tambem_funciona(self):
        jogo = self.partida()
        jogo.passo(12, {"d"})
        self.assertAlmostEqual(jogo.posicao[0], d.JOGADOR_INICIO[0] + 40, delta=1)

    def test_c3_diagonal_nao_e_mais_rapida(self):
        jogo = self.partida()
        jogo.passo(18, {"direita", "baixo"})
        distancia = math.hypot(jogo.posicao[0] - d.JOGADOR_INICIO[0], jogo.posicao[1] - d.JOGADOR_INICIO[1])
        self.assertAlmostEqual(distancia, 60, delta=1)

    def test_c4_paredes_bloqueiam(self):
        for tecla, eixo, limite in [("esquerda", 0, 20), ("cima", 1, 20), ("direita", 0, 150 - d.JOGADOR)]:
            jogo = self.partida()
            jogo.passo(120, {tecla})
            self.assertAlmostEqual(jogo.posicao[eixo], limite, delta=0.01, msg=tecla)

    def test_c5_desliza_ao_longo_da_parede(self):
        jogo = self.partida()
        jogo.passo(60, {"direita", "baixo"})
        self.assertAlmostEqual(jogo.posicao[0], 150 - d.JOGADOR, delta=0.01)
        self.assertGreater(jogo.posicao[1], 150)

    def test_c6_moeda_some_e_contador_sobe(self):
        jogo = self.partida()
        self.assertEqual((jogo.coletadas, jogo.moedas_restantes), (0, MOEDAS_TODAS))
        jogo.colocar(*d.MOEDAS[0])
        jogo.passo(1)
        self.assertEqual((jogo.coletadas, jogo.moedas_restantes), (1, MOEDAS_TODAS - 1))

    def test_c7_inimigo_mata_e_enter_reinicia_limpo(self):
        jogo = self.partida()
        jogo.colocar(*d.MOEDAS[0])
        jogo.passo(1)
        jogo.colocar(*jogo.inimigos[0])
        jogo.passo(1)
        self.assertEqual(jogo.cena, "gameover")
        jogo.apertar("enter")
        self.assertEqual(jogo.cena, "jogo")
        self.assertEqual((jogo.coletadas, jogo.moedas_restantes), (0, MOEDAS_TODAS))
        self.assertEqual(jogo.posicao, d.JOGADOR_INICIO)

    def test_c8_saida_exige_todas_as_moedas(self):
        jogo = self.partida()
        jogo.colocar(d.SAIDA[0], d.SAIDA[1])
        jogo.passo(2)
        self.assertEqual(jogo.cena, "jogo")
        self.vencer(jogo)
        self.assertEqual(jogo.cena, "vitoria")

    def test_c9_esc_volta_ao_menu(self):
        jogo = self.partida()
        jogo.apertar("esc")
        self.assertEqual(jogo.cena, "menu")

    def test_c10_inimigos_patrulham_e_invertem_nos_limites(self):
        jogo = self.partida()
        topo, base = d.INIMIGOS[0][2], d.INIMIGOS[0][3]
        ys = []
        for _ in range(600):
            jogo.passo(1)
            ys.append(jogo.inimigos[0][1])
        self.assertEqual(jogo.cena, "jogo")
        self.assertLessEqual(min(ys), topo + 3)
        self.assertGreaterEqual(max(ys) + d.INIMIGO, base - 3)
        self.assertGreaterEqual(min(ys), topo - 3)
        self.assertLessEqual(max(ys) + d.INIMIGO, base + 3)

    def test_c11_vitoria_enter_volta_ao_menu(self):
        jogo = self.partida()
        self.vencer(jogo)
        jogo.apertar("enter")
        self.assertEqual(jogo.cena, "menu")


class TesteLabirintoComEngine(Criterios, unittest.TestCase):
    def criar(self):
        return AdaptadorEngine()


@unittest.skipUnless(TEM_PYGAME, "pygame não instalado")
class TesteLabirintoPygameDireto(Criterios, unittest.TestCase):
    def criar(self):
        return AdaptadorDireto()


@unittest.skipUnless(TEM_PYGAME, "pygame não instalado")
class TesteEquivalenciaEntreAsVersoes(unittest.TestCase):
    """Mesmo roteiro de teclas nas duas versões: cena e posição devem coincidir quadro a quadro."""

    ROTEIRO = [{"direita"}, {"direita", "baixo"}, {"baixo"}, {"esquerda", "baixo"}, {"cima"}, set(),
               {"direita"}, {"cima", "direita"}, {"esquerda"}, {"baixo", "direita"}]

    def comparar(self, quadros_por_passo, ciclos):
        a, b = AdaptadorEngine(), AdaptadorDireto()
        a.apertar("enter")
        b.apertar("enter")
        for ciclo in range(ciclos):
            teclas = self.ROTEIRO[ciclo % len(self.ROTEIRO)]
            for _ in range(quadros_por_passo):
                a.passo(1, teclas)
                b.passo(1, teclas)
                self.assertEqual(a.cena, b.cena, f"ciclo {ciclo}")
                if a.cena != "jogo":
                    return
                self.assertAlmostEqual(a.posicao[0], b.posicao[0], delta=1, msg=f"x, ciclo {ciclo}")
                self.assertAlmostEqual(a.posicao[1], b.posicao[1], delta=1, msg=f"y, ciclo {ciclo}")
                self.assertEqual(a.coletadas, b.coletadas)

    def test_roteiro_curto(self):
        self.comparar(quadros_por_passo=10, ciclos=30)

    def test_roteiro_longo(self):
        self.comparar(quadros_por_passo=25, ciclos=60)


@unittest.skipUnless(TEM_PYGAME, "pygame não instalado")
class TesteExecucaoRealDasDuasVersoes(unittest.TestCase):
    """Ciclo completo (janela, desenho, texto) com driver de vídeo 'dummy'."""

    def setUp(self):
        import pygame

        os.environ["SDL_VIDEODRIVER"] = "dummy"
        os.environ["SDL_AUDIODRIVER"] = "dummy"
        self.pygame, self.original = pygame, pygame.event.get
        chamadas = {"n": 0}

        def falso():
            chamadas["n"] += 1
            return [types.SimpleNamespace(type=pygame.QUIT)] if chamadas["n"] > 45 else []

        pygame.event.get = falso

    def tearDown(self):
        self.pygame.event.get = self.original

    def test_com_engine(self):
        from jogos.topdown.com_engine.jogo import criar_jogo

        criar_jogo().iniciar("jogo")

    def test_pygame_direto(self):
        from jogos.topdown.pygame_direto.jogo import JogoDireto

        jogo = JogoDireto()
        jogo.trocar_cena("jogo")
        jogo.executar()
