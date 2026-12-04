# -*- coding: utf-8 -*-
"""Cliente ZEPHIRUM: contrato local sem rede, e integração só com opt-in."""
import os
import unittest

from zephirum_client import Zephirum, ZephirumErro


class ClienteFalso(Zephirum):
    """Substitui o transporte. Testa a lógica do cliente, não a rede."""

    def __init__(self, respostas):
        super().__init__(base_url="http://inexistente")
        self.respostas = respostas
        self.chamadas = []

    def _pedir(self, rota, corpo=None):
        self.chamadas.append((rota, corpo))
        return self.respostas.get(rota, {})


class TestContratoLocal(unittest.TestCase):
    def test_zca_envia_op_e_args(self):
        c = ClienteFalso({"zephirumZca": {"veredito": 1}})
        c.zca("limite", {"valor": "1.2", "limite": "1"})
        rota, corpo = c.chamadas[-1]
        self.assertEqual(rota, "zephirumZca")
        self.assertEqual(corpo, {"op": "limite", "args": {"valor": "1.2", "limite": "1"}})

    def test_zca_sem_op_recusa_antes_da_rede(self):
        c = ClienteFalso({})
        with self.assertRaises(ValueError):
            c.zca("")
        self.assertEqual(c.chamadas, [])

    def test_qasm3_vazio_recusa_antes_da_rede(self):
        c = ClienteFalso({})
        with self.assertRaises(ValueError):
            c.qasm3("   ")
        self.assertEqual(c.chamadas, [])

    def test_decidir_traduz_os_tres_vereditos(self):
        for veredito, esperado in ((1, "clifford"), (0, "nao_clifford"), ("REFUSED", "refused")):
            c = ClienteFalso({"zephirumQasm3": {"veredito": veredito}})
            self.assertEqual(c.decidir("OPENQASM 3.0;"), esperado)

    def test_conferir_sem_hash_e_falso(self):
        c = ClienteFalso({})
        self.assertFalse(c.conferir({"veredito": 1}))

    def test_conferir_usa_o_verificador(self):
        c = ClienteFalso({"zephirumVerify": {"ok": True}})
        self.assertTrue(c.conferir({"cert": {"hash": "a" * 64}}))
        self.assertEqual(c.chamadas[-1][0], "zephirumVerify")

    def test_url_padrao_vem_do_ambiente(self):
        os.environ["ZEPHIRUM_URL"] = "https://exemplo/functions/"
        try:
            self.assertEqual(Zephirum().base_url, "https://exemplo/functions")
        finally:
            os.environ.pop("ZEPHIRUM_URL", None)


@unittest.skipUnless(os.environ.get("ZEPHIRUM_LIVE") == "1",
                     "integração ao vivo desligada; defina ZEPHIRUM_LIVE=1")
class TestAoLivro(unittest.TestCase):
    def test_motor_responde_e_recibo_fecha(self):
        z = Zephirum()
        r = z.zca("frac_eq", {"a": "1/3", "b": "2/6"})
        self.assertEqual(r["veredito"], 1)
        self.assertTrue(z.conferir(r))

    def test_portao_recusa_porta_inventada(self):
        self.assertEqual(Zephirum().decidir("OPENQASM 3.0;\nqubit[1] q;\nfrobnicate q[0];"), "refused")


if __name__ == "__main__":
    unittest.main()
