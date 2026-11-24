# Especificação funcional — Defesa Espacial (aplicação 2: jogo de nave)

| Item | Valor |
|---|---|
| Situação | **Especificação adotada nas duas implementações; execução automatizada com Pygame real registrada em 23/11/2026.** |
| Data da proposta | 21/11/2026 |
| API de referência | Engine2D **1.0.0** (tag `v1.0.0`; `engine2d/` idêntico à tag no estado analisado) |
| Vale para | A versão com Engine2D e a versão com Pygame direto, sem diferenças de regras |
| Orientador | Igor Yepes |

Depois de aprovada, esta especificação só pode ser alterada por errata numerada (seção 15), nunca para facilitar ou encurtar uma das implementações.

---

## 1. Objetivo e descrição

**Defesa Espacial** é um jogo de nave 2D. O jogador controla uma nave na parte inferior da janela e dispara projéteis contra doze inimigos que se movem em grupo na parte superior. Vence quem elimina todos os inimigos. Perde quem deixa um inimigo alcançar a linha de derrota ou encostar na nave.

O jogo foi escolhido para o segundo experimento comparativo por exigir recursos diferentes dos usados na aplicação-piloto (plataforma, câmera, gravidade) e no Labirinto (mapa fixo, paredes sólidas): objetos criados e destruídos durante a partida, intervalo de tempo entre ações, comportamento coletivo de um grupo e colisão entre objetos móveis.

**Fora do escopo desta versão:** tiros inimigos, vidas, fases ou níveis, recorde salvo, pausa, som, imagens, animações e menus de configuração.

## 2. Convenções

- Origem no canto superior esquerdo da janela; o eixo **y cresce para baixo**. Unidades em pixels e segundos.
- Todo objeto é um retângulo `(x, y, largura, altura)`, em que `(x, y)` é o canto superior esquerdo.
- As posições são números reais. O desenho usa a posição arredondada ao pixel mais próximo.
- **Colisão** é a sobreposição estrita de dois retângulos. Apenas encostar nas bordas não conta.
- **Passo de tempo:** `dt` = tempo real do quadro em segundos, limitado a **0,05 s**.
- **"Pressionar" uma tecla** significa a transição de solta para pressionada entre dois quadros consecutivos (ENTER e ESC). Segurar a tecla não repete o evento.
- Os valores numéricos da seção 3 ficarão em um arquivo de dados compartilhado (`dados.py`), importado pelas duas versões, como no Labirinto. Esse arquivo não contém lógica.

## 3. Dimensões, posições e velocidades

| Elemento | Valor |
|---|---|
| Janela | 800 × 600 px; título "Defesa Espacial"; alvo de 60 FPS |
| Nave | 48 × 24 px; posição inicial `(376, 540)` (centralizada, base em y = 564); velocidade horizontal 260 px/s; `x` limitado a `[0, 752]`; `y` constante |
| Intervalo entre disparos | 0,35 s |
| Projétil | 6 × 16 px; velocidade 420 px/s para cima; nasce em `(nave.x + 21, nave.y − 16)` |
| Inimigo | 40 × 28 px; velocidade horizontal do grupo 100 px/s; direção inicial: direita |
| Formação inicial | 3 linhas × 4 colunas; inimigo da linha `r` (0 a 2) e coluna `c` (0 a 3) em `x = 60 + 80·c`, `y = 60 + 52·r` |
| Limites laterais do grupo | borda esquerda ≤ **20** ou borda direita ≥ **780** |
| Descida por inversão | 24 px |
| Linha de derrota | y = **560** (retângulo 800 × 2 em `(0, 560)`) |
| Pontos por inimigo | 10 |

**Cores (RGB):** fundo `(15, 15, 30)`; nave `(80, 200, 120)`; inimigo `(220, 60, 60)`; projétil `(255, 230, 80)`; linha de derrota `(140, 40, 40)`; texto padrão `(255, 255, 255)`.

