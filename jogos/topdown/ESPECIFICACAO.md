# Especificação funcional — Labirinto (aplicação 1: top-down)

Vale para as duas implementações (Pygame direto e com Engine2D v1.0.0). Medidas, cores, mapa e textos
estão em `dados.py`. Recursos gráficos: apenas retângulos coloridos e texto (sem imagens nem som).

## Registro de desenvolvimento

As duas implementações descritas nesta especificação contaram com apoio de ferramentas de inteligência artificial durante a implementação e a revisão do código. Esse apoio foi utilizado em ambas as versões para procurar condições mais semelhantes de desenvolvimento, mas não garante, por si só, ausência de vieses. A comparação se baseia nos requisitos e critérios de aceitação comuns e deve registrar essa limitação na documentação do TCC.

## Cenas e transições
| De | Evento | Para |
|---|---|---|
| menu | ENTER | jogo (partida nova) |
| jogo | ESC | menu |
| jogo | jogador toca em um inimigo | gameover |
| jogo | jogador com as 5 moedas toca na saída | vitoria |
| gameover | ENTER | jogo (partida nova) |
| vitoria | ENTER | menu |
Fechar a janela encerra o programa em qualquer cena. Em caso de eventos simultâneos, a prioridade é: gameover > vitoria > ESC.

## Regras do jogo
1. **Jogador** (quadrado 28 px) começa em (60, 60). Move-se com setas ou WASD a 200 px/s.
2. **Diagonal normalizada:** com duas teclas de direção, a velocidade total continua 200 px/s.
3. **Paredes** bloqueiam o jogador. Ao bater, ele desliza ao longo da parede (movimento resolvido por eixo, X depois Y).
4. **Moedas** (5): ao tocar, somem e o contador sobe.
5. **Inimigos** (2, quadrados de 24 px) patrulham na vertical a 120 px/s entre o topo mínimo e a base máxima de `dados.py`, invertendo o sentido ao atingir o limite. Não colidem com paredes.
6. **Saída** (retângulo azul): só leva à vitória se as 5 moedas foram coletadas; sem elas, nada acontece.
7. **HUD:** texto "Moedas: n/5" fixo no canto superior esquerdo, desenhado por último.
8. **Ordem de desenho:** fundo, paredes, moedas, saída, inimigos, jogador, HUD.
9. **Passo de tempo:** dt = tempo do quadro em segundos, limitado a 0,05 s. Alvo de 60 FPS.
10. "Tocar" = sobreposição de retângulos; apenas encostar nas bordas não conta.

## Critérios de aceitação (testados em `tests/test_topdown.py`, iguais para as duas versões)
C1 menu → ENTER → jogo · C2 move nas 4 direções a ~200 px/s · C3 diagonal ~200 px/s · C4 paredes bloqueiam ·
C5 desliza ao longo da parede · C6 moeda some e contador sobe · C7 inimigo mata → gameover → ENTER reinicia limpo ·
C8 saída sem moedas não vence; com 5 moedas vence · C9 ESC volta ao menu · C10 inimigos patrulham e invertem nos limites ·
C11 vitoria → ENTER → menu.
