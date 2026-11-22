# Matriz de reutilização de módulos — dois jogos comparativos

Registro derivado da inspeção dos códigos. **Reutilizado** significa que o módulo participa da execução do jogo sem modificações da versão 1.0.0. A confirmação final depende da execução com Pygame real.

| Módulo | Labirinto | Defesa Espacial | Observação |
|---|---|---|---|
| `nucleo.py` | Sim | Sim | Ciclo de jogo e transições |
| `cena.py` | Sim | Sim | Cenas e grupos de atores |
| `ator.py` | Sim | Sim | Jogador, inimigos e elementos do jogo |
| `entrada.py` | Sim | Sim | Teclas e transições de pressionamento |
| `movimento.py` | Sim | Sim | `andar`; no Defesa também `limitar_a` |
| `colisao.py` | Sim | Sim | Labirinto usa sólidos; Defesa verifica sobreposição |
| `componente.py` | Sim, indireto | Sim, indireto | Classe base dos comportamentos de movimento |
| `interface.py` | Sim | Sim | Textos e HUD |
| `fisica.py` | Não ativado | Não ativado | Importado internamente, sem uso de gravidade/salto nesses dois jogos |
| `camera.py` | Não usada ativamente | Não usada ativamente | Cada cena recebe câmera padrão, mas nenhuma a movimenta |
| `audio.py` | Não usado | Não usado | Áudio disponível, mas não solicitado |

O arquivo `engine2d/` corresponde ao código da versão 1.0.0. Nenhum desses módulos foi alterado para criar o Defesa Espacial. A matriz não mede desempenho nem qualidade do código.
