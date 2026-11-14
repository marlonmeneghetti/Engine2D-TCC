"""Elementos de interface: texto na tela."""

from .ator import Ator


class Texto(Ator):
    """Texto simples. `conteudo` pode ser uma string ou uma função que devolve a string."""

    _fontes = {}

    def __init__(self, x, y, conteudo, tamanho=28, cor=(255, 255, 255), fixo=True, camada=100):
        super().__init__(x, y, 0, 0, cor, camada=camada)
        self.conteudo = conteudo
        self.tamanho = tamanho
        self.fixo = fixo

    @property
    def texto(self):
        return str(self.conteudo() if callable(self.conteudo) else self.conteudo)

    def atualizar(self, dt):
        pass

    def desenhar(self, tela, camera_x=0, camera_y=0):
        import pygame

        if self.tamanho not in Texto._fontes:
            Texto._fontes[self.tamanho] = pygame.font.Font(None, self.tamanho)
        superficie = Texto._fontes[self.tamanho].render(self.texto, True, self.cor)
        ox, oy = (0, 0) if self.fixo else (camera_x, camera_y)
        tela.blit(superficie, (round(self.x - ox), round(self.y - oy)))
