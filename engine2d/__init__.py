"""Engine2D: camada didática em Python sobre o Pygame."""

from .camera import Camera
from .cena import Cena
from .ator import Ator
from .interface import Texto
from .nucleo import CenaNaoEncontrada, Jogo

__version__ = "1.0.0"
__all__ = ["Jogo", "Cena", "Ator", "Texto", "Camera", "CenaNaoEncontrada"]
