# Engine2D

A Engine2D é uma biblioteca em Python construída sobre o Pygame para facilitar algumas tarefas comuns na criação de jogos 2D. Ela faz parte do meu Trabalho de Conclusão de Curso em Ciência da Computação, no IFFar – Campus Frederico Westphalen.

**Estado do projeto (23/11/2026):** a interface pública foi fixada na versão **1.0.0** para permitir a comparação entre jogos. A aplicação-piloto, o Labirinto e o Defesa Espacial possuem implementações executáveis. Após a correção interna C01, o reteste no Windows (Python 3.11.0, Pygame 2.6.1) registrou **125 testes principais, 16 casos-limite e um teste de regressão aprovados, sem falhas nem ignorados**. A API pública não foi ampliada. Foram geradas 16 capturas automáticas das cenas; a documentação acadêmica continua sujeita a revisão final e a evidência visual de jogabilidade manual é distinta dessas capturas.

## Uso de inteligência artificial no Labirinto

As duas versões do Labirinto — a implementação direta com Pygame e a implementação com a Engine2D — foram desenvolvidas com auxílio de ferramentas de inteligência artificial na escrita, organização e revisão de partes do código. A intenção foi evitar que só uma das versões recebesse esse tipo de apoio.

Essa escolha não torna a comparação automaticamente justa: as ferramentas podem sugerir soluções diferentes para cada implementação. Por isso, a avaliação utiliza a mesma especificação funcional (`jogos/topdown/ESPECIFICACAO.md`), dados compartilhados (`dados.py`), critérios de aceitação e uma contagem que separa o código dos jogos do código da engine. Os resultados são apresentados com as limitações metodológicas no TCC; os testes confirmam os requisitos avaliados, mas não provam imparcialidade ou superioridade geral.

## Uso de IA na documentação

Além da assistência utilizada nas implementações do Labirinto, ferramentas de IA ajudaram na revisão e na padronização do texto do TCC 2 e dos documentos de apoio da engine. O objetivo foi organizar informações que já estavam no TCC 1, no código-fonte e nos registros do projeto, melhorar a clareza das explicações e manter uma linguagem acadêmica consistente. A IA não foi usada como fonte para criar dados, funcionalidades ou resultados; as informações técnicas devem ser conferidas com o projeto e permanecem sob responsabilidade do autor.

## O que a engine já oferece

O projeto reúne uma estrutura para criar a janela e executar o jogo, adicionar atores às cenas e associar comportamentos como movimentação em quatro direções, gravidade e salto. Também há colisão retangular com objetos estáticos, leitura do teclado, câmera, reprodução de áudio e textos na tela.

A ideia é que uma pessoa iniciando no desenvolvimento de jogos possa se concentrar primeiro nas regras do jogo, sem precisar recriar o ciclo principal ou a mesma lógica de movimento em toda aplicação. Como o código está dividido em módulos, também é possível consultar como cada recurso funciona.

## Como executar os exemplos

Na pasta do projeto, com o Python instalado, execute:

```bash
pip install -r requirements.txt
python -m exemplos.piloto
python -m jogos.topdown.com_engine.jogo
python -m jogos.topdown.pygame_direto.jogo
python -m jogos.defesa_espacial.com_engine.jogo
python -m jogos.defesa_espacial.pygame_direto.jogo
```

O primeiro comando instala a dependência. Em seguida, é possível abrir a aplicação-piloto, as duas versões do Labirinto e as duas versões do Defesa Espacial. A execução com janela depende de um ambiente gráfico com Pygame instalado.

Para executar os testes automatizados:

```bash
python -m unittest discover -s tests -t . -v
```

Parte dos testes utiliza lógica que funciona sem abrir janela. Os testes que dependem do Pygame podem ser ignorados caso a biblioteca não esteja instalada; por isso, o resultado desses testes não substitui a verificação visual dos jogos.

## Exemplo de uso

O código abaixo abre uma janela com um ator que pode se movimentar usando as setas ou WASD:

```python
from engine2d import Jogo, Cena, Ator

class Fase(Cena):
    def ao_entrar(self):
        self.jogador = self.adicionar(
            Ator(100, 100, 32, 32, cor=(200, 40, 40))
        )
        self.jogador.andar(velocidade=200)

jogo = Jogo(800, 600, "Meu jogo")
jogo.iniciar(Fase())
```

## Principais comandos

