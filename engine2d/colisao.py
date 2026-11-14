"""Colisão retangular (AABB) e movimento com resolução por eixo."""

import math


def sobrepoe(a, b):
    """True se os retângulos de dois atores se sobrepõem (encostar não conta)."""
    return (
        a.x < b.x + b.largura
        and a.x + a.largura > b.x
        and a.y < b.y + b.altura
        and a.y + a.altura > b.y
    )


def iterar_atores(fontes):
    """Percorre atores soltos ou grupos (listas) de atores."""
    for fonte in fontes:
        if hasattr(fonte, "largura"):
            yield fonte
        else:
            yield from fonte


def encostando_em(ator, grupo):
    """Atores ativos do grupo que se sobrepõem ao ator."""
    return [o for o in iterar_atores([grupo]) if o is not ator and o.ativa and sobrepoe(ator, o)]


def _mover_eixo(e, delta, eixo):
    """Move em um eixo e corrige a posição ao bater em um sólido. Devolve True se bloqueou."""
    if eixo == "x":
        e.x += delta
    else:
        e.y += delta
    bloqueou = False
    for s in iterar_atores(e.solidos):
        if s is e or not s.ativa or not sobrepoe(e, s):
            continue
        bloqueou = True
        if eixo == "x":
            e.x = s.x - e.largura if delta > 0 else s.x + s.largura
            e.vx = 0.0
        else:
            if delta > 0:
                e.y = s.y - e.altura
                e.no_chao = True
            else:
                e.y = s.y + s.altura
            e.vy = 0.0
    return bloqueou


def mover_com_colisao(e, dt):
    """Aplica a velocidade do ator por `dt` segundos, respeitando seus sólidos.

    O deslocamento é dividido em passos pequenos para que objetos rápidos
    não atravessem obstáculos finos.
    """
    dx, dy = e.vx * dt, e.vy * dt
    e.no_chao = False
    passo_max = max(1.0, min(e.largura, e.altura) / 2)
    n = max(1, math.ceil(max(abs(dx), abs(dy)) / passo_max))
    sx, sy = dx / n, dy / n
    for _ in range(n):
        if sx and _mover_eixo(e, sx, "x"):
            sx = 0.0
        if sy and _mover_eixo(e, sy, "y"):
            sy = 0.0
