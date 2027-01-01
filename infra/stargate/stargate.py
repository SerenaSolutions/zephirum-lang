# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Serena Quantum Solutions
"""Exportador Prometheus do pipeline de decisão ZEPHIRUM."""
import os, time, requests
from prometheus_client import start_http_server, Counter, Gauge

ENDPOINT = os.environ["ZQEA_ENDPOINT"]
veredos = Counter("zephirum_vereditos_total", "Vereditos do verificador", ["veredito"])
latencia = Gauge("zephirum_verificacao_segundos", "Latência da última verificação")
saude = Gauge("zephirum_verificador_no_ar", "1 se o autoteste do verificador passou")

def ciclo():
    try:
        r = requests.get(ENDPOINT, timeout=20).json()
        ok = r.get("autoteste", {}).get("vetores_oficiais_conferem") is True
        saude.set(1 if ok else 0)
        t0 = time.time()
        requests.post(ENDPOINT, json={"recibo": {}}, timeout=20)
        latencia.set(time.time() - t0)
        veredos.labels(veredito=r.get("veredito", "REFUSED")).inc()
    except Exception:
        saude.set(0)

if __name__ == "__main__":
    start_http_server(9101)
    while True:
        ciclo()
        time.sleep(60)
