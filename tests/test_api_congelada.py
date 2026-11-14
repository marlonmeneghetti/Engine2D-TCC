"""Garante que a API pública da versão 1.0.0 não mudou.

Se este teste falhar, a API foi alterada depois do congelamento. Correções de defeitos
que não alteram assinaturas são permitidas e devem ser registradas em CORRECOES_POS_CONGELAMENTO.md.
Adicionar ou renomear comandos viola o protocolo de avaliação (seção 5.2 do projeto).
"""

import inspect
import unittest

import engine2d
from engine2d import Ator, Camera, Cena, Jogo, Texto
from engine2d.audio import Audio
from engine2d.entrada import Entrada

VERSAO_CONGELADA = "1.0.0"

ASSINATURAS = {'Ator.adicionar_componente': '(self, componente)',
 'Ator.andar': "(self, velocidade=200, teclas='ambos')",
 'Ator.ao_atualizar': '(self, dt)',
 'Ator.atualizar': '(self, dt)',
 'Ator.bater_em': '(self, *grupos)',
 'Ator.colide_com': '(self, outra)',
 'Ator.desenhar': '(self, tela, camera_x=0, camera_y=0)',
 'Ator.encostando_em': '(self, grupo)',
 'Ator.limitar_a': '(self, x, y, largura, altura)',
 'Ator.modo_plataforma': '(self, gravidade=900, salto=500, **opcoes)',
 'Ator.remover': '(self)',
 'Audio.parar_musica': '(self)',
 'Audio.tocar_efeito': '(self, caminho, volume=1.0)',
 'Audio.tocar_musica': '(self, caminho, repetir=True, volume=0.5)',
 'Camera.atualizar': '(self, dt)',
 'Camera.limitar': '(self, x, y, largura, altura)',
 'Camera.seguir': '(self, alvo, suavizacao=0.0)',
 'Cena.adicionar': '(self, ator, grupo=None)',
 'Cena.ao_atualizar': '(self, dt)',
 'Cena.ao_desenhar': '(self, tela)',
 'Cena.ao_entrar': '(self)',
 'Cena.ao_sair': '(self)',
 'Cena.atualizar': '(self, dt)',
 'Cena.desenhar': '(self, tela)',
 'Cena.grupo': '(self, nome)',
 'Cena.remover': '(self, ator)',
 'Entrada.acabou_de_pressionar': '(self, *nomes)',
 'Entrada.acabou_de_soltar': '(self, *nomes)',
 'Entrada.atualizar': '(self, pressionadas)',
 'Entrada.pressionada': '(self, *nomes)',
 'Jogo.adicionar_cena': '(self, nome, cena)',
 'Jogo.encerrar': '(self)',
 'Jogo.iniciar': '(self, cena_inicial, max_quadros=None)',
 'Jogo.ir_para': '(self, nome)',
 'Jogo.passo': '(self, dt)',
 'Jogo.preparar': '(self, cena_inicial)',
 'Texto.adicionar_componente': '(self, componente)',
 'Texto.andar': "(self, velocidade=200, teclas='ambos')",
 'Texto.ao_atualizar': '(self, dt)',
 'Texto.atualizar': '(self, dt)',
 'Texto.bater_em': '(self, *grupos)',
 'Texto.colide_com': '(self, outra)',
 'Texto.desenhar': '(self, tela, camera_x=0, camera_y=0)',
 'Texto.encostando_em': '(self, grupo)',
 'Texto.limitar_a': '(self, x, y, largura, altura)',
 'Texto.modo_plataforma': '(self, gravidade=900, salto=500, **opcoes)',
 'Texto.remover': '(self)',
 '__all__': 'Ator, Camera, Cena, CenaNaoEncontrada, Jogo, Texto'}


def assinaturas_atuais():
    atual = {"__all__": ", ".join(sorted(engine2d.__all__))}
    for cls in (Jogo, Cena, Ator, Texto, Camera, Entrada, Audio):
        for nome, metodo in inspect.getmembers(cls, callable):
            if not nome.startswith("_"):
                atual[f"{cls.__name__}.{nome}"] = str(inspect.signature(metodo))
    return atual


class TesteApiCongelada(unittest.TestCase):
    def test_versao(self):
        self.assertEqual(engine2d.__version__, VERSAO_CONGELADA)

    def test_nenhum_comando_removido_ou_alterado(self):
        atual = assinaturas_atuais()
        for nome, assinatura in ASSINATURAS.items():
            self.assertIn(nome, atual, f"{nome} foi removido")
            self.assertEqual(atual[nome], assinatura, f"{nome} mudou de assinatura")

    def test_nenhum_comando_novo(self):
        novos = set(assinaturas_atuais()) - set(ASSINATURAS)
        self.assertEqual(novos, set(), f"Comandos novos após o congelamento: {sorted(novos)}")
