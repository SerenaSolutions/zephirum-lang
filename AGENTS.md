# AGENTS.md — rules every coding agent reads first

1. Audit before editing (Regra Zero). No change without reading the file and its tests.
2. No claim without a receipt, a job id, or a test that reproduces it. Otherwise write "not demonstrated".
3. Simulation is never reported as hardware. A hash is integrity, never truth.
4. Trivalent semantics are preserved: 1 / 0 / REFUSED. REFUSED never coerces to 0 or 1.
5. No fabricated numbers, benchmarks, job ids or results.
6. Every change ships with tests; a failing test is investigated, never deleted.
7. Public contracts and receipt formats change only through an RFC.
8. Run `pytest -q` and the evals before proposing a merge.
