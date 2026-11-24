# Relatório de desenvolvimento — Jogo 2: Defesa Espacial

**Estado (24/11/2026):** duas versões implementadas; sete verificações manuais relatadas como aprovadas em ambas e reteste registrado no Windows com 142 testes automatizados aprovados. Este relatório complementa o TCC 2.

## 1. Justificativa da escolha

O segundo jogo comparativo foi alterado de plataforma para nave espacial. A aplicação-piloto já utiliza movimentação lateral, gravidade, salto e câmera. O Labirinto trabalha principalmente com exploração de um cenário estático, colisão com paredes e coleta de moedas. O Defesa Espacial exige a criação e remoção de projéteis, controle do tempo entre disparos, movimentação coletiva de inimigos e detecção de impactos entre objetos móveis. O novo conjunto de regras permite observar quais partes da engine são reutilizáveis fora do cenário usado para estabilizar a API.

A mudança em relação à proposta inicial de plataforma foi registrada como decisão de escopo, para avaliar mecânicas diferentes do piloto.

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

A primeira avaliação sem Pygame instalado permitiu executar parte da lógica: 83 testes aprovados e 42 ignorados. Esse resultado foi preliminar. A coleta enviada pelo autor, realizada em **Windows, Python 3.11.0 e Pygame 2.6.1 em 23/11/2026**, registrou **125/125 testes da suíte original**, **16/16 testes adicionais de casos-limite** e **1/1 teste de regressão C01**, com **zero falhas, erros e ignorados**.

O autor também relatou sete comportamentos observados em ambas as versões: movimentação, disparos, pontuação, vitória, derrota, reinício e retorno ao menu. São verificações manuais, distintas dos testes automatizados. A coleta produziu 16 capturas de cenas preparadas usando Pygame real; elas não demonstram uma partida completa jogada manualmente. Logs, imagens e ambiente estão preservados em `evidencias_tcc2/WINDOWS_20261123_000748/`.

O uso de IA na implementação e o fato de as versões terem sido construídas pelo mesmo processo continuam como limitações metodológicas, mesmo com todos os testes aprovados.

## 6. Métricas de código

A contagem foi realizada por `scripts/metricas_tcc.py`, que usa a árvore sintática do Python para excluir docstrings e desconsidera linhas em branco e linhas formadas apenas por comentários. Os módulos da engine, o código específico das aplicações e os dados compartilhados são contabilizados separadamente. Testes não entram no total dos jogos.

| Métrica | Labirinto | Defesa Espacial | Total |
|---|---:|---:|---:|
| Código específico do jogo com Engine2D (LOC) | 69 | 98 | 167 |
| Código específico do jogo em Pygame direto (LOC) | 104 | 138 | 242 |
| Redução do código específico (%) | 33,65% | 28,99% | 30,99% |

A engine original possui 463 LOC, e a correção C01 acrescentou duas linhas, chegando a **465 LOC**. Os arquivos de dados comuns somam 64 LOC. Incluindo a engine e o código dos dois jogos, a solução com engine soma **632 LOC**, contra 242 LOC dos jogos em Pygame direto. Com os dados comuns incluídos em ambas, os totais chegam a **696 e 306 LOC**, respectivamente. A economia no código específico não compensou o custo inicial nas duas aplicações analisadas.

A comparação não permite afirmar que uma abordagem produz código de maior qualidade, que o desenvolvimento foi mais rápido ou que usuários aprenderiam melhor. Os resultados se aplicam aos jogos e às condições verificadas; a aprovação da suíte automatizada não elimina os possíveis vieses metodológicos.

## 7. Reutilização e limitações

As duas aplicações usam, sem alterações, as estruturas de núcleo (`nucleo.py`), cenas (`cena.py`), atores (`ator.py`), entrada (`entrada.py`), movimento (`movimento.py`), colisões (`colisao.py`) e textos (`interface.py`), com composição indireta por `componente.py`. O jogo espacial não usa física de plataforma, câmera ativa nem áudio. No Defesa Espacial, a utilização de colisões limita-se a testes de sobreposição; a resolução contra paredes, presente no Labirinto, não é necessária.

A reutilização da engine não significa que todas as regras dos dois jogos estejam prontas. Os comportamentos próprios do Defesa Espacial continuam exigindo código específico. Os módulos reutilizados e o seu uso previsto estão discriminados em `MATRIZ_REUTILIZACAO.md`.

## 8. Uso de assistência de IA

O Claude auxiliou na definição e na conferência de compatibilidade da especificação inicial. A implementação das duas versões e a preparação de testes e métricas tiveram assistência do ChatGPT. As duas versões foram produzidas no mesmo contexto de assistência, em ordem Engine2D e depois Pygame direto, com uma especificação comum previamente registrada. Portanto, não é correto afirmar que foram implementadas em sessões independentes ou que a utilização da mesma IA garante imparcialidade.

A assistência também foi utilizada para revisar o texto explicativo. A verificação efetiva das implementações, as decisões sobre o escopo e a responsabilidade pelos resultados permanecem com o autor. O reteste com Pygame real e seus registros foram posteriormente encaminhados pelo autor.

## 9. Situação ao final da avaliação

A validação automatizada prevista foi registrada em 23/11/2026, com 142 testes aprovados. O registro complementar de 24/11/2026 documenta 4,858 minutos de verificação manual posterior ao desenvolvimento e nenhum erro observado naquela sessão. Não existem medições controladas do tempo histórico de implementação das duas versões, e isso não deve ser apresentado como se tivesse sido coletado. As capturas automáticas e a inspeção manual constituem evidências diferentes.

Os arquivos detalhados de métricas, testes e capturas são materiais suplementares que permitem verificar os dados resumidos no TCC.
