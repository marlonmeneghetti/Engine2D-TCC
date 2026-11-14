"""Comportamentos de movimento controlados pelo teclado."""

from .componente import Componente
from .entrada import resolver_teclas

_DIAGONAL = 0.7071067811865476


class Movimento4Direcoes(Componente):
    """Move o ator nas quatro direções; na diagonal a velocidade é normalizada."""

    def __init__(self, velocidade=200, teclas="ambos"):
        self.velocidade = velocidade
        self.teclas = resolver_teclas(teclas)

    def atualizar(self, ator, dt):
        entrada = ator.entrada
        t = self.teclas
        dx = int(entrada.pressionada(*t["direita"])) - int(entrada.pressionada(*t["esquerda"]))
        dy = int(entrada.pressionada(*t["baixo"])) - int(entrada.pressionada(*t["cima"]))
        fator = _DIAGONAL if dx and dy else 1.0
        ator.vx = dx * self.velocidade * fator
        ator.vy = dy * self.velocidade * fator


class LimitarA(Componente):
    """Impede que o ator saia de uma região retangular do mundo."""

    def __init__(self, x, y, largura, altura):
        self.x, self.y, self.largura, self.altura = x, y, largura, altura

    def depois_de_mover(self, ator, dt):
        ator.x = min(max(ator.x, self.x), self.x + self.largura - ator.largura)
        ator.y = min(max(ator.y, self.y), self.y + self.altura - ator.altura)
