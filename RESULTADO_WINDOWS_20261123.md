# Validação com Pygame real — reteste de 23/11/2026

**Origem:** arquivo ZIP de evidências enviado pelo autor, coletado em Windows em 23/11/2026 às 00h07 (-03:00). **Python 3.11.0; Pygame 2.6.1**.

| Suíte | Aprovados | Falhas | Erros | Ignorados |
|---|---:|---:|---:|---:|
| Principal | 125 | 0 | 0 | 0 |
| Casos-limite | 16 | 0 | 0 | 0 |
| Regressão C01 | 1 | 0 | 0 | 0 |
| **Total** | **142** | **0** | **0** | **0** |

A execução também gerou 16 capturas automáticas de cenas, métricas e arquivos de hash. As capturas provam que o Pygame real desenhou os estados preparados, mas não registram a interação de uma partida inteira. O Git estava indisponível durante essa coleta; sua análise foi realizada separadamente a partir da pasta `.git` do projeto.

O primeiro teste Windows de 22/11 registrou 1 erro relacionado a texto após reinicialização do Pygame. A correção interna C01 e o teste de regressão foram incluídos posteriormente, e o reteste de 23/11 não reproduziu o erro. Os registros originais completos são distribuídos em ZIP de evidências separado, não inseridos no código-fonte.
