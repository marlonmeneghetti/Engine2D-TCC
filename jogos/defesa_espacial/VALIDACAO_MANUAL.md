# Registro de validação manual — Defesa Espacial

**Origem:** relato do autor após executar as duas versões em seu próprio computador com Windows, em novembro de 2026.

**Estado:** sete verificações manuais relatadas como aprovadas em **ambas** as versões. O registro é uma declaração de observação do autor, e não um log automatizado ou um relatório de medição de desempenho.

| Comportamento observado | Com Engine2D 1.0.0 | Pygame direto |
|---|---|---|
| Movimentação com A/D e setas | Aprovado | Aprovado |
| Segurar ESPAÇO produz disparos repetidos | Aprovado | Aprovado |
| Cada inimigo eliminado acrescenta 10 pontos | Aprovado | Aprovado |
| Eliminar todos os inimigos abre a tela de vitória | Aprovado | Aprovado |
| Inimigos alcançam linha inferior e acionam Game Over | Aprovado | Aprovado |
| ENTER após vitória ou derrota reinicia com zero pontos | Aprovado | Aprovado |
| ESC durante a partida retorna ao menu | Aprovado | Aprovado |

## Condições da verificação

- Sistema informado: Windows.
- As duas versões do jogo foram abertas e jogadas pelo autor usando Pygame instalado.
- No reteste automatizado posterior, o ambiente foi registrado como **Python 3.11.0 e Pygame 2.6.1**; não se deve presumir que as verificações manuais anteriores tenham sido feitas nas mesmas versões.
- Data exata e duração da sessão, commit, capturas e registros de console: **ainda não documentados**.
- A checagem confirma repetição do disparo, mas **não mede** o intervalo de 0,35 segundo.
- O retorno a zero pontos no reinício foi observado; os demais detalhes do estado inicial precisam de conferência própria.

## Evidências posteriores e limites

Em 23/11/2026, a suíte original, os casos-limite e a regressão C01 foram executados com Pygame real no Windows, totalizando **142 testes aprovados e nenhum erro ou teste ignorado**. O resultado está em `../../RESULTADO_WINDOWS_20261123.md`, e os logs originais encontram-se em `../../evidencias_tcc2/WINDOWS_20261123_000748/`.

As 16 capturas automáticas comprovam a renderização de cenas preparadas pelo script, mas não substituem capturas de partidas controladas manualmente. O registro de 24/11/2026 da sessão de 4,858 minutos (zero erros observados) também não representa o tempo original de desenvolvimento.

O relato dos sete testes manuais permanece como uma evidência separada, sem que sejam considerados automaticamente aprovados os itens de inspeção visual não observados.
