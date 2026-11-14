"""Gravidade e salto para jogos de plataforma."""

from .componente import Componente
from .entrada import resolver_teclas


class Plataforma2D(Componente):
    """Movimento lateral, gravidade e salto (só quando o ator está no chão)."""

    def __init__(
        self,
        gravidade=900,
        salto=500,
        velocidade=200,
        teclas="ambos",
        teclas_salto=None,
        velocidade_queda_maxima=1200,
    ):
        self.gravidade = gravidade
        self.salto = salto
        self.velocidade = velocidade
        self.velocidade_queda_maxima = velocidade_queda_maxima
        self.teclas = resolver_teclas(teclas)
        if teclas_salto is None:
            teclas_salto = ["espaco"] + self.teclas["cima"]
        self.teclas_salto = list(teclas_salto)

    def atualizar(self, ator, dt):
        entrada = ator.entrada
        lado = int(entrada.pressionada(*self.teclas["direita"])) - int(
            entrada.pressionada(*self.teclas["esquerda"])
        )
        ator.vx = lado * self.velocidade
        ator.vy = min(ator.vy + self.gravidade * dt, self.velocidade_queda_maxima)
        if ator.no_chao and entrada.acabou_de_pressionar(*self.teclas_salto):
            ator.vy = -self.salto
