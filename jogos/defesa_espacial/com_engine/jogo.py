"""Defesa Espacial com a Engine2D 1.0.0.

Executar na raiz: python -m jogos.defesa_espacial.com_engine.jogo
"""

from engine2d import Ator, Cena, Jogo, Texto
from jogos.defesa_espacial import dados as d


def adicionar_textos(cena, textos):
    for mensagem, x, y, tamanho in textos:
        cena.adicionar(Texto(x, y, mensagem, tamanho, d.COR_TEXTO))


class CenaMenu(Cena):
    cor_fundo = d.COR_FUNDO

    def ao_entrar(self):
        adicionar_textos(self, d.TEXTOS_MENU)

    def ao_atualizar(self, dt):
        if self.jogo.entrada.acabou_de_pressionar("enter"):
            self.jogo.ir_para("jogo")


class CenaFinal(Cena):
    cor_fundo = d.COR_FUNDO
    titulo = []

    def ao_entrar(self):
        adicionar_textos(self, self.titulo)
        self.adicionar(Texto(*d.PONTOS_FINAIS_POSICAO,
                             lambda: f"Pontos finais: {self.jogo.mochila['pontos']}",
                             d.PONTOS_FINAIS_TAMANHO, d.COR_TEXTO))
        adicionar_textos(self, d.TEXTOS_FIM)

    def ao_atualizar(self, dt):
        if self.jogo.entrada.acabou_de_pressionar("enter"):
            self.jogo.ir_para("jogo")


class CenaGameOver(CenaFinal):
    titulo = d.TEXTOS_GAMEOVER


class CenaVitoria(CenaFinal):
    titulo = d.TEXTOS_VITORIA


class CenaDefesa(Cena):
    cor_fundo = d.COR_FUNDO

    def ao_entrar(self):
        self.jogo.mochila["pontos"] = 0
        self.direcao = 1
        self.tempo_desde_disparo = d.INTERVALO_DISPARO

        self.adicionar(Ator(0, d.LINHA_DERROTA, d.LARGURA, d.ALTURA_LINHA,
                           cor=d.COR_LINHA, camada=0))
        for x, y in d.FORMACAO:
            inimigo = self.adicionar(Ator(x, y, d.INIMIGO_LARGURA,
                                         d.INIMIGO_ALTURA, d.COR_INIMIGO,
                                         camada=10), grupo="inimigos")
            inimigo.vx = d.VEL_INIMIGO

        self.nave = self.adicionar(Ator(*d.NAVE_INICIO, d.NAVE_LARGURA,
                                       d.NAVE_ALTURA, d.COR_NAVE, camada=30))
        self.nave.andar(d.VEL_NAVE, teclas={
            "esquerda": ["a", "esquerda"], "direita": ["d", "direita"]
        }).limitar_a(0, 0, d.LARGURA, d.ALTURA)
        self.adicionar(Texto(*d.HUD_POSICAO,
                             lambda: f"Pontos: {self.jogo.mochila['pontos']}",
                             d.HUD_TAMANHO, d.COR_TEXTO))

    def disparar(self):
        x = self.nave.x + (d.NAVE_LARGURA - d.PROJETIL_LARGURA) / 2
        y = self.nave.y - d.PROJETIL_ALTURA
        projetil = self.adicionar(Ator(x, y, d.PROJETIL_LARGURA,
                                       d.PROJETIL_ALTURA, d.COR_PROJETIL,
                                       camada=20), grupo="projeteis")
        projetil.vy = -d.VEL_PROJETIL

    def ao_atualizar(self, dt):
        # Neste ponto, a engine já atualizou o movimento dos atores existentes.
        inimigos = self.grupo("inimigos")
        if inimigos:
            limite = (max(i.direita for i in inimigos) >= d.LIMITE_DIREITO
                      if self.direcao > 0 else
                      min(i.x for i in inimigos) <= d.LIMITE_ESQUERDO)
            if limite:
                self.direcao *= -1
                for inimigo in inimigos:
                    inimigo.y += d.DESCIDA_GRUPO
                    inimigo.vx = self.direcao * d.VEL_INIMIGO

        self.tempo_desde_disparo += dt
        if (self.jogo.entrada.pressionada("espaco") and
                self.tempo_desde_disparo + d.TOLERANCIA_TEMPO >= d.INTERVALO_DISPARO):
            self.disparar()
            self.tempo_desde_disparo = 0.0

        for projetil in list(self.grupo("projeteis")):
            for inimigo in list(inimigos):
                if projetil.colide_com(inimigo):
                    inimigo.remover()
                    projetil.remover()
                    self.jogo.mochila["pontos"] += d.PONTOS_INIMIGO
                    break

        for projetil in list(self.grupo("projeteis")):
            if projetil.y + d.PROJETIL_ALTURA <= 0:
                projetil.remover()

        if any(i.base >= d.LINHA_DERROTA or i.colide_com(self.nave)
               for i in inimigos):
            self.jogo.ir_para("gameover")
        elif not inimigos:
            self.jogo.ir_para("vitoria")
        elif self.jogo.entrada.acabou_de_pressionar("esc"):
            self.jogo.ir_para("menu")


def criar_jogo():
    jogo = Jogo(d.LARGURA, d.ALTURA, d.TITULO, d.FPS, d.COR_FUNDO)
    jogo.adicionar_cena("menu", CenaMenu)
    jogo.adicionar_cena("jogo", CenaDefesa)
    jogo.adicionar_cena("gameover", CenaGameOver)
    jogo.adicionar_cena("vitoria", CenaVitoria)
    return jogo


if __name__ == "__main__":
    criar_jogo().iniciar("menu")
