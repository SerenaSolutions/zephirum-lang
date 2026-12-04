#!/usr/bin/env python3
"""Portão de privacidade: nome de backend real não entra em documento público.

Por que existe: a sanitização de 04/12/2026 renomeou backends em 44 documentos,
mas deixou 203 ocorrências no repositório, incluindo job_id que identifica o
hardware pela API da IBM.

Regra que este portão aplica:
- PROSA PÚBLICA (docs/, book/, site/, README, CHANGELOG, posts): nome real de
  backend e job_id bruto são PROIBIDOS. Falha.
- EVIDÊNCIA HISTÓRICA (experiments/, examples/recibos/): não é reescrita.
  Reescrever recibo selado quebra o selo SHA3-256 e destrói a prova. Esses
  caminhos são apenas contados e reportados, nunca alterados.

Uso:
    python3 tools/check_backend_names.py            # verifica (exit 1 se falhar)
    python3 tools/check_backend_names.py --reportar # só mostra números
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# Backends IBM reais conhecidos. A lista é a fonte da verdade do portão.
REAIS = [
    "marrakesh", "fez", "brisbane", "kyiv", "sherbrooke", "torino", "osaka",
    "kawasaki", "strasbourg", "quebec", "prague", "cleveland", "mumbai",
    "montreal", "washington", "cairo", "hanoi", "seattle", "rensselaer",
    "nazca", "kingston", "peekskill", "almaden", "brooklyn", "manila",
    "jakarta", "geneva", "pittsburgh", "tenerife", "aachen", "brussels",
]
PADRAO_BACKEND = re.compile(r"ibm[_-](" + "|".join(REAIS) + r")\b", re.I)
PADRAO_JOB = re.compile(r"\bdb[a-z0-9]{14,}\b")

PROSA = ("docs/", "book/", "site/", "posts/", "benchmarks/", "README.md",
         "CHANGELOG.md", "NAMING.md", "docs/reports/")
EVIDENCIA = ("experiments/", "examples/recibos/", "docker/tests/")
EXT_PROSA = {".md", ".html", ".txt"}


def caminhos():
    for p in RAIZ.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in EXT_PROSA:
            continue
        rel = p.relative_to(RAIZ).as_posix()
        if any(rel.startswith(x) for x in EVIDENCIA):
            continue
        if rel.startswith(".git/"):
            continue
        yield rel, p


def main() -> int:
    so_relatorio = "--reportar" in sys.argv
    falhas, evidencia = [], []
    for rel, p in caminhos():
        try:
            texto = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for m in PADRAO_BACKEND.finditer(texto):
            linha = texto[: m.start()].count("\n") + 1
            falhas.append((rel, linha, m.group(0)))
        for m in PADRAO_JOB.finditer(texto):
            linha = texto[: m.start()].count("\n") + 1
            falhas.append((rel, linha, "job_id " + m.group(0)))

    for p in RAIZ.rglob("*.json"):
        rel = p.relative_to(RAIZ).as_posix()
        if not any(rel.startswith(x) for x in EVIDENCIA):
            continue
        try:
            texto = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        n = len(PADRAO_BACKEND.findall(texto))
        if n:
            evidencia.append((rel, n))

    print(f"prosa pública com nome real: {len(falhas)} ocorrência(s)")
    for rel, linha, achado in falhas[:40]:
        print(f"  {rel}:{linha}  {achado}")
    if len(falhas) > 40:
        print(f"  ... e mais {len(falhas) - 40}")
    print(f"\nevidência histórica (não alterada, selo preservado): "
          f"{len(evidencia)} arquivo(s), {sum(n for _, n in evidencia)} ocorrência(s)")
    if so_relatorio:
        return 0
    if falhas:
        print("\nFALHA: sanitize a prosa pública ou mova o dado para evidência declarada.")
        return 1
    print("\nOK: nenhuma prosa pública vaza backend real.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
