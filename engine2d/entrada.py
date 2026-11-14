"""Leitura de teclado em alto nível, com nomes de teclas em português."""

_NOMES = {
    "esquerda": "K_LEFT",
    "direita": "K_RIGHT",
    "cima": "K_UP",
    "baixo": "K_DOWN",
    "espaco": "K_SPACE",
    "enter": "K_RETURN",
    "esc": "K_ESCAPE",
    "shift": "K_LSHIFT",
    "ctrl": "K_LCTRL",
    "tab": "K_TAB",
}
for _c in "abcdefghijklmnopqrstuvwxyz0123456789":
    _NOMES[_c] = "K_" + _c

DIRECOES = ("cima", "baixo", "esquerda", "direita")

TECLAS_SETAS = {d: [d] for d in DIRECOES}
TECLAS_WASD = {"cima": ["w"], "baixo": ["s"], "esquerda": ["a"], "direita": ["d"]}
TECLAS_AMBOS = {d: TECLAS_SETAS[d] + TECLAS_WASD[d] for d in DIRECOES}

_codigos = {}


def validar_tecla(nome):
    if nome not in _NOMES:
        validas = ", ".join(sorted(_NOMES))
        raise ValueError(f"Tecla desconhecida: {nome!r}. Teclas válidas: {validas}")
    return nome


def resolver_teclas(teclas):
    """Converte 'setas', 'wasd', 'ambos' ou um dicionário em {direção: [teclas]}."""
    predefinidas = {"setas": TECLAS_SETAS, "wasd": TECLAS_WASD, "ambos": TECLAS_AMBOS}
    if isinstance(teclas, str):
        if teclas not in predefinidas:
            raise ValueError(f"Conjunto de teclas desconhecido: {teclas!r}. Use 'setas', 'wasd' ou 'ambos'.")
        return {d: list(v) for d, v in predefinidas[teclas].items()}
    if isinstance(teclas, dict):
        resultado = {}
        for direcao in DIRECOES:
            valor = teclas.get(direcao, [])
            lista = [valor] if isinstance(valor, str) else list(valor)
            resultado[direcao] = [validar_tecla(t) for t in lista]
        return resultado
    raise ValueError("teclas deve ser 'setas', 'wasd', 'ambos' ou um dicionário")


def ler_teclado_pygame():
    """Devolve o conjunto de nomes das teclas pressionadas neste instante."""
    import pygame

    if not _codigos:
        for nome, atributo in _NOMES.items():
            _codigos[nome] = getattr(pygame, atributo)
    estado = pygame.key.get_pressed()
    return {nome for nome, codigo in _codigos.items() if estado[codigo]}


class Entrada:
    """Estado do teclado em dois quadros consecutivos."""

    def __init__(self):
        self._atuais = frozenset()
        self._anteriores = frozenset()

    def atualizar(self, pressionadas):
        self._anteriores = self._atuais
        self._atuais = frozenset(pressionadas)

    def pressionada(self, *nomes):
        return any(validar_tecla(n) in self._atuais for n in nomes)

    def acabou_de_pressionar(self, *nomes):
        return any(
            validar_tecla(n) in self._atuais and n not in self._anteriores for n in nomes
        )

    def acabou_de_soltar(self, *nomes):
        return any(
            validar_tecla(n) in self._anteriores and n not in self._atuais for n in nomes
        )
