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
- Versões exatas de Python e Pygame: **ainda não registradas**.
- Data exata e duração da sessão, commit, capturas e registros de console: **ainda não documentados**.
- A checagem confirma repetição do disparo, mas **não mede** o intervalo de 0,35 segundo.
- O retorno a zero pontos no reinício foi observado; os demais detalhes do estado inicial precisam de conferência própria.

## O que ainda precisa ser verificado

- Executar e guardar a saída da suíte de testes automatizados com Pygame real nas duas versões, incluindo o teste diferencial.
- Conferir critérios não cobertos nas sete observações: dimensões e FPS reais, deslocamentos com tolerâncias, remoção de projéteis nas bordas, colisões nas fronteiras, posição e estado completos após reinício, fechamento da janela e textos exatos.
- Guardar evidências visuais de menu, jogo, vitória e derrota nas duas versões.
- Completar as informações sobre o ambiente usado e confirmar com o orientador a substituição do segundo jogo.

Não marcar itens pendentes como aprovados por inferência. O resultado manual é relevante para o TCC, mas não substitui os testes automatizados previstos na especificação.
