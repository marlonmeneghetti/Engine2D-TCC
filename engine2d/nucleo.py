"""Núcleo da engine: janela, ciclo principal e gerenciamento de cenas."""

from .audio import Audio
from .camera import Camera
from .cena import Cena
from .entrada import Entrada, ler_teclado_pygame


class CenaNaoEncontrada(KeyError):
    pass


class Jogo:
    def __init__(self, largura=800, altura=600, titulo="Jogo", fps=60, cor_fundo=(20, 20, 30)):
        self.largura = largura
        self.altura = altura
        self.titulo = titulo
        self.fps = fps
        self.cor_fundo = cor_fundo
        self.entrada = Entrada()
        self.audio = Audio()
        self.mochila = {}
        self.tela = None
        self.cena = None
        self.rodando = False
        self._cenas = {}
        self._pendente = None

    def adicionar_cena(self, nome, cena):
        """Registra uma cena (instância) ou uma classe/função que cria a cena a cada entrada."""
        self._cenas[nome] = cena

    def ir_para(self, nome):
        """Troca de cena ao final do quadro atual."""
        if nome not in self._cenas:
            raise CenaNaoEncontrada(f"Cena {nome!r} não registrada. Registradas: {sorted(self._cenas)}")
        self._pendente = nome

    def encerrar(self):
        self.rodando = False

    def preparar(self, cena_inicial):
        """Define a cena inicial sem abrir janela (usado por `iniciar` e pelos testes)."""
        if isinstance(cena_inicial, str):
            nome = cena_inicial
        else:
            nome = getattr(cena_inicial, "nome", None) or "inicial"
            self.adicionar_cena(nome, cena_inicial)
        self.ir_para(nome)
        self._trocar()

    def passo(self, dt):
        """Atualiza a cena atual por `dt` segundos e aplica trocas de cena pendentes."""
        self.cena.atualizar(dt)
        if self._pendente is not None:
            self._trocar()

    def _trocar(self):
        nome, self._pendente = self._pendente, None
        fonte = self._cenas[nome]
        nova = fonte if isinstance(fonte, Cena) else fonte()
        if not isinstance(nova, Cena):
            raise TypeError(f"A cena {nome!r} deve ser uma instância de Cena.")
        if self.cena is not None:
            self.cena.ao_sair()
        nova.jogo = self
        if nova.camera is None:
            nova.camera = Camera(self.largura, self.altura)
        self.cena = nova
        nova.ao_entrar()

    def iniciar(self, cena_inicial, max_quadros=None):
        """Abre a janela e executa o jogo. `max_quadros` limita a execução (útil em testes)."""
        import pygame
        from .interface import Texto

        pygame.init()
        # Fontes anteriores podem ficar inválidas depois de pygame.quit().
        Texto._fontes.clear()
        self.tela = pygame.display.set_mode((self.largura, self.altura))
        pygame.display.set_caption(self.titulo)
        relogio = pygame.time.Clock()
        self.preparar(cena_inicial)
        self.rodando = True
        quadros = 0
        try:
            while self.rodando:
                dt = min(relogio.tick(self.fps) / 1000.0, 0.05)
                for evento in pygame.event.get():
                    if evento.type == pygame.QUIT:
                        self.encerrar()
                self.entrada.atualizar(ler_teclado_pygame())
                self.passo(dt)
                self.cena.desenhar(self.tela)
                pygame.display.flip()
                quadros += 1
                if max_quadros is not None and quadros >= max_quadros:
                    self.encerrar()
        finally:
            pygame.quit()