| Tarefa | Comando |
|---|---|
| Iniciar o jogo | `Jogo(800, 600)` e `jogo.iniciar(CenaInicial())` |
| Movimentação em quatro direções | `jogador.andar(velocidade=200)` |
| Gravidade e salto | `jogador.modo_plataforma(gravidade=900, salto=500)` |
| Colisão com sólidos | `jogador.bater_em(cena.grupo("paredes"))` |
| Contato com moedas e inimigos | `jogador.encostando_em(grupo)` ou `a.colide_com(b)` |
| Limitar área do ator | `jogador.limitar_a(x, y, largura, altura)` |
| Organizar atores em grupos | `cena.adicionar(ator, grupo="paredes")` |
| Trocar de cena | `jogo.adicionar_cena("fase_1", Fase)` e `jogo.ir_para("fase_1")` |
| Guardar informações entre cenas | `jogo.mochila["pontos"]` |
| Consultar teclado | `jogo.entrada.pressionada("espaco")` |
| Seguir o jogador com a câmera | `cena.camera.seguir(jogador)` |
| Mostrar texto | `cena.adicionar(Texto(10, 10, "Olá"))` |
| Reproduzir áudio | `jogo.audio.tocar_efeito("pulo.wav")` |

Os demais parâmetros e métodos podem ser consultados nos módulos da pasta `engine2d/` e nos exemplos.

## Organização dos arquivos

- `engine2d/nucleo.py`: janela, ciclo principal e troca de cenas.
- `engine2d/cena.py` e `engine2d/ator.py`: organização das cenas e dos objetos do jogo.
- `engine2d/componente.py`, `movimento.py` e `fisica.py`: comportamentos que podem ser adicionados aos atores.
- `engine2d/colisao.py`: detecção e resolução de colisões retangulares.
- `engine2d/entrada.py`: leitura das teclas, com nomes em português.
- `engine2d/camera.py`, `audio.py` e `interface.py`: câmera, som e textos.
- `exemplos/piloto.py`: aplicação usada durante o desenvolvimento da API.
- `jogos/topdown/`: Labirinto nas versões com engine e com Pygame direto.
- `jogos/defesa_espacial/`: segundo jogo comparativo, especificação, duas implementações e relatórios de testes.
- `scripts/metricas_tcc.py`: contagem reproduzível de código específico, infraestrutura e dados comuns.
- `tests/`: testes do núcleo, da aplicação-piloto, da API e do Labirinto.

### Algumas escolhas de implementação

A movimentação e a física foram separadas em componentes para evitar uma classe de ator diferente para cada situação. Por exemplo, `andar()` adiciona um comportamento de movimento ao ator.

A colisão é resolvida primeiro no eixo horizontal e depois no vertical. O deslocamento pode ser dividido em passos menores, reduzindo a chance de atravessar obstáculos finos. Por enquanto, esse sistema considera apenas objetos retangulares e sólidos estáticos.

A troca de cenas acontece ao final da atualização do quadro. Essa decisão evita interromper a atualização de uma cena no meio do processamento. O tempo de atualização também é limitado a 50 ms por quadro para evitar deslocamentos excessivos depois de uma pausa.

## Estado da avaliação e limitações

O segundo jogo comparativo é o Defesa Espacial, escolhido para testar mecânicas diferentes da aplicação-piloto de plataforma. As duas versões passaram pelos testes automatizados registrados no Windows, além dos casos-limite e da regressão C01. A contagem de linhas pode ser reproduzida com `python -m scripts.metricas_tcc`; os dados descrevem os jogos avaliados e o custo inicial da engine, não sua qualidade geral.

O autor confirmou a execução manual das duas versões do Defesa Espacial em Windows, com sete comportamentos aprovados; ver `jogos/defesa_espacial/VALIDACAO_MANUAL.md`. O registro automatizado posterior identifica ambiente, métricas, testes e telas geradas pelo Pygame real. As capturas automáticas são imagens de cenas preparadas, não fotografias de partidas jogadas manualmente.

A versão **1.0.0** identifica a API escolhida para a avaliação, não a conclusão do software ou do TCC. Novas funcionalidades, como animação de sprites e mapas de tiles, ficam fora do escopo atual.

Para acompanhar as métricas e as evidências verificadas, consulte `ANDAMENTO_TCC2.md` e `RESULTADO_WINDOWS_20261123.md`.

## Segundo jogo comparativo — Defesa Espacial

A implementação do Defesa Espacial usa disparos, inimigos em grupo e remoção dinâmica de objetos. A mesma especificação (`jogos/defesa_espacial/ESPECIFICACAO.md`) orienta as duas versões. A IA auxiliou na elaboração da especificação (Claude) e na implementação inicial das duas versões (ChatGPT); ambas as implementações foram feitas no mesmo contexto de assistência, o que é uma possível fonte de viés. A comparação depende de testes e conferência do autor, não apenas da igualdade dos prompts.

Os resultados e as limitações da avaliação estão descritos em `jogos/defesa_espacial/RELATORIO_JOGO2_TCC.md` e no relatório de evidências de 23/11/2026.
