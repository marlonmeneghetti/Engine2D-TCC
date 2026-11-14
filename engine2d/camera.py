"""Câmera 2D que pode seguir um ator e respeitar os limites do mundo."""

import math


class Camera:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura
        self.x = 0.0
        self.y = 0.0
        self._alvo = None
        self._suavizacao = 0.0
        self._limites = None

    def seguir(self, alvo, suavizacao=0.0):
        """Segue o ator. `suavizacao` 0 = acompanha na hora; valores maiores = mais rápido."""
        self._alvo = alvo
        self._suavizacao = suavizacao
        self.x, self.y = self._posicao_alvo()
        self._aplicar_limites()

    def limitar(self, x, y, largura, altura):
        self._limites = (x, y, largura, altura)
        self._aplicar_limites()

    def atualizar(self, dt):
        if self._alvo is None:
            return
        alvo_x, alvo_y = self._posicao_alvo()
        t = 1.0 if self._suavizacao <= 0 else 1 - math.exp(-self._suavizacao * dt)
        self.x += (alvo_x - self.x) * t
        self.y += (alvo_y - self.y) * t
        self._aplicar_limites()

    def _posicao_alvo(self):
        return self._alvo.centro_x - self.largura / 2, self._alvo.centro_y - self.altura / 2

    def _aplicar_limites(self):
        if self._limites is None:
            return
        lx, ly, lw, lh = self._limites
        self.x = lx if lw <= self.largura else min(max(self.x, lx), lx + lw - self.largura)
        self.y = ly if lh <= self.altura else min(max(self.y, ly), ly + lh - self.altura)
