# Conferência da entrega ao orientador (30/11/2026)

Este ZIP preserva todos os itens recebidos em `Engine2D(4).zip`, incluindo histórico Git, código da engine, jogos e os **logs originais** da coleta no Windows em 23/11/2026.

## Correção isolada

Somente `scripts/capturar_cenas_tcc.py` foi atualizado para preparar os estados de pontuação **depois** de entrar nas cenas da Engine2D. Isso impede que o início da partida zere a pontuação programada no script. Os estados preparados são equivalentes: menu e jogo com 0 pontos, Game Over com 10 e vitória com 120, tanto com Engine2D quanto com Pygame direto.

Não foram alterados a API pública, a engine, as regras dos jogos, os dados históricos nem as métricas. Esta alteração do script não foi registrada em um novo commit; a pasta `.git/` mantém o histórico original.

## Capturas históricas e nova execução

As 16 imagens que já estavam em `evidencias_tcc2/WINDOWS_20261123_000748/capturas_automaticas/` **são registros históricos imutáveis**. Na tela `jogo` do Defesa Espacial, a captura antiga de Engine2D mostra 0 pontos e a de Pygame direto mostra 10 pontos. A correção no script **não altera retroativamente** essas imagens.

Para gerar novas capturas técnicas equivalentes no Windows com Pygame 2.6.1 instalado, a partir da pasta `Engine2D`, execute:

```cmd
python -m scripts.capturar_cenas_tcc evidencias_tcc2\capturas_equivalentes_atualizadas
```

Serão produzidos 16 PNGs e um `LEIA_ME.txt`. A nova execução ainda não foi feita nesta revisão porque o ambiente de conferência não possui Pygame. Se gerar as capturas, inclua a nova pasta no pacote antes de enviá-lo para substituir as imagens antigas na discussão, preservando a coleta original como histórico.

Os 142 testes aprovados em Windows continuam sendo aqueles registrados nos arquivos de 23/11/2026, não resultados de uma nova execução.
