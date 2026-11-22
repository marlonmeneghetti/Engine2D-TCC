"""Verificações para os critérios do Defesa Espacial (ESPECIFICACAO.md).

Os mesmos testes são executados nas duas implementações quando Pygame está
instalado. Sem ele, apenas os testes da Engine2D podem ser executados.
"""

import importlib.util
import unittest
from collections import defaultdict

from jogos.defesa_espacial import dados as d
from tests.auxiliar import DT

TEM_PYGAME = importlib.util.find_spec("pygame") is not None


class AdaptadorEngine:
    NOMES = {"CenaMenu": "menu", "CenaDefesa": "jogo", "CenaGameOver": "gameover", "CenaVitoria": "vitoria"}

    def __init__(self):
        from jogos.defesa_espacial.com_engine.jogo import criar_jogo
        self.jogo = criar_jogo()
        self.jogo.preparar("menu")

    def passo(self, quadros=1, teclas=(), dt=DT):
        for _ in range(quadros):
            self.jogo.entrada.atualizar(set(teclas))
            self.jogo.passo(dt)

    @property
    def cena(self):
        return self.NOMES[type(self.jogo.cena).__name__]

    @property
    def estado(self):
        return self.jogo.cena

    @property
    def posicao(self):
        return (self.estado.nave.x, self.estado.nave.y)

    @property
    def inimigos(self):
        return self.estado.grupo("inimigos")

    @property
    def projeteis(self):
        return self.estado.grupo("projeteis")

    @property
    def pontos(self):
        return self.jogo.mochila["pontos"]

    @property
    def direcao(self):
        return self.estado.direcao

    def orientar(self, direcao):
        self.estado.direcao = direcao
        for i in self.inimigos:
            i.vx = direcao * d.VEL_INIMIGO

    def colocar_inimigo(self, index, x=None, y=None):
        inimigo = self.inimigos[index]
        if x is not None:
            inimigo.x = x
        if y is not None:
            inimigo.y = y

    def colocar_nave(self, x, y=None):
        self.estado.nave.x = x
        if y is not None:
            self.estado.nave.y = y

    def eliminar_colunas(self, colunas):
        for i in list(self.inimigos):
            if d.FORMACAO.index((round(i.x), round(i.y))) % 4 in colunas:
                i.remover()

    def preparar_vitoria(self):
        from engine2d import Ator
        for i in list(self.inimigos):
            tiro = self.estado.adicionar(Ator(i.x + 4, i.y + 10, d.PROJETIL_LARGURA,
                                             d.PROJETIL_ALTURA), grupo="projeteis")
            tiro.vy = -d.VEL_PROJETIL

    def colocar_tiro(self, x, y):
        from engine2d import Ator
        t = self.estado.adicionar(Ator(x, y, d.PROJETIL_LARGURA,
                                      d.PROJETIL_ALTURA), grupo="projeteis")
        t.vy = -d.VEL_PROJETIL
        return t

    def registrar_disparos(self):
        momento = []
        original = self.estado.disparar
        self.estado.disparar = lambda: (momento.append(True), original())
        return momento

    def pontos_finais_texto(self):
        from engine2d import Texto
        return [a.texto for a in self.estado.atores if isinstance(a, Texto)]


