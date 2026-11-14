from engine2d import Cena, Jogo

DT = 1 / 60


def criar_mundo():
    """Engine + cena prontas, sem abrir janela."""
    engine = Jogo(800, 600)
    cena = Cena()
    engine.preparar(cena)
    return engine, cena


def rodar(engine, quadros, teclas=(), dt=DT):
    for _ in range(quadros):
        engine.entrada.atualizar(set(teclas))
        engine.passo(dt)
