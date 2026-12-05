# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Serena Quantum Solutions
# -*- coding: utf-8 -*-
"""Campanha hostil da porta de admissao.

Metodo: 3.200 casos gerados com semente fixa, em 16 categorias de ataque. Cada
caso e submetido a uma funcao de destino que trata o payload como se fosse
confiavel (soma, indexa, compara). Mede-se quantos casos terminam em excecao
crua, com a porta desligada e ligada. O numero e o resultado do teste.
"""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from zyql_admissao import Limites, Refusal, admitir, executar  # noqa: E402

SEED = 20261205
N_CASOS = 3200
CONTRATO = {"p0": "float", "shots": "int"}


def _destino(payload):
    """Consumidor ingenuo: confia no payload, como o nucleo fazia antes."""
    p0 = payload["p0"]
    shots = payload["shots"]
    total = sum(v for v in payload.values() if isinstance(v, (int, float)))
    return p0 * shots + total + len(str(payload))


def _casos():
    import random
    rng = random.Random(SEED)
    validos = [{"p0": 0.9, "shots": 1024}, {"p0": 0.0, "shots": 1},
               {"p0": 0.5, "shots": 2048}]
    geradores = [
        lambda: {"p0": float("nan"), "shots": 1024},
        lambda: {"p0": float("inf"), "shots": 1024},
        lambda: {"p0": 0.9, "shots": 1 << 40},
        lambda: {1: 2, "p0": 0.9, "shots": 1},
        lambda: {"p0": object(), "shots": 1},
        lambda: {"p0": 0.9, "shots": "mil"},
        lambda: {"p0": True, "shots": 1024},
        lambda: {"p0": 0.9},
        lambda: {"p0": 0.9, "shots": 1024, "extra": [1, 2, 3]},
        lambda: [0.9, 1024],
        lambda: None,
        lambda: "p0=0.9",
        lambda: {"p0": 0.9, "shots": 1024, "lixo": {"a": {"b": {"c": {}}}}},
        lambda: {"p0": [0.9] * 3, "shots": 1024},
        lambda: {"p0": 0.9, "shots": 1024, "texto": "x" * 70000},
        lambda: _ciclo(),
    ]
    casos = []
    for i in range(N_CASOS):
        g = geradores[i % len(geradores)]
        if i % 7 == 0:
            casos.append(rng.choice(validos))
        else:
            casos.append(g())
    return casos


def _ciclo():
    d = {"p0": 0.9, "shots": 1024}
    d["self"] = d
    return d


def _excecao_crua(payload):
    """Executa sem porta: devolve True se estourou excecao crua."""
    try:
        _destino(payload)
        return False
    except Exception:  # noqa: BLE001
        return True


def test_campanha_hostil_sem_porta_vaza():
    casos = _casos()
    vazamentos = sum(1 for c in casos if _excecao_crua(c))
    print(f"\ncampanha sem porta: {vazamentos}/{len(casos)} excecoes cruas")
    assert vazamentos > 0, "a campanha precisa reproduzir o defeito original"


def test_campanha_hostil_com_porta_zero_vazamentos():
    casos = _casos()
    vazamentos = 0
    recusas = 0
    admitidos = 0
    for caso in casos:
        try:
            limpo = admitir(caso, CONTRATO)
        except Refusal:
            recusas += 1
            continue
        admitidos += 1
        try:
            _destino(limpo)
        except Exception:  # noqa: BLE001
            vazamentos += 1
    print(f"\ncampanha com porta: {len(casos)} casos, {admitidos} admitidos, "
          f"{recusas} recusas, {vazamentos} excecoes cruas")
    assert vazamentos == 0
    assert admitidos >= 300, "porta nao pode recusar tudo: isso e negacao, nao admissao"


def test_recusa_por_categoria_tem_codigo():
    esperado = {
        "nan": "ISTH-ADM-NUMERO",
        "chave": "ISTH-ADM-CHAVE",
        "ausente": "ISTH-ADM-AUSENTE",
        "extra": "ISTH-ADM-CONTRATO",
        "tipo": "ISTH-ADM-TIPO",
    }
    casos = {
        "nan": {"p0": float("nan"), "shots": 1},
        "chave": {1: 2, "p0": 0.9, "shots": 1},
        "ausente": {"p0": 0.9},
        "extra": {"p0": 0.9, "shots": 1, "x": 2},
        "tipo": [1, 2, 3],
    }
    for nome, caso in casos.items():
        with pytest.raises(Refusal) as ctx:
            admitir(caso, CONTRATO)
        assert ctx.value.code == esperado[nome], nome


def test_profundidade_e_ciclo_recusam():
    fundo = {"p0": 0.9, "shots": 1}
    for _ in range(40):
        fundo = {"p0": 0.9, "shots": 1, "n": fundo}
    with pytest.raises(Refusal) as ctx:
        admitir(fundo, limites=Limites(profundidade=8))
    assert ctx.value.code == "ISTH-ADM-PROFUNDIDADE"

    with pytest.raises(Refusal) as ctx2:
        admitir(_ciclo())
    assert ctx2.value.code == "ISTH-ADM-CICLO"


def test_executar_nunca_vaza_excecao():
    ok, saida = executar(_destino, {"p0": 0.9, "shots": 2}, CONTRATO)
    assert ok and saida > 0
    ok2, saida2 = executar(lambda p: 1 / 0, {"p0": 0.9, "shots": 2}, CONTRATO)
    assert ok2 is False and saida2["code"] == "ISTH-ADM-INTERNA"
