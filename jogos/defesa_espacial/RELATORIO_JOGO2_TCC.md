# Relatório de desenvolvimento — Jogo 2: Defesa Espacial

**Estado:** duas versões implementadas; sete verificações manuais do autor aprovadas em ambas no Windows. Restam testes automatizados com Pygame real e outras conferências. Texto de apoio para o TCC 2.

## 1. Justificativa da escolha

O segundo jogo comparativo foi alterado de plataforma para nave espacial. A aplicação-piloto já utiliza movimentação lateral, gravidade, salto e câmera. O Labirinto trabalha principalmente com exploração de um cenário estático, colisão com paredes e coleta de moedas. O Defesa Espacial exige a criação e remoção de projéteis, controle do tempo entre disparos, movimentação coletiva de inimigos e detecção de impactos entre objetos móveis. O novo conjunto de regras permite observar quais partes da engine são reutilizáveis fora do cenário usado para estabilizar a API.

Essa mudança deve ser comunicada ao orientador, pois altera o planejamento inicialmente previsto no TCC 1.

## 2. Especificação funcional

O jogo tem janela de 800 × 600 pixels e taxa-alvo de 60 FPS. A nave fica na parte inferior e se movimenta apenas para os lados. O espaço dispara projéteis, respeitando um intervalo mínimo de 0,35 s; segurar a tecla repete o disparo. Doze inimigos aparecem em três linhas e quatro colunas. O grupo se desloca horizontalmente, troca de sentido ao alcançar os limites e desce 24 pixels a cada inversão.

O jogador recebe dez pontos por inimigo destruído. A vitória acontece quando todos os inimigos são eliminados; a derrota ocorre se algum inimigo atingir a linha inferior ou colidir com a nave. Menu, jogo, vitória e derrota são as quatro cenas da aplicação. As duas implementações utilizam os mesmos valores, textos, cores e critérios de aceitação, conforme `ESPECIFICACAO.md`.

## 3. Implementação com Engine2D

A versão com Engine2D utiliza `Jogo` para administrar o ciclo principal e as trocas de cena, `Cena` para organizar os estados e `Ator` para representar nave, inimigos e projéteis. O controle horizontal da nave usa `andar()` com apenas os comandos da esquerda e da direita, além de `limitar_a()` para manter a nave dentro da janela. O HUD utiliza `Texto` e a pontuação permanece na `mochila` do jogo.

O comportamento coletivo dos inimigos, o temporizador de disparos, a criação de projéteis e as regras de vitória e derrota foram implementados no próprio código da aplicação. A engine não oferece esses comportamentos completos. Nenhum arquivo de `engine2d/` precisou ser modificado.

## 4. Implementação direta com Pygame

A versão direta organiza as mesmas cenas e regras em uma classe própria. Nela, o código da aplicação controla o ciclo de execução, os eventos de janela, a leitura do teclado, as posições dos objetos, o tempo decorrido, a detecção de colisões e a apresentação gráfica. O desenho utiliza retângulos e textos do Pygame, sem imagens externas.

Em ambas as versões, as posições são mantidas como números de ponto flutuante e desenhadas com arredondamento. A versão direta usa `pygame.Rect` para os testes de sobreposição, enquanto a engine verifica as coordenadas reais. Diferenças de arredondamento na fronteira de uma colisão constituem uma limitação a ser verificada no teste diferencial com Pygame real.

## 5. Testes e verificação

Foram escritos 22 testes sem janela para os comportamentos principais, com adaptadores para as duas implementações, além de um teste diferencial de sequência de comandos. Na execução deste ambiente, os **22 testes da versão Engine2D passaram**. Os 22 testes da versão direta e o diferencial foram ignorados porque a biblioteca Pygame não está instalada. O restante da suíte, já existente no projeto, manteve seus resultados: ao todo, 83 testes passaram e 42 ficaram sem execução.

Para revisar a lógica básica da versão direta, foi usado provisoriamente um objeto de simulação para as teclas e retângulos do Pygame. Esse diagnóstico passou nos 23 casos direcionados, mas **não é teste com Pygame real**, não comprova renderização e não integra a contagem oficial acima.

