import unittest

from engine2d.entrada import Entrada, resolver_teclas


class TesteEntrada(unittest.TestCase):
    def test_pressionada_e_acabou_de_pressionar(self):
        e = Entrada()
        e.atualizar({"espaco"})
        self.assertTrue(e.pressionada("espaco"))
        self.assertTrue(e.acabou_de_pressionar("espaco"))
        e.atualizar({"espaco"})
        self.assertTrue(e.pressionada("espaco"))
        self.assertFalse(e.acabou_de_pressionar("espaco"))

    def test_acabou_de_soltar(self):
        e = Entrada()
        e.atualizar({"a"})
        e.atualizar(set())
        self.assertTrue(e.acabou_de_soltar("a"))

    def test_qualquer_das_teclas(self):
        e = Entrada()
        e.atualizar({"w"})
        self.assertTrue(e.pressionada("cima", "w"))

    def test_tecla_desconhecida_gera_erro_claro(self):
        with self.assertRaises(ValueError) as ctx:
            Entrada().pressionada("banana")
        self.assertIn("banana", str(ctx.exception))

    def test_resolver_teclas_predefinidas_e_personalizadas(self):
        self.assertEqual(resolver_teclas("wasd")["cima"], ["w"])
        self.assertEqual(resolver_teclas("ambos")["esquerda"], ["esquerda", "a"])
        personalizado = resolver_teclas({"cima": "i", "baixo": ["k"]})
        self.assertEqual(personalizado["cima"], ["i"])
        self.assertEqual(personalizado["esquerda"], [])
        with self.assertRaises(ValueError):
            resolver_teclas("xyz")