class AdaptadorDireto:
    def __init__(self):
        import pygame
        from jogos.defesa_espacial.pygame_direto.jogo import JogoDireto
        self.pygame = pygame
        self.jogo = JogoDireto()
        self.codigos = {k: getattr(pygame, v) for k, v in {
            "enter": "K_RETURN", "esc": "K_ESCAPE", "espaco": "K_SPACE",
            "a": "K_a", "d": "K_d", "w": "K_w", "s": "K_s",
            "esquerda": "K_LEFT", "direita": "K_RIGHT", "cima": "K_UP", "baixo": "K_DOWN",
        }.items()}

    def passo(self, quadros=1, teclas=(), dt=DT):
        estado = defaultdict(bool)
        for nome in teclas:
            estado[self.codigos[nome]] = True
        for _ in range(quadros):
            self.jogo.atualizar(dt, estado)

    @property
    def cena(self):
        return self.jogo.cena

    @property
    def estado(self):
        return self.jogo

    @property
    def posicao(self):
        return (self.jogo.nave_x, self.jogo.nave_y)

    @property
    def inimigos(self):
        return self.jogo.inimigos

    @property
    def projeteis(self):
        return self.jogo.projeteis

    @property
    def pontos(self):
        return self.jogo.pontos

    @property
    def direcao(self):
        return self.jogo.direcao

    def orientar(self, direcao):
        self.jogo.direcao = direcao

    def colocar_inimigo(self, index, x=None, y=None):
        inimigo = self.inimigos[index]
        if x is not None:
            inimigo["x"] = x
        if y is not None:
            inimigo["y"] = y

    def colocar_nave(self, x, y=None):
        self.jogo.nave_x = x
        if y is not None:
            self.jogo.nave_y = y

    def eliminar_colunas(self, colunas):
        self.jogo.inimigos = [i for pos, i in enumerate(self.inimigos) if pos % 4 not in colunas]

    def preparar_vitoria(self):
        for i in self.inimigos:
            self.colocar_tiro(i["x"] + 4, i["y"] + 10)

    def colocar_tiro(self, x, y):
        t = {"x": x, "y": y}
        self.projeteis.append(t)
        return t

    def registrar_disparos(self):
        momento = []
        original = self.jogo.disparar
        self.jogo.disparar = lambda: (momento.append(True), original())
        return momento

    def pontos_finais_texto(self):
        return [f"Pontos finais: {self.pontos}"]


def xy_inimigo(inimigo):
    if isinstance(inimigo, dict):
        return inimigo["x"], inimigo["y"]
    return inimigo.x, inimigo.y


def xy_tiro(tiro):
    if isinstance(tiro, dict):
        return tiro["x"], tiro["y"]
    return tiro.x, tiro.y


