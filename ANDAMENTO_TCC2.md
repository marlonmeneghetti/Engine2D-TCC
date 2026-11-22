# Engine2D — andamento do TCC 2

Este arquivo registra o estado parcial do projeto em 21 de novembro de 2026. A API está fixada na versão 1.0.0 para os experimentos; isso **não** significa que o TCC esteja finalizado.

## Trabalho desenvolvido

- Engine2D em Python/Pygame com módulos de cenas, atores, entrada, movimentação, física de plataforma, colisões, câmera, áudio e texto.
- Aplicação-piloto de plataforma, utilizada no desenvolvimento da API.
- Primeiro jogo comparativo: **Labirinto** em Pygame direto e com Engine2D.
- Segundo jogo comparativo: **Defesa Espacial** nas mesmas duas condições, com disparos, inimigos em formação e telas de encerramento.
- Especificações funcionais e critérios de aceitação para os dois jogos.
- Script `scripts/metricas_tcc.py` para contabilizar código específico, infraestrutura e arquivos de dados comuns separadamente.

O segundo jogo substituiu a proposta inicial de plataforma por apresentar características diferentes da aplicação-piloto. Essa alteração deverá ser confirmada pelo orientador antes da versão final do texto.

## Uso de inteligência artificial

O Claude auxiliou na elaboração da especificação do Defesa Espacial e na análise de compatibilidade com a API. A implementação inicial das duas versões deste jogo, os testes e o script de métricas receberam assistência do ChatGPT. Não foram solicitadas otimizações para diminuir artificialmente as linhas de uma das versões. Como ambas foram implementadas no mesmo contexto de assistência, isso constitui uma limitação metodológica que deve ser explicitada.

O Labirinto também contou com auxílio de IA nas duas versões. Na documentação do TCC, ferramentas de IA foram utilizadas para revisar a redação, organizar informações e padronizar a apresentação. As decisões e os resultados técnicos precisam ser compreendidos, conferidos e assumidos pelo autor.

## Estado dos testes

| Grupo | Testes executados e aprovados | Não executados |
|---|---:|---:|
| Engine2D, piloto e Labirinto (testes anteriores) | 61 | 19 |
| Defesa Espacial — versão Engine2D, sem janela | 22 | 0 |
| Defesa Espacial — versão Pygame direto | 0 | 22 |
| Defesa Espacial — equivalência entre versões | 0 | 1 |
| **Total da suíte de testes** | **83** | **42** |

As verificações pendentes dependem de Pygame real. Uma simulação isolada de parte da API de Pygame (teclado e `Rect`) foi usada apenas como diagnóstico do jogo direto; **ela não substitui a execução com a biblioteca real**. A execução visual das duas versões ainda não foi registrada.

## Contagem de código — resultados provisórios

| Item | Código específico com Engine2D | Pygame direto |
|---|---:|---:|
| Labirinto | 69 | 104 |
| Defesa Espacial | 98 | 138 |
| **Soma dos dois jogos** | **167** | **242** |

A infraestrutura Engine2D tem 463 linhas pela regra de contagem adotada, e os dois arquivos `dados.py` somam 64 linhas, compartilhadas entre as duas abordagens. Incluindo infraestrutura, jogos e dados, os totais são 694 linhas na abordagem com engine e 306 na abordagem Pygame direto, diferença de 388 linhas. A economia de código específico observada nos dois jogos **não compensou** o investimento inicial na implementação da engine dentro do conjunto avaliado. Isso é uma constatação quantitativa provisória, não uma avaliação de qualidade, tempo ou dificuldade de desenvolvimento.

Os números podem ser reproduzidos com:

```bash
python -m scripts.metricas_tcc
```

## Etapas pendentes

1. Instalar o Pygame e executar os dois jogos do Defensa Espacial, conferindo janela, controles, HUD, aparência, vitória e derrota.
2. Executar novamente todos os testes automatizados com Pygame real; registrar versões de Python/Pygame, sistema operacional e resultados.
3. Revisar a equivalência das implementações, especialmente perto dos limites de colisão.
4. Confirmar com o professor Igor a troca do segundo jogo e as limitações relacionadas à assistência de IA.
5. Conferir a matriz de reutilização, consolidar os resultados e atualizar o TCC 2. Tempo de implementação e erros não foram medidos de maneira controlada e não devem ser estimados retrospectivamente.

A documentação detalhada do segundo jogo está em `jogos/defesa_espacial/RELATORIO_JOGO2_TCC.md`.
