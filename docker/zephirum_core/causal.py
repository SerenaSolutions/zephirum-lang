# SPDX-License-Identifier: Apache-2.0
"""Causal reach: refuse a decision the circuit depth cannot physically reach.

Primary basis (locality of operations): a circuit of depth d over an interaction
graph G can only influence a qubit v if v is within graph distance d of some
prepared/measured qubit. If a decision depends on a qubit outside that cone, the
execution cannot support it, regardless of the backend. This is a structural
property, not a hardware claim.
"""
from collections import deque


def distancias(grafo, origem):
    """BFS distances from one node over an undirected interaction graph."""
    d = {origem: 0}
    fila = deque([origem])
    while fila:
        u = fila.popleft()
        for v in grafo.get(u, ()):
            if v not in d:
                d[v] = d[u] + 1
                fila.append(v)
    return d


def alcance_causal(grafo, alvos, profundidade):
    """Return (verdict, code, detail).

    1       = every target is inside the causal cone of depth `profundidade`
    0       = a target is structurally unreachable (no path exists)
    REFUSED = a target exists but lies outside the depth cone (insufficient depth)
    """
    if profundidade < 0:
        return "REFUSED", "DEPTH_INVALID", "negative depth"
    if not alvos:
        return "REFUSED", "NO_TARGET", "no target qubit declared"
    fora, inalcancavel = [], []
    for alvo in alvos:
        if alvo not in grafo and not any(alvo in n for n in grafo.values()):
            inalcancavel.append(alvo)
            continue
        menor = min((distancias(grafo, u).get(alvo, 10**9)) for u in grafo)
        if menor > profundidade:
            fora.append((alvo, menor))
    if inalcancavel:
        return 0, "CAUSAL_UNREACHABLE", "no interaction path to %s" % inalcancavel
    if fora:
        return ("REFUSED", "CAUSAL_REACH_EXCEEDED",
                "targets outside depth cone: %s" % fora)
    return 1, "CAUSAL_OK", "all targets inside depth cone"
