"""Dados compartilhados do Labirinto (especificação em forma de dados).

Usados pelas DUAS implementações. Não contêm lógica: apenas medidas, cores, o mapa
e os textos. Na contagem de linhas entram como "recursos/dados", fora do código.
"""

LARGURA, ALTURA, FPS = 800, 600, 60
TITULO = "Labirinto"

COR_FUNDO = (30, 30, 40)
COR_PAREDE = (90, 90, 110)
COR_JOGADOR = (60, 180, 75)
COR_MOEDA = (255, 215, 0)
COR_INIMIGO = (220, 50, 50)
COR_SAIDA = (80, 160, 255)

JOGADOR, MOEDA, INIMIGO = 28, 16, 24          # lado dos quadrados, em pixels
VEL_JOGADOR, VEL_INIMIGO = 200, 120           # pixels por segundo
JOGADOR_INICIO = (60, 60)

# x, y, largura, altura
PAREDES = [
    (0, 0, 800, 20), (0, 580, 800, 20), (0, 0, 20, 600), (780, 0, 20, 600),
    (150, 20, 20, 300), (150, 420, 20, 160),
    (300, 150, 20, 430),
    (450, 20, 20, 330),
    (600, 150, 20, 430),
]
MOEDAS = [(70, 450), (230, 300), (380, 100), (520, 480), (680, 100)]   # x, y
SAIDA = (700, 520, 40, 40)
INIMIGOS = [(213, 100, 40, 540), (523, 300, 40, 540)]   # x, y inicial, topo mínimo, base máxima

# texto, x, y, tamanho da fonte, cor
TEXTOS_MENU = [("LABIRINTO", 270, 200, 64, (255, 255, 255)),
               ("Pressione ENTER para jogar", 240, 320, 32, (200, 200, 200))]
TEXTOS_GAMEOVER = [("GAME OVER", 250, 220, 64, COR_INIMIGO),
                   ("ENTER para tentar de novo", 240, 320, 32, (200, 200, 200))]
TEXTOS_VITORIA = [("VOCE VENCEU!", 230, 220, 64, COR_MOEDA),
                  ("ENTER para voltar ao menu", 240, 320, 32, (200, 200, 200))]
HUD_POSICAO, HUD_TAMANHO, HUD_COR = (30, 30), 28, (255, 255, 255)
