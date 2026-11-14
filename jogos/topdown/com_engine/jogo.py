"""Labirinto implementado com a Engine2D v1.0.0.

Executar a partir da raiz do projeto:  python -m jogos.topdown.com_engine.jogo
"""

from engine2d import Ator, Cena, Jogo, Texto
from jogos.topdown import dados as d


def adicionar_textos(cena, textos):
    for conteudo, x, y, tamanho, cor in textos:
        cena.adicionar(Texto(x, y, conteudo, tamanho, cor))


class Inimigo(Ator):
    def __init__(self, x, y, topo, base):
        super().__init__(x, y, d.INIMIGO, d.INIMIGO, d.COR_INIMIGO)
        self.topo, self.base_maxima = topo, base
        self.vy = d.VEL_INIMIGO

    def ao_atualizar(self, dt):
        if self.y <= self.topo:
            self.vy = d.VEL_INIMIGO
        elif self.base >= self.base_maxima:
            self.vy = -d.VEL_INIMIGO


class CenaMenu(Cena):
    cor_fundo = d.COR_FUNDO

    def ao_entrar(self):
        adicionar_textos(self, d.TEXTOS_MENU)

    def ao_atualizar(self, dt):
        if self.jogo.entrada.acabou_de_pressionar("enter"):
            self.jogo.ir_para("jogo")


class CenaFimDeJogo(Cena):
    cor_fundo = d.COR_FUNDO
    textos = d.TEXTOS_GAMEOVER
    destino = "jogo"

    def ao_entrar(self):
        adicionar_textos(self, self.textos)

    def ao_atualizar(self, dt):
        if self.jogo.entrada.acabou_de_pressionar("enter"):
            self.jogo.ir_para(self.destino)


class CenaVitoria(CenaFimDeJogo):
    textos = d.TEXTOS_VITORIA
    destino = "menu"


class CenaLabirinto(Cena):
    cor_fundo = d.COR_FUNDO

    def ao_entrar(self):
        self.jogo.mochila["moedas"] = 0
        for parede in d.PAREDES:
            self.adicionar(Ator(*parede, d.COR_PAREDE), grupo="paredes")
        for x, y in d.MOEDAS:
            self.adicionar(Ator(x, y, d.MOEDA, d.MOEDA, d.COR_MOEDA), grupo="moedas")
        self.saida = self.adicionar(Ator(*d.SAIDA, d.COR_SAIDA))
        for inimigo in d.INIMIGOS:
            self.adicionar(Inimigo(*inimigo), grupo="inimigos")
        self.jogador = self.adicionar(Ator(*d.JOGADOR_INICIO, d.JOGADOR, d.JOGADOR, d.COR_JOGADOR))
        self.jogador.andar(velocidade=d.VEL_JOGADOR).bater_em(self.grupo("paredes"))
        total = len(d.MOEDAS)
        hud = Texto(*d.HUD_POSICAO, lambda: f"Moedas: {self.jogo.mochila['moedas']}/{total}", d.HUD_TAMANHO, d.HUD_COR)
        self.adicionar(hud)

    def ao_atualizar(self, dt):
        for moeda in self.jogador.encostando_em(self.grupo("moedas")):
            moeda.remover()
            self.jogo.mochila["moedas"] += 1
        if self.jogador.encostando_em(self.grupo("inimigos")):
            self.jogo.ir_para("gameover")
        elif self.jogo.mochila["moedas"] == len(d.MOEDAS) and self.jogador.colide_com(self.saida):
            self.jogo.ir_para("vitoria")
        elif self.jogo.entrada.acabou_de_pressionar("esc"):
            self.jogo.ir_para("menu")


def criar_jogo():
    jogo = Jogo(d.LARGURA, d.ALTURA, d.TITULO, d.FPS, d.COR_FUNDO)
    jogo.adicionar_cena("menu", CenaMenu)
    jogo.adicionar_cena("jogo", CenaLabirinto)
    jogo.adicionar_cena("gameover", CenaFimDeJogo)
    jogo.adicionar_cena("vitoria", CenaVitoria)
    return jogo


if __name__ == "__main__":
    criar_jogo().iniciar("menu")
