# Engine2D v1.0.0 (API congelada — tag `v1.0.0`)

Camada didática em Python sobre o Pygame, desenvolvida no TCC de Marlon Meneghetti (IFFar - Frederico Westphalen).

## Como rodar

```bash
pip install -r requirements.txt
python -m exemplos.piloto                       # aplicação-piloto (menu -> fase de plataforma)
python -m unittest discover -s tests -t . -v    # testes (os que usam Pygame real são pulados se ele não estiver instalado)
python -m jogos.topdown.com_engine.jogo        # Labirinto com a engine
python -m jogos.topdown.pygame_direto.jogo     # Labirinto em Pygame direto (linha de base)
```

## Exemplo mínimo

```python
from engine2d import Jogo, Cena, Ator

class Fase(Cena):
    def ao_entrar(self):
        self.jogador = self.adicionar(Ator(100, 100, 32, 32, cor=(200, 40, 40)))
        self.jogador.andar(velocidade=200)

jogo = Jogo(800, 600, "Meu jogo")
jogo.iniciar(Fase())
```

## API (resumo)

| Quero... | Uso |
|---|---|
| Criar janela e iniciar | `jogo = Jogo(800, 600)`; `jogo.iniciar(CenaInicial())` |
| Mover em 4 direções | `jogador.andar(velocidade=200, teclas="ambos"\|"setas"\|"wasd"\|dict)` |
| Plataforma (gravidade + salto) | `jogador.modo_plataforma(gravidade=900, salto=500, velocidade=200)` |
| Bloquear em sólidos | `jogador.bater_em(cena.grupo("paredes"))` |
| Detectar contato (moeda, meta) | `jogador.encostando_em(cena.grupo("moedas"))`, `a.colide_com(b)` |
| Manter dentro de uma área | `jogador.limitar_a(x, y, largura, altura)` |
| Grupos de atores | `cena.adicionar(e, grupo="paredes")`, `cena.grupo("paredes")` |
| Trocar de cena | `jogo.adicionar_cena("fase_1", Fase)`; `jogo.ir_para("fase_1")` |
| Guardar dados entre cenas | `jogo.mochila["pontos"]` |
| Teclado | `jogo.entrada.pressionada("espaco")`, `.acabou_de_pressionar(...)`, `.acabou_de_soltar(...)` |
| Câmera | `cena.camera.seguir(jogador, suavizacao=8)`, `cena.camera.limitar(0, 0, L, A)` |
| Texto | `cena.adicionar(Texto(10, 10, lambda: f"Pontos: {n}"))` |
| Áudio | `jogo.audio.tocar_efeito("pulo.wav")`, `.tocar_musica("tema.ogg")` |
| Código próprio | sobrescrever `ao_atualizar(dt)` na Cena ou no Ator |

## Arquitetura

```
engine2d/
  nucleo.py      Jogo: janela, game loop, cenas          (usa Pygame)
  cena.py        Cena: atores, grupos, câmera              (lógica pura; desenho delega)
  ator.py        Ator: dados + atalhos que anexam componentes
  componente.py  Classe base dos comportamentos
  movimento.py   Movimento4Direcoes, LimitarA                 (lógica pura)
  fisica.py      Plataforma2D (gravidade, salto)              (lógica pura)
  colisao.py     AABB, resolução por eixo, sub-passos         (lógica pura)
  entrada.py     Teclado em português                         (Pygame só em ler_teclado_pygame)
  camera.py      Câmera com seguir/limites/suavização         (lógica pura)
  audio.py       Efeitos e música (ignora se sem áudio)       (usa Pygame)
  interface.py   Texto                                        (usa Pygame)
```

Decisões de projeto (úteis para a banca):

- **Comportamento = Componente.** `jogador.andar(...)` é só um atalho que anexa um `Movimento4Direcoes` ao ator. Assim a API é simples e a implementação é composição, sem hierarquia de herança.
- **Pygame isolado.** Só `nucleo`, `audio`, `interface`, `Ator.desenhar` e `ler_teclado_pygame` importam Pygame (import tardio). O resto roda e é testado sem janela.
- **Colisão por eixo + sub-passos.** Move em X, corrige; move em Y, corrige. Deslocamentos grandes são divididos para não atravessar obstáculos finos. Encostar não é sobrepor.
- **Troca de cena adiada.** `ir_para` vale ao fim do quadro atual. Registrar uma classe cria cena nova a cada entrada (reinicia a fase); registrar uma instância reaproveita o estado.
- **dt limitado a 50 ms** para evitar saltos quando a janela trava.

## Limitações conhecidas (v1.0.0)

- Colisão só retangular e só contra sólidos estáticos (plataformas móveis não carregam o jogador).
- Entrada só de teclado (sem mouse/gamepad); presses menores que um quadro podem não ser vistos.
- Sem animação de sprites, tilemap ou partículas.
- Áudio, desenho e janela não têm teste automatizado sem Pygame real.

## Congelamento da API (v1.0.0)

A API pública está congelada para a avaliação: **não entram comandos novos nem mudanças de assinatura**.
`tests/test_api_congelada.py` falha se algo mudar. Só correções de defeito são permitidas e devem ser
registradas em `CORRECOES_POS_CONGELAMENTO.md`. Para instalar como pacote: `pip install -e .`

## Aplicações da avaliação

| Aplicação | Pasta | Situação |
|---|---|---|
| Piloto (fora da comparação) | `exemplos/piloto.py` | usado para estabilizar a API |
| 1. Labirinto (top-down) | `jogos/topdown/` | duas versões prontas; `ESPECIFICACAO.md` e `dados.py` compartilhados |
| 2. Plataforma | `jogos/plataforma/` | pendente |