**Textos** (fonte padrão do Pygame, `Font(None, tamanho)`; sem acentos, como no Labirinto):

| Cena | Texto | x | y | Tamanho |
|---|---|---|---|---|
| Menu | "DEFESA ESPACIAL" | 180 | 200 | 64 |
| Menu | "Pressione ENTER para jogar" | 240 | 320 | 32 |
| Jogo (HUD) | "Pontos: N" | 20 | 15 | 28 |
| Game Over | "GAME OVER" | 250 | 200 | 64 |
| Game Over | "Pontos finais: N" | 280 | 280 | 32 |
| Game Over | "ENTER para jogar novamente" | 230 | 340 | 32 |
| Vitória | "VOCE VENCEU!" | 230 | 200 | 64 |
| Vitória | "Pontos finais: N" | 280 | 280 | 32 |
| Vitória | "ENTER para jogar novamente" | 230 | 340 | 32 |

As posições dos textos são puramente estéticas e não entram nos critérios de aceitação. Foram estimadas por analogia com o Labirinto e **ainda não foram conferidas visualmente** (não há Pygame no ambiente de redação). Se for necessário centralizar melhor, o ajuste é feito uma única vez em `dados.py`, vale para as duas versões e é registrado como errata.

## 4. Controles

| Tecla | Efeito |
|---|---|
| `A` ou `←` | Move a nave para a esquerda (jogo) |
| `D` ou `→` | Move a nave para a direita (jogo) |
| `ESPAÇO` | Dispara (jogo). **Segurar repete o disparo, respeitando o intervalo** (decisão D1) |
| `ENTER` | Menu: inicia a partida. Game Over e Vitória: inicia nova partida |
| `ESC` | Jogo: volta ao menu |
| `W`, `S`, `↑`, `↓` | Sem efeito |

Deslocamento horizontal por quadro: `(direita − esquerda) × 260 × dt`, em que `direita` vale 1 se `D` ou `→` estiver pressionada, e `esquerda` vale 1 se `A` ou `←` estiver pressionada. Com as duas direções ativas, a nave fica parada.

## 5. Cenas e transições

| De | Evento | Para |
|---|---|---|
| (início do programa) | — | menu |
| menu | ENTER | jogo (partida nova) |
| jogo | ESC | menu |
| jogo | derrota (seção 8) | gameover |
| jogo | vitória (seção 8) | vitoria |
| gameover | ENTER | jogo (partida nova) |
| vitoria | ENTER | jogo (partida nova) |

- Fechar a janela encerra o programa em qualquer cena.
- A troca de cena vale a partir do quadro seguinte ao do evento.
- **Prioridade no mesmo quadro:** derrota > vitória > ESC. (Derrota e vitória são mutuamente exclusivas, porque a verificação ocorre após a resolução dos impactos.)
- **Partida nova** reinicia todo o estado: 12 inimigos na formação inicial com direção à direita, nave na posição inicial, nenhum projétil, pontos = 0 e disparo imediatamente disponível. Nada da partida anterior permanece. Sair pelo ESC descarta a partida em andamento.

## 6. Ordem de atualização por quadro (cena Jogo)

Para cada quadro, com o `dt` definido na seção 2, as etapas ocorrem nesta ordem:

