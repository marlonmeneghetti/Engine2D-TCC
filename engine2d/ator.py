"""Ator: qualquer objeto do jogo (jogador, parede, inimigo, moeda...)."""

from . import colisao
from .fisica import Plataforma2D
from .movimento import LimitarA, Movimento4Direcoes


class Ator:
    def __init__(self, x=0, y=0, largura=32, altura=32, cor=(255, 255, 255), imagem=None, camada=0, nome=""):
        self.x = float(x)
        self.y = float(y)
        self.largura = largura
        self.altura = altura
        self.cor = cor
        self.imagem = imagem
        self.camada = camada
        self.nome = nome
        self.vx = 0.0
        self.vy = 0.0
        self.no_chao = False
        self.ativa = True
        self.visivel = True
        self.cena = None
        self.solidos = []
        self.componentes = []
        self._superficie = None

    @property
    def direita(self):
        return self.x + self.largura

    @property
    def base(self):
        return self.y + self.altura

    @property
    def centro_x(self):
        return self.x + self.largura / 2

    @property
    def centro_y(self):
        return self.y + self.altura / 2

    @property
    def engine(self):
        if self.cena is None or self.cena.engine is None:
            raise RuntimeError("O ator precisa ser adicionado a uma cena em execução (cena.adicionar).")
        return self.cena.engine

    @property
    def entrada(self):
        return self.engine.entrada

    def adicionar_componente(self, componente):
        self.componentes = [c for c in self.componentes if type(c) is not type(componente)]
        self.componentes.append(componente)
        return self

    def andar(self, velocidade=200, teclas="ambos"):
        return self.adicionar_componente(Movimento4Direcoes(velocidade, teclas))

    def modo_plataforma(self, gravidade=900, salto=500, **opcoes):
        return self.adicionar_componente(Plataforma2D(gravidade, salto, **opcoes))

    def limitar_a(self, x, y, largura, altura):
        return self.adicionar_componente(LimitarA(x, y, largura, altura))

    def bater_em(self, *grupos):
        for grupo in grupos:
            if not any(grupo is g for g in self.solidos):
                self.solidos.append(grupo)
        return self

    def colide_com(self, outra):
        return colisao.sobrepoe(self, outra)

    def encostando_em(self, grupo):
        return colisao.encostando_em(self, grupo)

    def remover(self):
        if self.cena is not None:
            self.cena.remover(self)

    def ao_atualizar(self, dt):
        """Gancho para código próprio, executado a cada quadro."""

    def atualizar(self, dt):
        for componente in list(self.componentes):
            componente.atualizar(self, dt)
        self.ao_atualizar(dt)
        colisao.mover_com_colisao(self, dt)
        for componente in list(self.componentes):
            componente.depois_de_mover(self, dt)

    def _carregar_superficie(self):
        import pygame

        imagem = pygame.image.load(self.imagem).convert_alpha()
        return pygame.transform.scale(imagem, (round(self.largura), round(self.altura)))

    def desenhar(self, tela, camera_x=0, camera_y=0):
        import pygame

        px, py = round(self.x - camera_x), round(self.y - camera_y)
        if self.imagem:
            if self._superficie is None:
                self._superficie = self._carregar_superficie()
            tela.blit(self._superficie, (px, py))
        else:
            pygame.draw.rect(tela, self.cor, (px, py, round(self.largura), round(self.altura)))
