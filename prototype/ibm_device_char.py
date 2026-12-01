#!/usr/bin/env python3
"""
IBM DEVICE CHARACTERIZATION — o que REALMENTE se pode medir no plano free.
=====================================================================

O artigo do Fraunhofer qubit (arXiv:2603.06830v1) é teoria de desenho de
junção Josephson: NÃO é testável num transmon da IBM. O que É testável no
plano gratuito é a caracterização do dispositivo que a IBM nos dá:

  T6  readout_fidelity  — erro de leitura em |0> e em |1> (circuitos simples)
  T7  t1_relaxation     — T1 por circuitos X + delay(t) + measure, ajuste
                          exponencial de P(1)

Critérios declarados ANTES da execução (par.12):
  - readout: erro < 5% em cada estado; senão, resultado reportado como
    RUIM, não escondido.
  - T1: ajuste com R² >= 0.80 e P(1) decrescente; T1 estimado é reportado
    com a incerteza do ajuste. NÃO há aprovação/reprovação por valor de T1
    (é propriedade do dispositivo, não do nosso código).

Sem controlo de pulso: só circuitos e medidas. Nenhum job é inventado.
"""
import os
import sys

DELAYS_US = (0.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0, 256.0)


def fit_t1(delays_us, p1):
    """Ajuste exponencial P1(t) = A*exp(-t/T1) por regressão em log.

    Devolve dict com t1_us, a, r2 (no espaço log) e n pontos válidos.
    """
    pts = [(t, p) for t, p in zip(delays_us, p1) if p > 0.0]
    if len(pts) < 3:
        return {"ok": False, "reason": "menos de 3 pontos com P1 > 0"}
    n = len(pts)
    xs = [t for t, _ in pts]
    ys = [__import__("math").log(p) for _, p in pts]
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if sxx == 0:
        return {"ok": False, "reason": "todos os atrasos iguais"}
    slope = sxy / sxx
    intercept = my - slope * mx
    if slope >= 0:
        return {"ok": False, "reason": "P1 não decresce — ajuste inválido"}
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (intercept + slope * x)) ** 2 for x, y in zip(xs, ys))
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    return {"ok": True, "t1_us": -1.0 / slope, "a": __import__("math").exp(intercept),
            "r2": r2, "n": n}


def readout_errors(counts0, counts1):
    """Erro de leitura: e0 = P(1|prep 0), e1 = P(0|prep 1)."""
    def _p(c, key, total):
        return c.get(key, 0) / total if total else 0.0
    t0 = sum(counts0.values())
    t1 = sum(counts1.values())
    e0 = _p(counts0, "1", t0)
    e1 = _p(counts1, "0", t1)
    return {"e0": e0, "e1": e1}


def readout_verdict(errs, max_err=0.05):
    ok = errs["e0"] < max_err and errs["e1"] < max_err
    return {"ok": ok, "max_err": max_err,
            "verdict": "BOM" if ok else "RUIM (reportado, não escondido)"}


def t1_verdict(fit, p1, min_r2=0.80):
    if not fit.get("ok"):
        return {"ok": False, "reason": fit.get("reason", "ajuste inválido")}
    decreasing = all(a >= b for a, b in zip(p1, p1[1:]))
    ok = fit["r2"] >= min_r2 and decreasing
    return {"ok": ok, "r2": fit["r2"], "decreasing": decreasing,
            "verdict": "VÁLIDO" if ok else "SUSPEITO (reportado)"}


# ------------------------------------------------------------------ qiskit
def build_char_circuits():
    """Circuitos T6 (readout) e T7 (T1). Requer qiskit; não instala nada."""
    from qiskit import QuantumCircuit
    circ = {}
    for name, ops in (("readout_0", []), ("readout_1", ["x"])):
        qc = QuantumCircuit(1, 1)
        for op in ops:
            getattr(qc, op)(0)
        qc.measure(0, 0)
        circ[name] = qc
    for d in DELAYS_US:
        qc = QuantumCircuit(1, 1)
        qc.x(0)
        if d > 0:
            qc.delay(int(round(d * 1000)), 0, unit="ns")
        qc.measure(0, 0)
        circ["t1_%gus" % d] = qc
    return circ


def _load_sdk():
    try:
        import qiskit  # noqa: F401
        import qiskit_ibm_runtime  # noqa: F401
        return True
    except ImportError:
        return False


def run_characterization(shots=1024):
    token = os.environ.get("IBM_QUANTUM_TOKEN", "")
    if not token:
        print("SKIP (§12): IBM_QUANTUM_TOKEN ausente — nenhum job submetido, "
              "nenhum ID inventado.")
        return 3
    if not _load_sdk():
        print("SKIP (§12): qiskit / qiskit-ibm-runtime não instalados.")
        return 3

    from qiskit_ibm_runtime import QiskitRuntimeService, Sampler

    service = QiskitRuntimeService(channel="ibm_quantum", token=token)
    backend = service.least_busy(operational=True, simulator=False)
    print("BACKEND:", backend.name)
    circuits = build_char_circuits()
    sampler = Sampler(mode=backend)
    counts = {}
    job_ids = {}
    for name, qc in circuits.items():
        job = sampler.run([qc], shots=shots)
        job_ids[name] = job.job_id()
        counts[name] = job.result()[0].data.meas.get_counts()

    errs = readout_errors(counts["readout_0"], counts["readout_1"])
    rv = readout_verdict(errs)
    print("T6 readout: e0=%.4f e1=%.4f -> %s" % (errs["e0"], errs["e1"], rv["verdict"]))

    p1 = []
    for d in DELAYS_US:
        c = counts["t1_%gus" % d]
        tot = sum(c.values())
        p1.append(c.get("1", 0) / tot if tot else 0.0)
    fit = fit_t1(DELAYS_US, p1)
    tv = t1_verdict(fit, p1)
    if fit.get("ok"):
        print("T7 T1: %.1f us (R2=%.3f) -> %s"
              % (fit["t1_us"], fit["r2"], tv["verdict"]))
    else:
        print("T7 T1: ajuste inválido ->", tv.get("reason"))
    print("JOB IDS:", job_ids)
    return 0 if rv["ok"] else 1


if __name__ == "__main__":
    sys.exit(run_characterization())