1. **Movimento.** Nave: aplica o deslocamento da seção 4 e limita `x` a `[0, 752]`. Projéteis existentes: `y −= 420·dt`. Inimigos: `x += direção·100·dt`.
2. **Inversão do grupo.** Se restam inimigos: se `direção > 0` e a maior borda direita ≥ 780, **ou** `direção < 0` e a menor borda esquerda ≤ 20, então `direção = −direção` e todos os inimigos descem 24 px (`y += 24`). A avaliação considera **somente os inimigos que ainda existem**. A condição depende do sentido do movimento para evitar inversões repetidas por causa do excesso de um quadro. Não há correção do excesso.
3. **Disparo.** `tempo_desde_disparo += dt`. Se ESPAÇO está pressionada e `tempo_desde_disparo + 1e-9 ≥ 0,35`, cria um projétil na posição da seção 3 e faz `tempo_desde_disparo = 0`. O projétil novo **não se move no quadro em que nasce**. No início da partida, `tempo_desde_disparo = 0,35`. A tolerância `1e-9` evita que o arredondamento de ponto flutuante transforme 21 quadros de 1/60 s em 22.
4. **Impactos.** Para cada projétil, em ordem de criação: se colide com algum inimigo, elimina o **primeiro** inimigo que colide (ordem: linha 0 a 2, coluna 0 a 3 da formação inicial) e remove o projétil; `pontos += 10`. Um inimigo eliminado não pode ser atingido de novo. Um projétil elimina no máximo um inimigo.
5. **Saída da tela.** Remove o projétil com `y + 16 ≤ 0`.
6. **Derrota.** Se algum inimigo restante tem `y + 28 ≥ 560`, ou colide com a nave → cena gameover.
7. **Vitória.** Se não restam inimigos → cena vitoria.
8. **ESC.** Se ESC foi pressionada e não houve troca nas etapas 6 e 7 → menu.

A ordem acima é uma decisão de especificação (D5). É implementável de forma idêntica nas duas versões, mas sua redação foi feita depois de ler a Engine2D (nela, os atores se atualizam antes do código da cena). Esse possível viés está registrado na seção 14.

## 7. Comportamento dos projéteis e dos inimigos

**Projéteis.** Sobem em linha reta a 420 px/s, sem deslocamento horizontal. Não há limite fixo de projéteis simultâneos; na prática ele é limitado pelo intervalo de disparo e pelo tempo de travessia da tela. Um projétil desaparece ao atingir um inimigo (etapa 4) ou ao sair completamente pelo topo (etapa 5).

**Inimigos.** Movem-se juntos, com a mesma velocidade e direção, sem sair da formação relativa. Não atiram, não colidem entre si e só são afetados por projéteis. Quando o grupo diminui, as inversões passam a depender apenas dos inimigos restantes, de modo que o grupo pode percorrer mais espaço lateral. A única interação dos inimigos com a nave é a derrota.

## 8. Critérios de vitória e derrota

- **Vitória:** nenhum inimigo restante após a resolução dos impactos do quadro.
- **Derrota por linha:** algum inimigo restante com `y + 28 ≥ 560`.
- **Derrota por colisão:** algum inimigo restante sobrepõe a nave (sobreposição estrita).

## 9. Requisitos funcionais

