# Orientações para concluir a validação do TCC 2

**Estado em 22/11/2026:** duas aplicações comparativas com duas implementações cada; o autor relatou execução equivalente do Labirinto e aprovação dos sete comportamentos manuais do Defesa Espacial. Em um ambiente Linux sem Pygame, 125 testes foram descobertos: 83 aprovados, 42 ignorados, 0 falhas. Isso **não é** o resultado da suíte no Windows do autor.

## 1. Coleta automatizada no Windows

1. Abra a pasta principal do projeto, aquela que contém `engine2d`, `jogos` e `requirements.txt`.
2. No terminal, execute `python -m pip install -r requirements.txt`, se necessário.
3. Dê dois cliques em `COLETA_FINAL_WINDOWS.bat` ou execute `python -m scripts.coletar_evidencias_tcc`.
4. Abra a nova subpasta dentro de `evidencias_tcc2/` e confira os arquivos `resumo_execucao.json`, `testes_automatizados.txt`, `metricas.json`, `verificacao_api.txt` e `estado_git.txt`.
5. Verifique a contagem de **aprovados, ignorados e falhos**. Um teste ignorado não foi aprovado. Se houver falhas, preserve o log antes de qualquer correção e comunique ao orientador.

O registro contém versões de Python e Pygame, sistema operacional, data, commit Git, resultado da comparação dos módulos da engine com a tag `v1.0.0`, hashes SHA-256 e métricas recalculadas. A instalação da biblioteca não deve modificar o código da engine.

## 2. Evidências visuais

Nas quatro execuções abaixo, abra pelo terminal e tire uma captura de tela do **menu**, da **partida**, da **vitória** e da **derrota** (quando aplicável). Use nomes identificáveis: `labirinto_engine_menu.png`, `defesa_pygame_vitoria.png` etc.

```
python -m jogos.topdown.com_engine.jogo
python -m jogos.topdown.pygame_direto.jogo
python -m jogos.defesa_espacial.com_engine.jogo
python -m jogos.defesa_espacial.pygame_direto.jogo
```

Confira as posições e textos a partir de cada `ESPECIFICACAO.md`. Não marque como verificado algo que não foi observado. Registre a data, a versão do programa e o resultado no roteiro de testes.

## 3. Conferência funcional restante

- **Labirinto:** conferir C1 a C11 e a equivalência nas duas versões, incluindo colisão em paredes, diagonal, moedas, inimigos, vitória e reinício.
- **Defesa Espacial:** os sete comportamentos relatados pelo autor estão registrados em `jogos/defesa_espacial/VALIDACAO_MANUAL.md`. Confirmar também taxa-alvo de FPS, tamanho da janela, intervalo de 0,35 s, limites exatos de movimentação, descarte de projéteis, limites de colisão e estado inicial completo após reinício.
- Guardar os resultados **das duas versões**, usando a mesma especificação, de preferência em tabela por critério, inclusive diferenças encontradas.

## 4. Limites e aprovação acadêmica

- O professor Igor ainda precisa confirmar expressamente a substituição do segundo jogo originalmente previsto por Defesa Espacial.
- Solicitar avaliação do texto final, da descrição da assistência de IA e da metodologia de comparação.
- O TCC avalia linhas de código, custo da infraestrutura e reutilização, **não** demonstra superioridade geral da engine ou ganho de aprendizagem.
- Revisar título, referências e normas de formatação específicas do IFFar antes do depósito.
- Não estimar tempo de desenvolvimento nem quantidade de erros sem registro observável.

## 5. Informações de reprodutibilidade já verificadas no pacote

- API congelada: a pasta `engine2d/` não apresenta diferenças para a tag `v1.0.0` na verificação por Git realizada durante a auditoria.
- Linhas de código obtidas do script `scripts/metricas_tcc.py`: engine = 463; Labirinto com engine = 69; Labirinto direto = 104; Defesa com engine = 98; Defesa direto = 138; dados compartilhados = 64.
- A matriz em `jogos/defesa_espacial/MATRIZ_REUTILIZACAO.md` registra o emprego de oito módulos em ambas as aplicações (um indireto): `nucleo`, `cena`, `ator`, `entrada`, `movimento`, `colisao`, `componente` e `interface`.
