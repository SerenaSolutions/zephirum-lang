#!/usr/bin/env python3
"""
Testes do modelo Fraunhofer próprio (Ciclo 3, pesquisa quântica).

Cada teste é uma afirmação física verificável por execução, não uma citação.
O critério está declarado ANTES da medição.
"""
import sys
from fraunhofer_model import (fourier_harmonics, levels, alpha,
                              charge_dispersion, alpha_vs_flux)

EC = 0.2  # GHz


def t1_transmon_limit():
    """Limite transmon: o desvio a -E_C encolhe com E_J/E_C (assintotico)."""
    devs = []
    for ratio in (50.0, 200.0, 800.0):
        a = alpha(0.01, 0.0, normalize=True, EJ_EC=ratio)
        devs.append(abs(a - (-EC)) / EC)
    assert devs[0] > devs[1] > devs[2], devs
    assert devs[2] < 0.05, devs
    print("T1 PASS — limite transmon: desvio %.1f%% -> %.1f%% -> %.1f%% "
          "(E_J/E_C 50/200/800)" % tuple(100 * d for d in devs))


def t2_harmonic_identity():
    """tau = 1: c1 deve ser 4/(3*pi) = 0.42441 (serie de |cos(phi/2)|)."""
    c1 = fourier_harmonics(1.0)[1]
    assert abs(c1 - 4.0 / (3.0 * 3.141592653589793)) < 1e-3, c1
    print("T2 PASS — identidade de Fourier: c1 = %.5f (4/3pi)" % c1)


def t3_anharmonicity_enhancement():
    """tau = 1 normalizado: |alpha| cresce pelo menos 3x de Phi=0 a Phi=0.8."""
    a0 = abs(alpha(1.0, 0.0, normalize=True))
    a8 = abs(alpha(1.0, 0.8, normalize=True))
    assert a8 > 3.0 * a0, (a0, a8)
    print("T3 PASS — anarmonicidade cresce: |alpha| %.4f -> %.4f GHz (%.1fx)"
          % (a0, a8, a8 / a0))


def t4_charge_noise_tradeoff():
    """tau = 1: dispersao de carga cresce com o fluxo (o preco da anarmonicidade)."""
    d0 = charge_dispersion(1.0, 0.0, normalize=True)
    d7 = charge_dispersion(1.0, 0.7, normalize=True)
    assert d7 > d0, (d0, d7)
    print("T4 PASS — compromisso medido: dispersao %.2e -> %.2e GHz"
          % (d0, d7))


def t5_convergence():
    """Base 20 vs 30: alpha deve concordar dentro de 1%."""
    a20 = alpha(1.0, 0.6, normalize=True, n_basis=20)
    a30 = alpha(1.0, 0.6, normalize=True, n_basis=30)
    rel = abs(a20 - a30) / abs(a30)
    assert rel < 0.01, (a20, a30, rel)
    print("T5 PASS — convergencia: base 20 vs 30 difere %.3f%%" % (100 * rel))


def t6_flat_potential_refused():
    """Phi = 1.0: potencial plano -> recusa explicita (par.12), nao numero falso."""
    try:
        levels(1.0, 1.0, normalize=True)
    except ValueError as e:
        assert "flat" in str(e) or "plano" in str(e) or "Phi0" in str(e), e
        print("T6 PASS — Phi = Phi0 recusado explicitamente")
        return
    raise AssertionError("Phi = 1.0 deveria ser recusado")


def t7_monotone_sweep():
    """tau = 1: |alpha| deve ser monotonico em Phi/Phi0 ate 0.8."""
    vals = [abs(a) for _, a in alpha_vs_flux(
        1.0, [0.0, 0.2, 0.4, 0.6, 0.8], normalize=True)]
    assert all(b > a for a, b in zip(vals, vals[1:])), vals
    print("T7 PASS — varredura monotona: %s" % ", ".join("%.3f" % v for v in vals))


def main():
    t1_transmon_limit(); t2_harmonic_identity(); t3_anharmonicity_enhancement()
    t4_charge_noise_tradeoff(); t5_convergence(); t6_flat_potential_refused()
    t7_monotone_sweep()
    print("\nRESULTADO: PASS — 7/7 modelo Fraunhofer proprio verificado")


if __name__ == "__main__":
    main()
