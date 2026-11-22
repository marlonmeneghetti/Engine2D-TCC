"""Defesa Espacial usando diretamente Pygame, sem importar a Engine2D.

Executar na raiz: python -m jogos.defesa_espacial.pygame_direto.jogo
"""

import pygame
from jogos.defesa_espacial import dados as d


class JogoDireto:
    def __init__(self):
        self.cena = "menu"
        self.fontes = {}
        self.teclas_anteriores = set()
        self.pontos = 0

    def nova_partida(self):
        self.nave_x, self.nave_y = map(float, d.NAVE_INICIO)
        self.inimigos = [{"x": float(x), "y": float(y)} for x, y in d.FORMACAO]
        self.projeteis = []
        self.direcao = 1
        self.tempo_desde_disparo = d.INTERVALO_DISPARO
        self.pontos = 0

    def mudar_cena(self, nome):
        self.cena = nome
        if nome == "jogo":
            self.nova_partida()

    def disparar(self):
        self.projeteis.append({
            "x": self.nave_x + (d.NAVE_LARGURA - d.PROJETIL_LARGURA) / 2,
            "y": self.nave_y - d.PROJETIL_ALTURA,
        })

    @staticmethod
    def retangulo(x, y, largura, altura):
        return pygame.Rect(round(x), round(y), largura, altura)

    def atualizar(self, dt, teclas):
        dt = min(dt, d.DT_MAXIMO)
        atuais = {nome for nome, codigo in {
            "a": pygame.K_a, "d": pygame.K_d,
            "esquerda": pygame.K_LEFT, "direita": pygame.K_RIGHT,
            "w": pygame.K_w, "s": pygame.K_s,
            "cima": pygame.K_UP, "baixo": pygame.K_DOWN,
            "espaco": pygame.K_SPACE, "enter": pygame.K_RETURN,
            "esc": pygame.K_ESCAPE,
        }.items() if teclas[codigo]}
        enter = "enter" in atuais and "enter" not in self.teclas_anteriores
        esc = "esc" in atuais and "esc" not in self.teclas_anteriores
        self.teclas_anteriores = atuais

        if self.cena != "jogo":
            if enter and self.cena in ("menu", "gameover", "vitoria"):
                self.mudar_cena("jogo")
            return

        # Movimento da nave e dos projéteis/inimigos já existentes.
        direita = "d" in atuais or "direita" in atuais
        esquerda = "a" in atuais or "esquerda" in atuais
        self.nave_x += (int(direita) - int(esquerda)) * d.VEL_NAVE * dt
        self.nave_x = max(0, min(d.LARGURA - d.NAVE_LARGURA, self.nave_x))
        for projetil in self.projeteis:
            projetil["y"] -= d.VEL_PROJETIL * dt
        for inimigo in self.inimigos:
            inimigo["x"] += self.direcao * d.VEL_INIMIGO * dt

        if self.inimigos:
            limite = (max(i["x"] + d.INIMIGO_LARGURA for i in self.inimigos) >= d.LIMITE_DIREITO
                      if self.direcao > 0 else
                      min(i["x"] for i in self.inimigos) <= d.LIMITE_ESQUERDO)
            if limite:
                self.direcao *= -1
                for inimigo in self.inimigos:
                    inimigo["y"] += d.DESCIDA_GRUPO

        self.tempo_desde_disparo += dt
        if ("espaco" in atuais and
                self.tempo_desde_disparo + d.TOLERANCIA_TEMPO >= d.INTERVALO_DISPARO):
            self.disparar()
            self.tempo_desde_disparo = 0.0

        for projetil in self.projeteis[:]:
            for inimigo in self.inimigos[:]:
                if self.retangulo(projetil["x"], projetil["y"],
                                  d.PROJETIL_LARGURA, d.PROJETIL_ALTURA).colliderect(
                        self.retangulo(inimigo["x"], inimigo["y"],
                                       d.INIMIGO_LARGURA, d.INIMIGO_ALTURA)):
                    self.inimigos.remove(inimigo)
                    self.projeteis.remove(projetil)
                    self.pontos += d.PONTOS_INIMIGO
                    break

        self.projeteis = [p for p in self.projeteis if p["y"] + d.PROJETIL_ALTURA > 0]

        nave = self.retangulo(self.nave_x, self.nave_y, d.NAVE_LARGURA, d.NAVE_ALTURA)
        if any(i["y"] + d.INIMIGO_ALTURA >= d.LINHA_DERROTA or
               nave.colliderect(self.retangulo(i["x"], i["y"],
                                            d.INIMIGO_LARGURA, d.INIMIGO_ALTURA))
               for i in self.inimigos):
            self.mudar_cena("gameover")
        elif not self.inimigos:
            self.mudar_cena("vitoria")
        elif esc:
            self.mudar_cena("menu")

    def desenhar_textos(self, tela, textos):
        for mensagem, x, y, tamanho in textos:
            if tamanho not in self.fontes:
                self.fontes[tamanho] = pygame.font.Font(None, tamanho)
            tela.blit(self.fontes[tamanho].render(mensagem, True, d.COR_TEXTO), (x, y))

    def desenhar(self, tela):
        tela.fill(d.COR_FUNDO)
        if self.cena == "menu":
            self.desenhar_textos(tela, d.TEXTOS_MENU)
        elif self.cena in ("gameover", "vitoria"):
            titulo = d.TEXTOS_GAMEOVER if self.cena == "gameover" else d.TEXTOS_VITORIA
            self.desenhar_textos(tela, titulo + [
                (f"Pontos finais: {self.pontos}",
                 *d.PONTOS_FINAIS_POSICAO, d.PONTOS_FINAIS_TAMANHO),
            ] + d.TEXTOS_FIM)
        else:
            pygame.draw.rect(tela, d.COR_LINHA,
                             (0, d.LINHA_DERROTA, d.LARGURA, d.ALTURA_LINHA))
            for inimigo in self.inimigos:
                pygame.draw.rect(tela, d.COR_INIMIGO,
                                 self.retangulo(inimigo["x"], inimigo["y"],
                                                d.INIMIGO_LARGURA, d.INIMIGO_ALTURA))
            for projetil in self.projeteis:
                pygame.draw.rect(tela, d.COR_PROJETIL,
                                 self.retangulo(projetil["x"], projetil["y"],
                                                d.PROJETIL_LARGURA, d.PROJETIL_ALTURA))
            pygame.draw.rect(tela, d.COR_NAVE,
                             self.retangulo(self.nave_x, self.nave_y,
                                            d.NAVE_LARGURA, d.NAVE_ALTURA))
            self.desenhar_textos(tela, [(f"Pontos: {self.pontos}",
                                        *d.HUD_POSICAO, d.HUD_TAMANHO)])

    def executar(self):
        pygame.init()
        tela = pygame.display.set_mode((d.LARGURA, d.ALTURA))
        pygame.display.set_caption(d.TITULO)
        relogio = pygame.time.Clock()
        rodando = True
        try:
            while rodando:
                dt = min(relogio.tick(d.FPS) / 1000.0, d.DT_MAXIMO)
                for evento in pygame.event.get():
                    if evento.type == pygame.QUIT:
                        rodando = False
                if not rodando:
                    break
                self.atualizar(dt, pygame.key.get_pressed())
                self.desenhar(tela)
                pygame.display.flip()
        finally:
            pygame.quit()


if __name__ == "__main__":
    JogoDireto().executar()