| ID | Requisito |
|---|---|
| RF01 | A janela tem 800 × 600 px e título "Defesa Espacial". |
| RF02 | O alvo de execução é 60 FPS. |
| RF03 | O `dt` de cada quadro é limitado a 0,05 s. |
| RF04 | Os gráficos usam apenas retângulos coloridos e texto; não há arquivos externos. |
| RF05 | Existem quatro cenas: menu, jogo, vitoria e gameover. |
| RF06 | Fechar a janela encerra o programa em qualquer cena. |
| RF07 | O programa começa na cena menu. |
| RF08 | No menu, ENTER inicia uma partida nova. |
| RF09 | No jogo, ESC volta ao menu. |
| RF10 | A derrota leva à cena gameover. |
| RF11 | A vitória leva à cena vitoria. |
| RF12 | Em gameover e vitoria, ENTER inicia uma partida nova. |
| RF13 | Em eventos simultâneos, a prioridade é derrota > vitória > ESC. |
| RF14 | Toda partida nova reinicia o estado completo (seção 5). |
| RF15 | A nave começa em `(376, 540)`, com 48 × 24 px. |
| RF16 | A nave move-se na horizontal a 260 px/s com `A`/`D` ou `←`/`→`. |
| RF17 | Direções opostas simultâneas resultam em nave parada. |
| RF18 | As teclas verticais não movem a nave. |
| RF19 | A nave não ultrapassa as bordas da janela (`x` em `[0, 752]`). |
| RF20 | ESPAÇO dispara; segurar a tecla repete o disparo (D1). |
| RF21 | Há no mínimo 0,35 s entre dois disparos; o primeiro disparo da partida é imediato. |
| RF22 | O projétil (6 × 16 px) nasce em `(nave.x + 21, nave.y − 16)`. |
| RF23 | O projétil sobe a 420 px/s e não se move no quadro em que nasce. |
| RF24 | O projétil é removido ao sair da tela (`y + 16 ≤ 0`). |
| RF25 | O impacto elimina o inimigo atingido e remove o projétil. |
| RF26 | Um projétil elimina no máximo um inimigo; o desempate segue a ordem da seção 6. |
| RF27 | Há 12 inimigos (40 × 28 px) em 3 linhas × 4 colunas nas posições da seção 3. |
| RF28 | O grupo move-se na horizontal a 100 px/s, começando para a direita. |
| RF29 | O grupo inverte a direção nos limites 20 e 780, avaliados sobre os inimigos restantes. |
| RF30 | Cada inversão desce todos os inimigos em 24 px. |
| RF31 | Os inimigos não disparam. |
| RF32 | Os inimigos só são afetados por projéteis. |
| RF33 | Cada inimigo eliminado soma 10 pontos. |
| RF34 | O HUD mostra "Pontos: N" durante a partida. |
| RF35 | Vence-se ao eliminar todos os inimigos. |
| RF36 | Perde-se se um inimigo atingir `y + 28 ≥ 560`. |
| RF37 | Perde-se se um inimigo colidir com a nave. |
| RF38 | Ordem de desenho: fundo, linha de derrota, inimigos, projéteis, nave, HUD. |
| RF39 | A linha de derrota é visível durante a partida (D3). |
| RF40 | Menu, gameover e vitoria exibem os textos da seção 3. |
| RF41 | Gameover e vitoria exibem "Pontos finais: N" com os pontos da partida encerrada (D2). |

## 10. Critérios de aceitação

Tolerância: posições e deslocamentos medidos com `dt = 1/60` aceitam ±1 px. Os testes posicionam objetos com folga de pelo menos 2 px em relação a qualquer fronteira de colisão (ver limitação L3). **A** = automatizável sem janela; **M** = verificação manual com janela.

