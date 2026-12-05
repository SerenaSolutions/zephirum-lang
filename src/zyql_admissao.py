# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Serena Quantum Solutions
# -*- coding: utf-8 -*-
"""Porta de admissao do ZYQL.

Toda entrada vinda de fora passa por aqui antes de tocar o nucleo. O contrato
e simples e nao negociavel:

1. ou a entrada e admitida e devolvida normalizada;
2. ou e recusada com um codigo ISTH-ADM-* do catalogo fechado;
3. nunca sai excecao crua da fronteira.

A regra 3 e a que da valor as outras duas. Uma recusa com codigo e auditavel;
um traceback nao e.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

CATALOGO = {
    "ISTH-ADM-TIPO": "payload nao e mapeamento JSON",
    "ISTH-ADM-CHAVE": "chave nao textual",
    "ISTH-ADM-PROFUNDIDADE": "aninhamento acima do limite declarado",
    "ISTH-ADM-TAMANHO": "payload acima do limite de nos",
    "ISTH-ADM-NUMERO": "NaN ou Infinity nao pertencem ao JSON",
    "ISTH-ADM-CICLO": "referencia ciclica no payload",
    "ISTH-ADM-CONTRATO": "campo fora do contrato declarado",
    "ISTH-ADM-AUSENTE": "campo obrigatorio ausente",
    "ISTH-ADM-VALOR": "valor fora do dominio declarado",
    "ISTH-ADM-INTERNA": "falha interna convertida em recusa",
}


class Refusal(Exception):
    """Recusa declarada: codigo do catalogo fechado e detalhe legivel."""

    def __init__(self, code, detail=""):
        if code not in CATALOGO:
            raise ValueError(f"codigo fora do catalogo: {code}")
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code
        self.detail = detail

    def as_dict(self):
        return {"state": "refused", "code": self.code, "detail": self.detail}


@dataclass(frozen=True)
class Limites:
    profundidade: int = 32
    nos: int = 100_000
    bytes_texto: int = 65_536


def _checar_escalar(valor, limites, vistos, profundidade):
    if profundidade > limites.profundidade:
        raise Refusal("ISTH-ADM-PROFUNDIDADE", f"profundidade>{limites.profundidade}")
    if isinstance(valor, float) and not math.isfinite(valor):
        raise Refusal("ISTH-ADM-NUMERO", repr(valor))
    if isinstance(valor, str) and len(valor) > limites.bytes_texto:
        raise Refusal("ISTH-ADM-TAMANHO", f"texto com {len(valor)} caracteres")
    if valor is None or isinstance(valor, (bool, int, float, str)):
        return valor
    raise Refusal("ISTH-ADM-TIPO", f"{type(valor).__name__} nao e JSON")


def _normalizar(valor, limites, vistos, profundidade, contador):
    contador[0] += 1
    if contador[0] > limites.nos:
        raise Refusal("ISTH-ADM-TAMANHO", f"nos>{limites.nos}")
    if isinstance(valor, dict):
        if id(valor) in vistos:
            raise Refusal("ISTH-ADM-CICLO", "dicionario repetido na cadeia")
        vistos.add(id(valor))
        try:
            saida = {}
            for k, v in valor.items():
                if not isinstance(k, str):
                    raise Refusal("ISTH-ADM-CHAVE", f"{type(k).__name__}")
                if len(k) > limites.bytes_texto:
                    raise Refusal("ISTH-ADM-TAMANHO", f"chave com {len(k)} caracteres")
                saida[k] = _normalizar(v, limites, vistos, profundidade + 1, contador)
            return saida
        finally:
            vistos.discard(id(valor))
    if isinstance(valor, (list, tuple)):
        if id(valor) in vistos:
            raise Refusal("ISTH-ADM-CICLO", "lista repetida na cadeia")
        vistos.add(id(valor))
        try:
            return [_normalizar(v, limites, vistos, profundidade + 1, contador)
                    for v in valor]
        finally:
            vistos.discard(id(valor))
    return _checar_escalar(valor, limites, vistos, profundidade)


_TIPOS = {"float": (int, float), "int": (int,), "str": (str,), "bool": (bool,),
          "dict": (dict,), "list": (list,), "qualquer": (object,)}


def admitir(payload, contrato=None, limites=None):
    """Admite ou recusa. Contrato e `{campo: tipo}`; sem contrato, so estrutura."""
    limites = limites or Limites()
    if not isinstance(payload, dict):
        raise Refusal("ISTH-ADM-TIPO", f"raiz {type(payload).__name__}")
    limpo = _normalizar(payload, limites, set(), 0, [0])
    if contrato:
        for campo, tipo in contrato.items():
            if campo not in limpo:
                raise Refusal("ISTH-ADM-AUSENTE", campo)
            esperado = _TIPOS.get(tipo)
            if esperado is None:
                raise Refusal("ISTH-ADM-CONTRATO", f"tipo desconhecido: {tipo}")
            valor = limpo[campo]
            if isinstance(valor, bool) and tipo in ("float", "int"):
                raise Refusal("ISTH-ADM-VALOR", f"{campo} booleano onde se espera {tipo}")
            if not isinstance(valor, esperado):
                raise Refusal("ISTH-ADM-CONTRATO", f"{campo} nao e {tipo}")
        extras = set(limpo) - set(contrato)
        if extras:
            raise Refusal("ISTH-ADM-CONTRATO", f"fora do contrato: {sorted(extras)}")
    return limpo


def executar(fn, payload, contrato=None, limites=None):
    """Admite e executa. Devolve (True, resultado) ou (False, recusa_as_dict)."""
    try:
        limpo = admitir(payload, contrato, limites)
    except Refusal as r:
        return False, r.as_dict()
    try:
        return True, fn(limpo)
    except Refusal as r:
        return False, r.as_dict()
    except Exception as e:  # noqa: BLE001 - a fronteira nao vaza excecao crua
        return False, Refusal("ISTH-ADM-INTERNA",
                              f"{type(e).__name__}: {str(e)[:200]}").as_dict()