O autor executou posteriormente as duas versões em Windows e relatou sete verificações manuais aprovadas em cada uma: movimento com A/D e setas, disparos repetidos com ESPAÇO, dez pontos por inimigo, vitória ao eliminar todos, derrota ao alcançar a linha inferior, reinício com ENTER e pontuação zerada e retorno ao menu com ESC. Esses resultados constam em `VALIDACAO_MANUAL.md` e são independentes da suíte automatizada. Ainda faltam versões exatas do ambiente, evidências gráficas, medição de FPS e testes de limites e fronteiras.

## 6. Métricas de código

A contagem foi realizada por `scripts/metricas_tcc.py`, que usa a árvore sintática do Python para excluir docstrings e desconsidera linhas em branco e linhas formadas apenas por comentários. Os módulos da engine, o código específico das aplicações e os dados compartilhados são contabilizados separadamente. Testes não entram no total dos jogos.

| Métrica | Labirinto | Defesa Espacial | Total |
|---|---:|---:|---:|
| Código específico do jogo com Engine2D (LOC) | 69 | 98 | 167 |
| Código específico do jogo em Pygame direto (LOC) | 104 | 138 | 242 |
| Redução do código específico (%) | 33,65% | 28,99% | 30,99% |

A engine possui 463 LOC, enquanto os arquivos de dados comuns somam 64 LOC. Ao contabilizar o código da engine, a economia de linhas dentro de duas aplicações não compensa o custo inicial: infraestrutura e jogos com engine somam 630 LOC, contra 242 LOC das aplicações diretas. Com os dados comuns incluídos em ambos, os totais passam a 694 e 306 LOC, respectivamente.

A comparação não permite afirmar que uma abordagem produz código de maior qualidade, que o desenvolvimento foi mais rápido ou que usuários aprenderiam melhor. Os valores descritos são provisórios até a execução documentada dos testes restantes com Pygame real e a revisão dos resultados; as verificações manuais já relatadas não equivalem à execução completa da suíte automatizada.

## 7. Reutilização e limitações

As duas aplicações usam, sem alterações, as estruturas de núcleo (`nucleo.py`), cenas (`cena.py`), atores (`ator.py`), entrada (`entrada.py`), movimento (`movimento.py`), colisões (`colisao.py`) e textos (`interface.py`), com composição indireta por `componente.py`. O jogo espacial não usa física de plataforma, câmera ativa nem áudio. No Defesa Espacial, a utilização de colisões limita-se a testes de sobreposição; a resolução contra paredes, presente no Labirinto, não é necessária.

A reutilização da engine não significa que todas as regras dos dois jogos estejam prontas. Os comportamentos próprios do Defesa Espacial continuam exigindo código específico. Os módulos reutilizados e o seu uso previsto estão discriminados em `MATRIZ_REUTILIZACAO.md`.

## 8. Uso de assistência de IA

O Claude auxiliou na definição e na conferência de compatibilidade da especificação inicial. A implementação das duas versões e a preparação de testes e métricas tiveram assistência do ChatGPT. As duas versões foram produzidas no mesmo contexto de assistência, em ordem Engine2D e depois Pygame direto, com uma especificação comum previamente registrada. Portanto, não é correto afirmar que foram implementadas em sessões independentes ou que a utilização da mesma IA garante imparcialidade.

A assistência também foi utilizada para revisar o texto explicativo. A verificação efetiva das implementações, as decisões sobre o escopo e a responsabilidade pelos resultados permanecem com o autor, que deverá executar os testes reais e conferir o código antes da apresentação.

## 9. Próximas etapas

Registrar as versões de Python/Pygame do computador Windows e evidências das telas, executar a suíte automatizada com Pygame real, comparar as implementações quadro a quadro e revisar possíveis divergências de bordas de colisão. Depois, confirmar com o orientador o novo gênero do segundo jogo e atualizar a seção de resultados do TCC 2.


## Atualização da validação — 23/11/2026

O autor executou a coleta com **Pygame 2.6.1 e Python 3.11.0 no Windows**. A suíte original passou com 125/125 testes, os casos-limite com 16/16 e a regressão da C01 com 1/1; zero falhas, erros e ignorados. As capturas geradas automaticamente são cenas preparadas e devem ser diferenciadas das verificações manuais de jogabilidade. Consulte `ANDAMENTO_TCC2.md` e `RESULTADO_WINDOWS_20261123.md` para o relatório consolidado. Os resultados anteriores presentes neste arquivo permanecem como histórico, não como situação atual.
