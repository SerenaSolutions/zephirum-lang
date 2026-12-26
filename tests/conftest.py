# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Serena Quantum Solutions
"""Separa as provas em formato de script da coleta do pytest.

Motivo (defeito observado): os arquivos abaixo são provas executáveis que
chamam sys.exit() no nível do módulo. Sob pytest isso não vira "skip": vira
INTERNALERROR na coleta, e a suíte inteira morre antes do primeiro teste.
O CI já os executa pelo caminho de script (ver .github/workflows/ci.yml,
passo "provas em formato de script"), então aqui eles ficam fora da coleta
sem perder cobertura.
"""

collect_ignore = [
    "test_auditkit.py",
    "test_cirq.py",
    "test_protocols.py",
    "test_modulos_orfaos.py",
]