| ID | Procedimento | Resultado esperado | RF | Tipo |
|---|---|---|---|---|
| CA01 | Programa recém-iniciado | Cena atual = menu | RF07 | A |
| CA02 | Menu, ENTER | Cena = jogo; estado inicial: nave em `(376, 540)`, 12 inimigos nas posições da seção 3, 0 projéteis, 0 pontos | RF08, RF14, RF15, RF27 | A |
| CA03 | Jogo, segurar `D` por 60 quadros; repetir com `→` | Δx = +260 ± 1 nas duas | RF16 | A |
| CA04 | Jogo, segurar `A` por 30 quadros; repetir com `←` | Δx = −130 ± 1 nas duas | RF16 | A |
| CA05 | Segurar `D` por 300 quadros; depois `A` por 600 | `x` = 752 e depois `x` = 0 | RF19 | A |
| CA06 | Segurar `W`, `S`, `↑`, `↓` por 30 quadros | Posição da nave inalterada | RF18 | A |
| CA07 | Segurar `A` e `D` juntas por 30 quadros | Posição inalterada | RF17 | A |
| CA08 | Primeiro quadro com ESPAÇO pressionada | Existe 1 projétil em `(nave.x + 21, nave.y − 16)` no mesmo quadro, sem ter se movido | RF20, RF21, RF22, RF23 | A |
| CA09 | Segurar ESPAÇO por 120 quadros | 6 disparos (quadros 1, 22, 43, 64, 85 e 106); o intervalo entre dois disparos nunca é menor que 0,35 s medido pela soma dos `dt` | RF20, RF21 | A |
| CA10 | Pressionar ESPAÇO no quadro 1, soltar, pressionar de novo no quadro 5 | Apenas 1 projétil existe; o segundo toque é ignorado | RF21 | A |
| CA11 | Projétil isolado por 60 quadros (sem inimigos no caminho) | Δy = −420 ± 1 | RF23 | A |
| CA12 | Projétil cuja base chega a `y ≤ 0` | O projétil deixa de existir; nenhum ponto é somado | RF24 | A |
| CA13 | Projétil posicionado para sobrepor um inimigo | Inimigo e projétil removidos; pontos = 10 | RF25, RF33 | A |
| CA14 | Projétil que sobe sem sobrepor nenhum inimigo | Todos os inimigos permanecem; pontos = 0 | RF25 | A |
| CA15 | Jogo recém-iniciado, 60 quadros sem teclas | Todos os inimigos com Δx = +100 ± 1 e mesma variação de `y` = 0 | RF28, RF32 | A |
| CA16 | Aproximar o grupo do limite direito até a maior borda direita ≥ 780 | Direção passa a esquerda; todos os inimigos descem 24 ± 1; a distância relativa entre eles é preservada | RF29, RF30 | A |
| CA17 | Idem no limite esquerdo (menor borda esquerda ≤ 20) | Direção passa a direita; descida de 24 ± 1 | RF29, RF30 | A |
| CA18 | Eliminar a coluna mais à direita e deixar o grupo seguir para a direita | A inversão ocorre quando a borda direita do inimigo restante mais à direita atinge 780, e não antes | RF29 | A |
| CA19 | Permanecer 5 s sem disparar | Nenhum projétil novo; nenhum objeto novo criado pelos inimigos | RF31 | A |
| CA20 | Inimigo posicionado com `y + 28 ≥ 560`, longe da nave | Cena = gameover | RF36, RF10 | A |
| CA21 | Inimigo posicionado sobrepondo a nave, acima da linha | Cena = gameover | RF37, RF10 | A |
| CA22 | Eliminar os 12 inimigos | Cena = vitoria; pontos = 120 | RF35, RF11, RF33 | A |
| CA23 | Jogo, ESC | Cena = menu | RF09 | A |
| CA24 | ESC e condição de derrota no mesmo quadro | Cena = gameover | RF13 | A |
| CA25 | Gameover, ENTER | Cena = jogo; estado inicial completo (CA02); pontos = 0; disparo disponível no primeiro quadro | RF12, RF14 | A |
| CA26 | Vitoria, ENTER | Idem CA25 | RF12, RF14 | A |
| CA27 | Jogo → ESC → menu → ENTER após ter pontuado | Partida nova: pontos = 0, 12 inimigos, 0 projéteis | RF09, RF14 | A |
| CA28 | Dois `dt` diferentes (1/60 e 0,05) para a mesma sequência de 1 s simulado | Deslocamentos de nave e inimigos coerentes com velocidade × tempo (±1 px por quadro simulado) | RF03 | A |
| CA29 | Executar cada versão com janela | Dimensões, título, cores, ordem de desenho, HUD, linha de derrota e textos conforme seções 3 e 9 | RF01, RF02, RF04, RF34, RF38–RF41 | M |
| CA30 | Executar cada versão com janela | A taxa de quadros se mantém próxima de 60 FPS e o programa fecha ao encerrar a janela | RF02, RF06 | M |
| CA31 | Perder e vencer em partida real | "Pontos finais: N" coincide com os pontos exibidos no HUD ao final | RF41 | M |

Esses critérios descrevem apenas estados observáveis (posição dos retângulos, número de objetos, cena atual, pontos). Cada versão terá um adaptador de teste que traduz o estado interno para essa forma; assim, os mesmos testes valem para ambas, como no Labirinto.

**Estimativa analítica (não medida), útil para o teste manual:** sem nenhum disparo, a derrota por linha ocorre em cerca de 76 s, após 16 descidas do grupo (4,4 s no primeiro trecho e 4,8 s em cada trecho seguinte).

