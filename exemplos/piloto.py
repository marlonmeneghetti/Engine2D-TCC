"""Aplicação-piloto: menu -> fase de plataforma com câmera, moedas e texto.

Executar a partir da raiz do projeto:  python -m exemplos.piloto
"""

from engine2d import Cena, Jogo, Ator, Texto

LARGURA_MUNDO = 2000
ALTURA_MUNDO = 600


class Menu(Cena):
    cor_fundo = (25, 25, 60)

    def ao_entrar(self):
        self.adicionar(Texto(250, 220, "PILOTO - Jogo", tamanho=56))
        self.adicionar(Texto(280, 320, "Pressione ENTER para jogar", tamanho=32))

    def ao_atualizar(self, dt):
        if self.engine.entrada.acabou_de_pressionar("enter"):
            self.engine.mochila["moedas"] = 0
            self.engine.ir_para("fase")


class Fase(Cena):
    cor_fundo = (90, 160, 220)

    def ao_entrar(self):
        self.adicionar(Ator(0, 560, LARGURA_MUNDO, 40, cor=(60, 120, 60)), grupo="plataformas")
        for x, y in [(300, 450), (600, 360), (900, 450), (1250, 340), (1550, 430)]:
            self.adicionar(Ator(x, y, 160, 20, cor=(110, 80, 50)), grupo="plataformas")
            self.adicionar(Ator(x + 70, y - 30, 20, 20, cor=(255, 215, 0)), grupo="moedas")

        self.jogador = self.adicionar(Ator(50, 400, 32, 48, cor=(200, 40, 40)))
        self.jogador.modo_plataforma(gravidade=1400, salto=650, velocidade=260)
        self.jogador.bater_em(self.grupo("plataformas"))
        self.jogador.limitar_a(0, -1000, LARGURA_MUNDO, ALTURA_MUNDO + 1000)

        self.camera.limitar(0, 0, LARGURA_MUNDO, ALTURA_MUNDO)
        self.camera.seguir(self.jogador, suavizacao=8)

        self.adicionar(Texto(10, 10, lambda: f"Moedas: {self.engine.mochila['moedas']}"))
        self.adicionar(Texto(10, 40, "Setas/WASD movem, ESPAÇO salta, ESC volta ao menu", tamanho=22))

    def ao_atualizar(self, dt):
        for moeda in self.jogador.encostando_em(self.grupo("moedas")):
            moeda.remover()
            self.engine.mochila["moedas"] += 1
        if self.engine.entrada.acabou_de_pressionar("esc"):
            self.engine.ir_para("menu")


def criar_engine():
    engine = Jogo(800, 600, "Piloto - Jogo")
    engine.adicionar_cena("menu", Menu)
    engine.adicionar_cena("fase", Fase)
    return engine


if __name__ == "__main__":
    criar_engine().iniciar("menu")
