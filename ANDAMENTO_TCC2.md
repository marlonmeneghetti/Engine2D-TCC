# Estado da Engine2D e da avaliação técnica — 23/11/2026

## Escopo concluído

A Engine2D utiliza Python/Pygame com API pública congelada na tag `v1.0.0`. A aplicação-piloto foi usada no desenvolvimento; os dois jogos comparativos são **Labirinto** e **Defesa Espacial**, cada um implementado em Pygame direto e com Engine2D. Há especificações e critérios de aceitação, testes automatizados, capturas técnicas de tela e script de métricas.

## Testes registrados com Pygame real

O reteste informado pelo autor e comprovado pelos logs de 23/11/2026, 00h07 (-03:00), foi feito em **Windows, Python 3.11.0, Pygame 2.6.1**:

| Conjunto | Executados | Aprovados | Erros | Falhas | Ignorados |
|---|---:|---:|---:|---:|---:|
| Suíte original | 125 | 125 | 0 | 0 | 0 |
| Casos-limite adicionais | 16 | 16 | 0 | 0 | 0 |
| Regressão C01 (fontes) | 1 | 1 | 0 | 0 | 0 |
| **Total** | **142** | **142** | **0** | **0** | **0** |

Em uma etapa anterior, sem Pygame instalado, 42 testes haviam sido ignorados. Em 22/11 a suíte Windows registrou um erro gráfico; a correção C01 foi implementada e retestada em 23/11, quando não houve falha. O teste de API congelada também passou. O Git não estava instalado ou acessível na coleta do Windows; por isso aquela execução não registrou o commit, mas os hashes dos arquivos foram conferidos posteriormente. Os registros do histórico Git estão no repositório que acompanha este pacote.

## Métricas reproduzíveis

| Jogo | Engine2D (código específico) | Pygame direto | Redução |
|---|---:|---:|---:|
| Labirinto | 69 | 104 | 33,65% |
| Defesa Espacial | 98 | 138 | 28,99% |
| **Total** | **167** | **242** | **30,99%** |

O código interno da engine possui **465 LOC após a C01**, conforme o critério adotado no script `scripts/metricas_tcc.py` (a versão original possuía 463). Os dois arquivos compartilhados `dados.py` somam **64 LOC**, contabilizados em separado. O custo acumulado com engine e dados é **696 LOC**, e o custo das versões diretas com dados é **306 LOC**. A economia de 75 LOC específicas dos jogos **não compensou** o custo de criar a infraestrutura nas duas aplicações.

Para reproduzir: `python -m scripts.metricas_tcc`.

## Uso de IA

Claude auxiliou na construção anterior do projeto e na especificação do Defesa Espacial; ChatGPT auxiliou nas duas implementações do Defesa Espacial, nos testes, na correção C01, na análise das evidências e na revisão da documentação. As duas versões do Labirinto também receberam assistência de IA. O uso de IA é declarado como fator metodológico que pode afetar a comparação. O registro dos commits preserva as identidades configuradas nos ambientes de assistência, não comprova autoria intelectual.

## Evidências e limitações

- Foram produzidas **16 capturas automáticas de cenas com o renderizador do Pygame real**; são cenas preparadas por script e não substituem capturas manuais feitas durante uma partida.
- O autor relatou **sete verificações manuais aprovadas** em cada versão do Defesa Espacial. Não há filmagem integral ou capturas manuais dos percursos de vitória e derrota neste pacote.
- Os critérios de LOC e equivalência são reproduzíveis pelos scripts e testes presentes, mas as conclusões não podem ser generalizadas para todos os jogos ou para outros desenvolvedores.
- **Tempo de desenvolvimento e quantidade de erros históricos não foram medidos de forma controlada** e não devem ser reconstruídos por estimativa. Há um registrador para futuras atividades (`python -m scripts.registrar_sessao_tcc`).
- A tag `v1.0.0` não foi modificada; a correção posterior C01 tem registro e referência de manutenção separados.

## Material suplementar

As especificações dos jogos, os testes de aceite, os scripts de coleta e os relatórios auxiliares constituem material complementar à redação do TCC, que permanece limitada a 20 páginas. O jogo Defesa Espacial foi mantido como a segunda aplicação da avaliação.

## Registro complementar em 24/11/2026

O autor enviou um CSV de sessão de verificação manual posterior ao desenvolvimento, com duração ativa de **4,858 minutos**, nenhuma pausa e **zero erros distintos observados**. A atividade foi registrada como “Verificação manual dos casos-limite do Defesa Espacial” e não mede o tempo original de programação dos jogos. Fonte: `evidencias_tcc2/REGISTRO_SESSOES_CONTROLADAS.csv`.
