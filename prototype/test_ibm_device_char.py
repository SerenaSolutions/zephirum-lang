#!/usr/bin/env python3
"""
TESTES OFFLINE da caracterização de dispositivo IBM (T6/T7).
Verifica o que pode ser verificado sem hardware: ajuste, critérios,
recusa sem token e construção dos circuitos. Nada é inventado.
"""
import math
import os
import sys

from ibm_device_char import (DELAYS_US, build_char_circuits, fit_t1,
                             readout_errors, readout_verdict, run_characterization,
                             t1_verdict)


def t1_fit_recovers_known_t1():
    true_t1 = 120.0
    p1 = [0.95 * math.exp(-t / true_t1) for t in DELAYS_US]
    # ruído determinístico pequeno
    p1 = [max(0.0, p + (0.004 if i % 2 else -0.004)) for i, p in enumerate(p1)]
    fit = fit_t1(DELAYS_US, p1)
    assert fit["ok"], fit
    err = abs(fit["t1_us"] - true_t1) / true_t1
    assert err < 0.10, (fit["t1_us"], true_t1)
    print("T1 PASS — ajuste recupera T1=%.1f us (erro %.1f%%)" % (fit["t1_us"], err * 100))


def readout_error_math():
    c0 = {"0": 970, "1": 30}
    c1 = {"1": 950, "0": 50}
    e = readout_errors(c0, c1)
    assert abs(e["e0"] - 0.03) < 1e-9, e
    assert abs(e["e1"] - 0.05) < 1e-9, e
    print("T2 PASS — erros de leitura calculados (e0=3%%, e1=5%%)")


def readout_criteria():
    good = readout_verdict({"e0": 0.02, "e1": 0.03})
    bad = readout_verdict({"e0": 0.02, "e1": 0.20})
    assert good["ok"] and not bad["ok"], (good, bad)
    print("T3 PASS — critério de readout aceita 3%% e rejeita 20%%")


def t1_criteria_reject_nonmonotonic():
    p1 = [0.9, 0.95, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3]   # sobe no início
    fit = fit_t1(DELAYS_US, p1)
    v = t1_verdict(fit, p1)
    assert not v["ok"], v
    print("T4 PASS — T1 suspeito rejeitado (P1 não monótona)")


def skip_without_token():
    saved = os.environ.pop("IBM_QUANTUM_TOKEN", None)
    try:
        rc = run_characterization()
    finally:
        if saved is not None:
            os.environ["IBM_QUANTUM_TOKEN"] = saved
    assert rc == 3, rc
    print("T5 PASS — sem token: SKIP (§12), exit 3, zero job inventado")


def circuits_build_with_qiskit():
    try:
        import qiskit  # noqa: F401
    except ImportError:
        print("T6 SKIP (§12) — qiskit não instalado (declarado)")
        return
    c = build_char_circuits()
    assert len(c) == 2 + len(DELAYS_US), len(c)
    assert "readout_1" in c and "t1_64us" in c
    print("T6 PASS — %d circuitos construídos (2 readout + %d T1)"
          % (len(c), len(DELAYS_US)))


def main():
    t1_fit_recovers_known_t1()
    readout_error_math()
    readout_criteria()
    t1_criteria_reject_nonmonotonic()
    skip_without_token()
    circuits_build_with_qiskit()
    print("\nRESULTADO: PASS — caracterização pronta para o token do dono")


if __name__ == "__main__":
    main()
