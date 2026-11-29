# SPDX-License-Identifier: Apache-2.0
import unittest
from zephirum_core import causal


class TestCausalReach(unittest.TestCase):
    G = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}

    def test_alcanca_no_cone(self):
        v, c, _ = causal.alcance_causal(self.G, [2], 2)
        self.assertEqual((v, c), (1, "CAUSAL_OK"))

    def test_recusa_profundidade_curta(self):
        v, c, _ = causal.alcance_causal(self.G, [3], 1)
        self.assertEqual((v, c), ("REFUSED", "CAUSAL_REACH_EXCEEDED"))

    def test_zero_sem_caminho(self):
        v, c, _ = causal.alcance_causal({0: [1], 1: [0], 9: []}, [9], 5)
        self.assertEqual((v, c), (0, "CAUSAL_UNREACHABLE"))

    def test_recusa_alvo_ausente(self):
        v, c, _ = causal.alcance_causal(self.G, [], 3)
        self.assertEqual((v, c), ("REFUSED", "NO_TARGET"))

    def test_recusa_profundidade_negativa(self):
        v, c, _ = causal.alcance_causal(self.G, [1], -1)
        self.assertEqual((v, c), ("REFUSED", "DEPTH_INVALID"))

    def test_nunca_silencia(self):
        # a recusa nunca vira 0 nem 1
        v, _, _ = causal.alcance_causal(self.G, [3], 0)
        self.assertEqual(v, "REFUSED")


if __name__ == "__main__":
    unittest.main()