## 11. Funcionalidades da Engine2D 1.0.0 que podem ser reutilizadas

Verificação feita lendo o código de `engine2d/` e executando trechos sem janela (Python 3.12.3). Nenhuma alteração na engine é necessária.

| Necessidade do jogo | Recurso da API 1.0.0 | Situação |
|---|---|---|
| Janela, ciclo principal, 60 FPS, `dt` limitado a 0,05 s | `Jogo(800, 600, titulo, 60, cor_fundo)` e `Jogo.iniciar` | Existe |
| Quatro cenas e troca ao fim do quadro; partida limpa a cada entrada | `adicionar_cena(nome, Classe)` cria nova instância por entrada; `ir_para` | Existe |
| Nave horizontal a 260 px/s com A/D e setas | `Ator.andar(velocidade, teclas=dict)`; passando só `esquerda` e `direita` as teclas verticais são ignoradas | Existe (verificado: Δx = 260 em 60 quadros; teclas verticais sem efeito) |
| Limite da nave nas bordas | `Ator.limitar_a(0, 0, 800, 600)` | Existe (verificado: `x` = 0 e 752) |
| Projétil que sobe sozinho | `Ator` com `vy` negativo; a engine integra o movimento | Existe |
| Impacto projétil × inimigo; inimigo × nave | `Ator.colide_com`, `Ator.encostando_em(grupo)` (sobreposição estrita, coordenadas reais) | Existe |
| Criar e remover objetos | `Cena.adicionar(ator, grupo=...)`, `Ator.remover()`, `Cena.grupo(nome)` | Existe |
| Tecla pressionada (nave, espaço) e tecla recém-pressionada (ENTER, ESC) | `Entrada.pressionada`, `Entrada.acabou_de_pressionar` | Existe |
| Pontos entre cenas | `jogo.mochila` | Existe |
| HUD com valor dinâmico | `Texto` com conteúdo em função (`lambda`) | Existe |
| Ordem de desenho | Parâmetro `camada` do `Ator` | Existe |
| Intervalo mínimo entre disparos | — | **Não existe** (temporizador próprio no jogo) |
| Criação de projéteis a partir da nave | — | **Não existe** (lógica no jogo) |
| Remoção de projéteis fora da tela | — | **Não existe** |
| Movimento coordenado do grupo de inimigos e descida | — | **Não existe** (a engine só move cada ator pela sua própria velocidade) |
| Formação em grade | — | **Não existe** |
| Colisão entre dois grupos | — | **Não existe** (laço sobre os atores no jogo) |
| Vitória e derrota | — | **Não existe** (condições no jogo) |

**Módulos esperados em uso** (a confirmar por rastreamento de importação, não por suposição): `nucleo`, `cena`, `ator`, `componente` (indireto), `movimento`, `colisao`, `entrada` e `interface`. **Sem uso previsto:** `fisica` (plataforma), `camera` (a engine cria a câmera em toda cena, mas o jogo não a usa) e `audio`. Em comparação com o Labirinto, o jogo não usa `bater_em` (sólidos) nem a resolução de colisão por eixo; o recurso de colisão usado é só a sobreposição.

## 12. Pontos que o Pygame direto precisa implementar sozinho

Janela e laço principal, leitura de eventos e teclado, detecção de tecla recém-pressionada, troca de cenas, fontes e desenho de texto, desenho dos retângulos, integração do movimento e todas as regras das seções 6 a 8. Nada disso é omitido da versão Pygame para favorecer a engine.

## 13. Regras de condução do experimento

