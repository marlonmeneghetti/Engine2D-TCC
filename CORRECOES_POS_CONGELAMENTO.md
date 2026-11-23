# Correções após o congelamento da API v1.0.0

Depois da tag `v1.0.0`, não foram adicionados métodos públicos ou alteradas assinaturas para favorecer os jogos. Correções de defeitos são registradas separadamente.

| Identificador | Identificação | Problema observado | Solução | Evidência de validação | API pública |
|---|---|---|---|---|---|
| C01 | 22/11/2026 | No Windows, o teste gráfico do Labirinto com a engine produziu `pygame.error: Text has zero width` após reinicializações do Pygame. A investigação apontou possível reutilização de fontes inválidas após `pygame.quit()`. | Em `engine2d/nucleo.py`, após `pygame.init()`, o cache `Texto._fontes` é limpo. Adicionado teste `validacao_extras/test_reinicio_fontes.py`. | Reteste registrado pelo autor em 23/11/2026, 00h07 (-03:00), Windows, Python 3.11.0, Pygame 2.6.1: suíte principal **125/125**, casos-limite **16/16**, regressão **1/1**, sem falhas, erros ou ignorados. Evidências originais: `evidencias_tcc2/WINDOWS_20261123_000748.zip` (pacote de evidências distribuído em separado). | Não alterada: mesmos métodos e assinaturas da API 1.0.0. |

O diagnóstico do cache é a explicação técnica adotada para o defeito e consistente com a correção verificada, mas o registro do teste comprova principalmente que o erro não reapareceu nesse reteste. A tag `v1.0.0` original permanece intacta. O commit da C01 aparece separadamente no histórico Git, com identidade de assistência de IA declarada.
