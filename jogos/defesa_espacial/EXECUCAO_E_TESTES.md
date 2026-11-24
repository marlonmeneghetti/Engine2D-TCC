# Como executar e validar o Defesa Espacial

A partir da pasta `Engine2D`, com Python 3.10 ou superior:

```bash
python -m pip install -r requirements.txt
python -m jogos.defesa_espacial.com_engine.jogo
python -m jogos.defesa_espacial.pygame_direto.jogo
```

Execute as duas versões separadamente. Comandos de controle: A/D ou setas laterais movem; ESPAÇO dispara; ENTER inicia/reinicia; ESC retorna ao menu durante a partida. O jogo contém 12 inimigos, projéteis e contagem de pontos. Não utiliza recursos externos.

Para conferir a lógica automaticamente:

```bash
python -m unittest tests.test_defesa_espacial -v
python -m unittest discover -s tests -t . -v
```

Para recalcular as métricas:

```bash
python -m scripts.metricas_tcc --json jogos/defesa_espacial/RESULTADOS_METRICAS.json
```

## Checklist para inspeções manuais complementares (não confundir com os testes automatizados)

- [ ] Janela de 800 × 600, título e cores correspondem à especificação (CA29).
- [ ] Menu aparece e ENTER inicia a partida.
- [ ] A/D e setas laterais controlam a nave, sem movimento vertical.
- [ ] A nave para nas bordas.
- [ ] ESPAÇO dispara e, ao segurar, repete a cada 0,35 segundo aproximadamente.
- [ ] Projéteis desaparecem ao atingir inimigos ou sair da tela.
- [ ] Os inimigos se movimentam juntos e descem quando invertem o sentido.
- [ ] A pontuação aumenta em dez por inimigo eliminado e aparece no HUD.
- [ ] ESC durante a partida volta ao menu.
- [ ] Se um inimigo alcançar a linha de derrota, aparece Game Over.
- [ ] Ao destruir os doze inimigos, aparece a tela de vitória.
- [ ] A pontuação final apresentada corresponde ao HUD da partida (CA31).
- [ ] ENTER nas telas finais reinicia com zero pontos, doze inimigos e nave centralizada.
- [ ] FPS próximos de 60 e fechar a janela encerra o processo (CA30).

**Registrar:** data, Windows/Linux/macOS, versão do Python, versão do Pygame, resultados dos testes, eventuais erros e capturas de tela das duas versões. Não marque itens como realizados sem executá-los.

**Situação atual (24/11/2026):** o autor relatou sete verificações manuais aprovadas em cada versão. O reteste com Pygame real realizado em Windows (Python 3.11.0, Pygame 2.6.1) registrou 125 testes principais, 16 casos-limite e um teste de regressão da correção C01 aprovados. As 16 capturas automáticas de cenas estão no pacote de evidências. Itens adicionais de inspeção manual devem continuar sem marcação até a observação direta.
