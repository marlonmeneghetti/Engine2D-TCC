# Registro da suíte com Pygame real — execução original de 22/11/2026

**Fonte:** `WINDOWS_20261122_235159.zip`, enviado pelo autor. Os arquivos de log originais foram mantidos sem alterações.

| Campo | Resultado registrado |
|---|---|
| Ambiente | Windows 10 (build 26100), Python 3.11.0, Pygame 2.6.1 |
| Data e hora local | 22/11/2026, 23:51:59 (UTC−03:00) |
| Suíte principal | 125 testes: **124 aprovados, 0 ignorados, 0 falhas de assertiva, 1 erro de execução** |
| Casos-limite extras | **16 aprovados de 16**, sem falhas ou erros |
| Imagens técnicas | **16 capturas** de cenas preparadas por script, produzidas pelo Pygame real |
| Métricas da versão avaliada | 463 LOC da engine, 69/104 LOC do Labirinto e 98/138 LOC do Defesa Espacial |
| Git no Windows | Indisponível (comandos não executados por ausência do executável) |

## Erro da suíte principal

`tests.test_topdown.TesteExecucaoRealDasDuasVersoes.test_com_engine` causou
`pygame.error: Text has zero width` durante `Texto.desenhar()` (`engine2d/interface.py`).

Há indícios de que o cache de objetos `pygame.font.Font` permaneceu entre encerramentos e reinicializações da biblioteca na mesma sessão de testes. Essa **hipótese ainda não está comprovada por um novo teste com Pygame real**.

A correção C01 proposta limpa o cache interno de fontes após `pygame.init()` em `engine2d/nucleo.py`. Ela não muda a API pública, mas modifica dois comandos internos e deve ser registrada como correção posterior ao congelamento. A contagem passa de 463 para 465 LOC; o valor original de 463 permanece como registro da versão da execução de 22/11.

## Verificação de versão

Apesar da impossibilidade de executar Git no Windows, a inspeção independente do pacote submetido, realizada em ambiente com Git, comprovou que os 12 módulos Python de `engine2d/` da execução original correspondiam aos arquivos presentes na tag `v1.0.0`. As hashes SHA-256 armazenadas no ZIP coincidem com as dos arquivos recebidos antes de aplicar a correção C01. A execução **após a correção** ainda precisa ser registrada.

## O que ainda deve ser feito

1. Reexecutar o arquivo `TCC2_VALIDAR_WINDOWS.bat` com Pygame real após a correção C01.
2. Conferir que a suíte principal agora possui 125 aprovações, nenhuma falha, nenhum erro e nenhum teste ignorado. Se não, preservar o log e investigar.
3. Verificar adicionalmente `python -m unittest validacao_extras.test_reinicio_fontes -v`.
4. Guardar capturas manuais do jogo, pois as capturas automáticas mostram cenas preparadas e não comprovam o percurso do jogador.
5. Consultar o orientador sobre a alteração de gênero do segundo jogo e registrar tempos/erros apenas de novas tarefas efetivamente cronometradas.
