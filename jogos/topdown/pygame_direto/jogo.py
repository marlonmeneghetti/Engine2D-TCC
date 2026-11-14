"""Labirinto implementado diretamente com Pygame (linha de base da comparação).

Executar a partir da raiz do projeto:  python -m jogos.topdown.pygame_direto.jogo
"""

import pygame

from jogos.topdown import dados as d


class JogoDireto:
    def __init__(self):
        self.cena = "menu"
        self.fontes = {}
        self.paredes = [pygame.Rect(*p) for p in d.PAREDES]
        self.saida = pygame.Rect(*d.SAIDA)

    def novo_jogo(self):
        self.jogador_x, self.jogador_y = (float(v) for v in d.JOGADOR_INICIO)
        self.moedas = [pygame.Rect(x, y, d.MOEDA, d.MOEDA) for x, y in d.MOEDAS]
        self.coletadas = 0
        self.inimigos = [
            {"x": x, "y": float(y), "topo": topo, "base": base, "vy": d.VEL_INIMIGO}
            for x, y, topo, base in d.INIMIGOS
        ]

    def trocar_cena(self, nome):
        self.cena = nome
        if nome == "jogo":
            self.novo_jogo()

    def tecla_apertada(self, tecla):
        if tecla == pygame.K_RETURN:
            if self.cena in ("menu", "gameover"):
                self.trocar_cena("jogo")
            elif self.cena == "vitoria":
                self.trocar_cena("menu")
        elif tecla == pygame.K_ESCAPE and self.cena == "jogo":
            self.trocar_cena("menu")

    def retangulo_jogador(self):
        return pygame.Rect(round(self.jogador_x), round(self.jogador_y), d.JOGADOR, d.JOGADOR)

    def mover_jogador(self, dx, dy):
        self.jogador_x += dx
        for parede in self.paredes:
            if self.retangulo_jogador().colliderect(parede):
                self.jogador_x = parede.left - d.JOGADOR if dx > 0 else parede.right
        self.jogador_y += dy
        for parede in self.paredes:
            if self.retangulo_jogador().colliderect(parede):
                self.jogador_y = parede.top - d.JOGADOR if dy > 0 else parede.bottom

    def atualizar(self, dt, teclas):
        if self.cena != "jogo":
            return
        for inimigo in self.inimigos:
            if inimigo["y"] <= inimigo["topo"]:
                inimigo["vy"] = d.VEL_INIMIGO
            elif inimigo["y"] + d.INIMIGO >= inimigo["base"]:
                inimigo["vy"] = -d.VEL_INIMIGO
            inimigo["y"] += inimigo["vy"] * dt

        dx = int(teclas[pygame.K_RIGHT] or teclas[pygame.K_d]) - int(teclas[pygame.K_LEFT] or teclas[pygame.K_a])
        dy = int(teclas[pygame.K_DOWN] or teclas[pygame.K_s]) - int(teclas[pygame.K_UP] or teclas[pygame.K_w])
        fator = 0.7071067811865476 if dx and dy else 1.0
        self.mover_jogador(dx * d.VEL_JOGADOR * fator * dt, dy * d.VEL_JOGADOR * fator * dt)

        jogador = self.retangulo_jogador()
        for moeda in self.moedas[:]:
            if jogador.colliderect(moeda):
                self.moedas.remove(moeda)
                self.coletadas += 1
        if any(jogador.colliderect(pygame.Rect(i["x"], round(i["y"]), d.INIMIGO, d.INIMIGO)) for i in self.inimigos):
            self.trocar_cena("gameover")
        elif self.coletadas == len(d.MOEDAS) and jogador.colliderect(self.saida):
            self.trocar_cena("vitoria")

    def desenhar_textos(self, tela, textos):
        for conteudo, x, y, tamanho, cor in textos:
            if tamanho not in self.fontes:
                self.fontes[tamanho] = pygame.font.Font(None, tamanho)
            tela.blit(self.fontes[tamanho].render(conteudo, True, cor), (x, y))

    def desenhar(self, tela):
        tela.fill(d.COR_FUNDO)
        if self.cena == "menu":
            self.desenhar_textos(tela, d.TEXTOS_MENU)
        elif self.cena == "gameover":
            self.desenhar_textos(tela, d.TEXTOS_GAMEOVER)
        elif self.cena == "vitoria":
            self.desenhar_textos(tela, d.TEXTOS_VITORIA)
        else:
            for parede in self.paredes:
                pygame.draw.rect(tela, d.COR_PAREDE, parede)
            for moeda in self.moedas:
                pygame.draw.rect(tela, d.COR_MOEDA, moeda)
            pygame.draw.rect(tela, d.COR_SAIDA, self.saida)
            for i in self.inimigos:
                pygame.draw.rect(tela, d.COR_INIMIGO, (i["x"], round(i["y"]), d.INIMIGO, d.INIMIGO))
            pygame.draw.rect(tela, d.COR_JOGADOR, self.retangulo_jogador())
            hud = f"Moedas: {self.coletadas}/{len(d.MOEDAS)}"
            self.desenhar_textos(tela, [(hud, *d.HUD_POSICAO, d.HUD_TAMANHO, d.HUD_COR)])

    def executar(self):
        pygame.init()
        tela = pygame.display.set_mode((d.LARGURA, d.ALTURA))
        pygame.display.set_caption(d.TITULO)
        relogio = pygame.time.Clock()
        rodando = True
        while rodando:
            dt = min(relogio.tick(d.FPS) / 1000.0, 0.05)
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    rodando = False
                elif evento.type == pygame.KEYDOWN:
                    self.tecla_apertada(evento.key)
            self.atualizar(dt, pygame.key.get_pressed())
            self.desenhar(tela)
            pygame.display.flip()
        pygame.quit()


if __name__ == "__main__":
    JogoDireto().executar()
