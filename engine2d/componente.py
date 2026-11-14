"""Classe base dos comportamentos que podem ser anexados a um ator."""


class Componente:
    """Um comportamento reutilizável (movimento, física, limites...).

    O ator chama `atualizar` antes de aplicar o movimento e
    `depois_de_mover` logo após a resolução das colisões.
    """

    def atualizar(self, ator, dt):
        pass

    def depois_de_mover(self, ator, dt):
        pass
