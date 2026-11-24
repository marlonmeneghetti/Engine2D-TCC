# Procedimento histórico de reteste no Windows — correção C01

Os logs originais de `WINDOWS_20261122_235159.zip` registraram **124 testes aprovados, um erro e nenhum teste ignorado** na suíte de 125 testes. Os **16 casos-limite foram aprovados**. A correção C01 foi adicionada após essa execução e **foi aprovada no reteste com Pygame real realizado em 23/11/2026** (125/125 na suíte principal, 16/16 casos-limite e 1/1 regressão, sem erros ou ignorados). As instruções abaixo foram preservadas como procedimento reproduzível.

## Procedimento

1. Preserve o ZIP de evidências anterior como registro histórico. Faça uma cópia de segurança de seu projeto antes de substituir arquivos.
2. Use o projeto atualizado, que inclui `engine2d/nucleo.py`, `CORRECOES_POS_CONGELAMENTO.md`, `validacao_extras/test_reinicio_fontes.py` e o coletor de evidências atualizado.
3. Abra a pasta principal `Engine2D` no Explorador de Arquivos; nela ficam `requirements.txt` e `TCC2_VALIDAR_WINDOWS.bat`.
4. Dê dois cliques em `TCC2_VALIDAR_WINDOWS.bat`. Não feche o terminal. Alternativamente, abra `cmd` nessa pasta e execute:

   ```cmd
   python -m scripts.validacao_completa_tcc
   ```

5. Ao final, confira os **três grupos**: suíte original (125 testes), casos-limite (16) e regressão de fontes (1). O objetivo é que todos estejam aprovados, sem erros ou ignorados.
6. Localize o novo `WINDOWS_*.zip` em `evidencias_tcc2`, preferencialmente com data diferente do registro anterior, e envie esse arquivo para conferência.
7. Se ainda houver erro, preserve todo o log; não edite resultados nem marque a correção como concluída.

## Observações importantes

- O Git não estava disponível na primeira coleta em Windows; isso deixou a verificação via comando Git **não executada**, e não reprovada. Pode-se instalar o Git para que novos registros incluam o commit e a comparação com a tag. A correção C01 **deve aparecer como diferença interna** em relação à tag `v1.0.0`, e isso é esperado e documentado.
- A correção não muda nenhuma assinatura da API pública. O teste `tests/test_api_congelada.py` permanece na suíte original.
- O código da engine passou de 463 para **465** linhas na contagem adotada, por duas instruções acrescentadas. Não alterar os resultados históricos da execução anterior.
- As 16 imagens automáticas não substituem fotos/capturas manuais feitas durante uma partida.
- Registro de tempo/erros: somente atividades novas e realmente cronometradas, nunca reconstrução retroativa do desenvolvimento antigo.
