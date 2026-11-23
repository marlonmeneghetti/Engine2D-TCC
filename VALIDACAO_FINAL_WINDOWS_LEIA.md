# Validação final no Windows — TCC 2

## Como executar

1. Extraia o arquivo ZIP, entre na pasta **Engine2D** (contém `requirements.txt`).
2. Dê dois cliques no arquivo `TCC2_VALIDAR_WINDOWS.bat`.
3. Aguarde o término. Ao final, a pasta `evidencias_tcc2/` e um ZIP `WINDOWS_aaaammdd_hhmmss.zip` serão criados.
4. Envie o ZIP de evidências para análise antes de atualizar os resultados do TCC.

Alternativa pelo CMD:

```cmd
python -m pip install -r requirements.txt
python -m scripts.validacao_completa_tcc
```

## Como interpretar

- **125 testes originais:** os testes do projeto antes da inclusão dos casos-limite.
- **16 casos-limite:** 8 cenários aplicados à Engine2D e os mesmos 8 aplicados à versão Pygame direto.
- **Ignorados (skipped):** não executados; não significam falhas nem aprovações.
- **Falhas / erros:** são problemas que precisam ser analisados e registrados antes de corrigir.
- **Capturas técnicas:** 16 PNGs produzidos pelo renderizador Pygame para as quatro telas dos dois jogos nas duas implementações. Elas são cenas *preparadas pelo script*; não comprovam navegação/jogabilidade manual.

O script não altera arquivos Python em `engine2d/` nem nos jogos. O arquivo Git original é mantido.

## Capturas manuais adicionais

Abra cada jogo e use `Win + Shift + S` para salvar exemplos reais de **menu**, **partida**, **vitória** e **game over** das duas versões. Salve em uma pasta `evidencias_manuais` com nomes descritivos, por exemplo `defesa_engine_vitoria.png` e `labirinto_pygame_gameover.png`. Anote a data da captura e a versão do projeto. Não apresente as capturas técnicas preparadas como se fossem jogabilidade manual.

## Testes de fronteira adicionais

Os oito casos do arquivo `validacao_extras/test_casos_limite.py` verificam: (1) x=0 e x=752 da nave; (2) remoção do projétil na borda superior exata; (3) encostar sem sobrepor não causa impacto; (4) sobreposição mínima causa impacto; (5) contato versus sobreposição com a nave; (6) derrota exatamente na linha y=560; (7) dois projéteis no mesmo inimigo contam apenas um ponto; (8) vitória tem prioridade sobre ESC no mesmo quadro.

Esses cenários não substituem a inspeção visual; isolam condições precisas e repetíveis. Uma diferença de arredondamento entre `pygame.Rect` (inteiros) e as coordenadas reais da engine precisa ser registrada como uma limitação caso apareça.

## Tempo e erros de desenvolvimento — protocolo honesto

As versões dos jogos estão prontas: não é possível recuperar retrospectivamente, de forma controlada, o tempo de criação e o número de erros ocorridos durante a programação. Registre apenas **atividades novas** a partir daqui usando `REGISTRO_TEMPO_ERROS.csv`: hora de início, hora de término, atividade, ambiente, erro distinto, descrição da causa, solução e evidência. Pausas devem ser registradas e descontadas. Não use os testes da suíte como se fossem o número de erros cometidos durante a implementação.

## Assistência de IA

A descrição deve refletir o que aconteceu: IA auxiliou na especificação, implementação/revisão dos jogos e revisão/formatação da documentação. Não altere a atribuição para sugerir que a IA apenas corrigiu ortografia se ela também gerou código. A participação e as decisões do estudante devem ser explicadas sem exagerar nem ocultar o apoio.

## Cronometragem de atividades futuras

Para medir de maneira controlada novas atividades (correções, ajustes ou testes), execute:

```cmd
python -m scripts.registrar_sessao_tcc
```

Siga as instruções: registre a atividade, inicie, pause/retome quando necessário, encerre e informe os erros **distintos** realmente observados. O arquivo `evidencias_tcc2/REGISTRO_SESSOES_CONTROLADAS.csv` registra os horários e a duração ativa. Essas medidas são do trabalho de validação/correção realizado agora, não do tempo histórico de desenvolvimento integral dos jogos.