class Criterios:
    def criar(self):
        raise NotImplementedError

    def partida(self):
        jogo = self.criar()
        jogo.passo(1, {"enter"})
        self.assertEqual(jogo.cena, "jogo")
        return jogo

    def test_ca01_ca02_menu_e_partida(self):
        jogo = self.criar()
        self.assertEqual(jogo.cena, "menu")
        jogo.passo(1, {"enter"})
        self.assertEqual(jogo.cena, "jogo")
        self.assertEqual(jogo.posicao, d.NAVE_INICIO)
        self.assertEqual(len(jogo.inimigos), 12)
        self.assertEqual([xy_inimigo(i) for i in jogo.inimigos], d.FORMACAO)
        self.assertEqual(len(jogo.projeteis), 0)
        self.assertEqual(jogo.pontos, 0)

    def test_ca03_04_teclas_horizontais(self):
        for tecla, quadros, esperado in [
            ("d", 60, 260), ("direita", 60, 260),
            ("a", 30, -130), ("esquerda", 30, -130),
        ]:
            jogo = self.partida()
            jogo.passo(quadros, {tecla})
            self.assertAlmostEqual(jogo.posicao[0], d.NAVE_INICIO[0] + esperado, delta=1, msg=tecla)

    def test_ca05_limites_nave(self):
        jogo = self.partida()
        jogo.passo(300, {"d"})
        self.assertAlmostEqual(jogo.posicao[0], 752, delta=1)
        jogo.passo(600, {"a"})
        self.assertAlmostEqual(jogo.posicao[0], 0, delta=1)

    def test_ca06_07_verticais_e_opostas(self):
        for teclas in ({"w", "s", "cima", "baixo"}, {"a", "d"}, {"esquerda", "direita"}):
            jogo = self.partida()
            jogo.passo(30, teclas)
            self.assertEqual(jogo.posicao, d.NAVE_INICIO)

    def test_ca08_tiro_inicial(self):
        jogo = self.partida()
        jogo.passo(1, {"espaco"})
        self.assertEqual(len(jogo.projeteis), 1)
        self.assertAlmostEqual(xy_tiro(jogo.projeteis[0])[0], d.NAVE_INICIO[0] + 21)
        self.assertAlmostEqual(xy_tiro(jogo.projeteis[0])[1], d.NAVE_INICIO[1] - 16)

    def test_ca09_disparo_continuo(self):
        jogo = self.partida()
        disparos = jogo.registrar_disparos()
        momentos = []
        for quadro in range(1, 121):
            antes = len(disparos)
            jogo.passo(1, {"espaco"})
            if len(disparos) > antes:
                momentos.append(quadro)
        self.assertEqual(momentos, [1, 22, 43, 64, 85, 106])

    def test_ca10_intervalo_nao_permite_disparo_rapido(self):
        jogo = self.partida()
        disparos = jogo.registrar_disparos()
        jogo.passo(1, {"espaco"})
        jogo.passo(3)
        jogo.passo(1, {"espaco"})
        self.assertEqual(len(disparos), 1)

    def test_ca11_movimento_projetil(self):
        jogo = self.partida()
        tiro = jogo.colocar_tiro(10, 540)
        jogo.passo(60)
        # O projétil ainda não saiu da tela.
        self.assertAlmostEqual(xy_tiro(tiro)[1], 120, delta=1)

    def test_ca12_saida_do_projetil(self):
        jogo = self.partida()
        jogo.colocar_tiro(10, -d.PROJETIL_ALTURA + 1)
        jogo.passo(1)
        self.assertEqual(len(jogo.projeteis), 0)
        self.assertEqual(jogo.pontos, 0)

    def test_ca13_14_impacto_e_nao_impacto(self):
        jogo = self.partida()
        jogo.colocar_tiro(500, 130)
        jogo.passo(1)
        self.assertEqual((len(jogo.inimigos), jogo.pontos), (12, 0))
        i = jogo.inimigos[0]
        x, y = xy_inimigo(i)
        jogo.colocar_tiro(x + 5, y + 10)
        jogo.passo(1)
        self.assertEqual((len(jogo.inimigos), jogo.pontos), (11, 10))

    def test_ca15_inimigos_movem_juntos(self):
        jogo = self.partida()
        iniciais = [xy_inimigo(i) for i in jogo.inimigos]
        jogo.passo(60)
        for (x, y), i in zip(iniciais, jogo.inimigos):
            xf, yf = xy_inimigo(i)
            self.assertAlmostEqual(xf - x, 100, delta=1)
            self.assertAlmostEqual(yf - y, 0, delta=1)

    def test_ca16_17_inversao_dos_dois_lados(self):
        for orientacao, alvo, nova in [(1, 740, -1), (-1, 21, 1)]:
            jogo = self.partida()
            jogo.orientar(orientacao)
            # Desloca toda formação perto da borda que será atingida neste quadro.
            xs = [xy_inimigo(i)[0] for i in jogo.inimigos]
            ajuste = alvo - (max(xs) if orientacao > 0 else min(xs))
            for index, i in enumerate(jogo.inimigos):
                x, _ = xy_inimigo(i)
                jogo.colocar_inimigo(index, x + ajuste)
            jogo.passo(1)
            self.assertEqual(jogo.direcao, nova)
            for i, (x, y) in zip(jogo.inimigos, d.FORMACAO):
                self.assertEqual(xy_inimigo(i)[1], y + d.DESCIDA_GRUPO)

    def test_ca18_coluna_removida_altera_limite(self):
        jogo = self.partida()
        # Remove a última coluna. A antiga posição dela não conta mais.
        jogo.eliminar_colunas({3})
        for indice, i in enumerate(jogo.inimigos):
            x, _ = xy_inimigo(i)
            jogo.colocar_inimigo(indice, x + 420)
        jogo.passo(1)
        self.assertEqual(jogo.direcao, 1)

    def test_ca19_inimigos_nao_atiram(self):
        jogo = self.partida()
        jogo.passo(300)
        self.assertEqual(len(jogo.projeteis), 0)

    def test_ca20_derrota_na_linha(self):
        jogo = self.partida()
        jogo.colocar_inimigo(0, 20, d.LINHA_DERROTA - d.INIMIGO_ALTURA)
        jogo.passo(1)
        self.assertEqual(jogo.cena, "gameover")

    def test_ca21_derrota_por_colisao(self):
        jogo = self.partida()
        jogo.colocar_inimigo(0, d.NAVE_INICIO[0], d.NAVE_INICIO[1] - 10)
        jogo.passo(1)
        self.assertEqual(jogo.cena, "gameover")

    def test_ca22_vitoria_pontos_maximos(self):
        jogo = self.partida()
        jogo.preparar_vitoria()
        jogo.passo(1)
        self.assertEqual(jogo.cena, "vitoria")
        self.assertEqual(jogo.pontos, 120)
        self.assertIn("Pontos finais: 120", jogo.pontos_finais_texto())

    def test_ca23_esc_volta_menu(self):
        jogo = self.partida()
        jogo.passo(1, {"esc"})
        self.assertEqual(jogo.cena, "menu")

    def test_ca24_derrota_antes_de_esc(self):
        jogo = self.partida()
        jogo.colocar_inimigo(0, 20, d.LINHA_DERROTA - d.INIMIGO_ALTURA)
        jogo.passo(1, {"esc"})
        self.assertEqual(jogo.cena, "gameover")

    def test_ca25_26_reinicia_de_qualquer_final(self):
        for venceu in (True, False):
            jogo = self.partida()
            if venceu:
                jogo.preparar_vitoria()
            else:
                jogo.colocar_inimigo(0, 20, d.LINHA_DERROTA - d.INIMIGO_ALTURA)
            jogo.passo(1)
            self.assertIn(jogo.cena, ("vitoria", "gameover"))
            jogo.passo(1, {"enter"})
            self.assertEqual(jogo.cena, "jogo")
            self.assertEqual((len(jogo.inimigos), len(jogo.projeteis), jogo.pontos), (12, 0, 0))
            self.assertEqual(jogo.posicao, d.NAVE_INICIO)

    def test_ca27_voltar_menu_e_recomecar(self):
        jogo = self.partida()
        i = jogo.inimigos[0]
        x, y = xy_inimigo(i)
        jogo.colocar_tiro(x + 5, y + 10)
        jogo.passo(1)
        self.assertEqual(jogo.pontos, 10)
        jogo.passo(1, {"esc"})
        self.assertEqual(jogo.cena, "menu")
        jogo.passo(1, {"enter"})
        self.assertEqual((len(jogo.inimigos), len(jogo.projeteis), jogo.pontos), (12, 0, 0))

    def test_ca28_dt_mais_lento(self):
        a, b = self.partida(), self.partida()
        a.passo(60, {"d"}, dt=1 / 60)
        b.passo(20, {"d"}, dt=0.05)
        self.assertAlmostEqual(a.posicao[0], b.posicao[0], delta=1)
        for x, y in zip(a.inimigos, b.inimigos):
            self.assertAlmostEqual(xy_inimigo(x)[0], xy_inimigo(y)[0], delta=1)