1. Ordem de implementação: **primeiro Engine2D, depois Pygame direto**, em sessões separadas de IA, com esta mesma especificação.
2. Não modificar a engine, suas assinaturas ou seu comportamento. O teste `tests/test_api_congelada.py` e a comparação com a tag `v1.0.0` devem continuar sem diferenças.
3. Não acrescentar funcionalidades em apenas uma versão. Não pedir à IA que reduza linhas, compacte instruções ou introduza estruturas desnecessárias.
4. Não alterar arquivos nem resultados do Labirinto.
5. Lacunas da engine são resolvidas no código do jogo e registradas como limitações.
6. Cada teste só é considerado aprovado depois de executado; verificações não executadas serão listadas como pendentes.

## 14. Limitações técnicas identificadas até agora

- **L1. Pygame ausente no ambiente de redação.** Os testes automáticos da versão Engine2D rodam sem janela (`Jogo.preparar` e `Jogo.passo`). A versão Pygame direto exige o módulo `pygame` instalado, e a verificação visual (CA29 a CA31) exige janela. Enquanto isso não for possível, esses itens ficam registrados como **não executados**.
- **L2. Tempo discreto.** Impactos e derrota são verificados ao fim do movimento de cada quadro, sem varredura contínua. Com `dt` máximo de 0,05 s, um projétil se desloca no máximo 21 px por quadro, menos que a soma das alturas do projétil e do inimigo (44 px), então não há atravessamento.
- **L3. Arredondamento de colisão.** A engine compara coordenadas reais; o `pygame.Rect` do Pygame padrão usa inteiros. As duas versões podem diferir em até 1 px na fronteira exata de uma colisão. Por isso os testes usam folga de 2 px e o desenho usa posição arredondada.
- **L4. Ponto flutuante no intervalo de disparo.** Tratado pela tolerância `1e-9` (seção 6). Sem ela, a mesma regra resultaria em 21 ou 22 quadros conforme a forma de contar.
- **L5. Possível viés da própria especificação.** Esta proposta foi redigida pelo Claude depois de ler o código da Engine2D, e a ordem de atualização (seção 6) acompanha o fluxo natural da engine. O Pygame direto consegue implementá-la sem custo adicional, mas o viés fica registrado.
- **L6. Uso de IA.** Mesmo que a mesma ferramenta seja usada nas duas versões, as condições não são idênticas. Mesmo com sessões separadas, o contexto desta especificação e da análise da engine é compartilhado. Isso será descrito no registro de assistência de IA.
- **L7. Escopo de uso da engine.** O jogo não exercita física, câmera, sólidos nem áudio; os resultados valem para este conjunto de recursos e não para a engine inteira.

## 15. Decisões a aprovar e controle de alterações

| ID | Decisão proposta | Alternativa |
|---|---|---|
| D1 | Segurar ESPAÇO repete o disparo a cada 0,35 s | Um disparo por pressionamento |
| D2 | Telas de fim mostram "Pontos finais: N" (extra em ambas as versões) | Remover RF41 e CA31 |
| D3 | Linha de derrota desenhada na tela (extra em ambas) | Linha invisível |
| D4 | Valores numéricos da seção 3 (propostos pelo Claude: inimigo 40 × 28, 100 px/s, descida 24, limites 20/780, linha 560, etc.) | Outros valores |
| D5 | Ordem de atualização da seção 6 | Outra ordem |
| D6 | Tolerância de 1e-9 no intervalo e de ±1 px nas medidas | Tolerâncias diferentes |
| D7 | `dados.py` compartilhado entre as duas versões; suas linhas são contabilizadas separadamente como código comum | Constantes dentro de cada jogo |

**Aprovação para iniciar a implementação:** autorizada pelo autor após a revisão das decisões D1–D7. Depois dela, alterações só por errata numerada (ID, data, motivo, itens afetados), aplicada a **ambas** as versões e nunca motivada pelo tamanho ou pela dificuldade de uma delas.

| Erratas | Data | Motivo | Itens afetados |
|---|---|---|---|
| E01 | 21/11/2026 | Contagem do `dados.py` em separado (não excluir o custo de código compartilhado) | D7 e métricas |
| E02 | 21/11/2026 | Esclarecer a limitação da colisão discreta, sem prometer ausência de atravessamento | L2 |
