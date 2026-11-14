"""Cena: uma tela do jogo (menu, fase, game over) com seus atores."""


class Cena:
    nome = None
    cor_fundo = None

    def __init__(self):
        self.engine = None
        self.camera = None
        self.atores = []
        self._grupos = {}

    def ao_entrar(self):
        """Chamada quando a cena passa a ser a cena atual."""

    def ao_sair(self):
        """Chamada quando a engine troca para outra cena."""

    def ao_atualizar(self, dt):
        """Gancho para a lógica da cena, executado a cada quadro."""

    def ao_desenhar(self, tela):
        """Gancho para desenhos extras, depois dos atores."""

    def adicionar(self, ator, grupo=None):
        ator.cena = self
        self.atores.append(ator)
        if grupo is not None:
            self.grupo(grupo).append(ator)
        return ator

    def remover(self, ator):
        if ator in self.atores:
            self.atores.remove(ator)
        for membros in self._grupos.values():
            if ator in membros:
                membros.remove(ator)
        ator.cena = None

    def grupo(self, nome):
        """Lista (sempre a mesma) com os atores do grupo; pode ser passada a bater_em."""
        return self._grupos.setdefault(nome, [])

    def atualizar(self, dt):
        for ator in list(self.atores):
            if ator.ativa and ator.cena is self:
                ator.atualizar(dt)
        self.ao_atualizar(dt)
        if self.camera is not None:
            self.camera.atualizar(dt)

    def desenhar(self, tela):
        tela.fill(self.cor_fundo if self.cor_fundo is not None else self.engine.cor_fundo)
        cx, cy = self.camera.x, self.camera.y
        for ator in sorted((e for e in self.atores if e.visivel), key=lambda e: e.camada):
            ator.desenhar(tela, cx, cy)
        self.ao_desenhar(tela)