class TesteDefesaEngine(Criterios, unittest.TestCase):
    def criar(self):
        return AdaptadorEngine()


@unittest.skipUnless(TEM_PYGAME, "Pygame não instalado: verificação direta pendente")
class TesteDefesaDireto(Criterios, unittest.TestCase):
    def criar(self):
        return AdaptadorDireto()


@unittest.skipUnless(TEM_PYGAME, "Pygame não instalado: teste diferencial pendente")
class TesteEquivalenciaDefesa(unittest.TestCase):
    def test_sequencia_de_teclas_mesmo_estado(self):
        a, b = AdaptadorEngine(), AdaptadorDireto()
        roteiro = [({"enter"}, 1), (set(), 1), ({"d"}, 30), ({"espaco", "d"}, 50),
                   ({"a", "espaco"}, 80), (set(), 40), ({"esc"}, 1), (set(), 1), ({"enter"}, 1)]
        for teclas, quantidade in roteiro:
            for _ in range(quantidade):
                a.passo(1, teclas)
                b.passo(1, teclas)
                self.assertEqual(a.cena, b.cena)
                if a.cena == "jogo":
                    self.assertAlmostEqual(a.posicao[0], b.posicao[0], delta=1)
                    self.assertEqual(len(a.inimigos), len(b.inimigos))
                    self.assertEqual(len(a.projeteis), len(b.projeteis))
                    self.assertEqual(a.pontos, b.pontos)
