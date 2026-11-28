# STACK_MAP — where ZEPHIRUM sits in the quantum compiler stack

Reference: founder-supplied gold-standard stack survey (2026-11-28). This document is a
positioning map, not a claim that any component is implemented. States per house standard.

## 1. Position of the house

ZEPHIRUM is **not** competing on the language/compiler axis. Its product is the *decision
layer* (verdict 1/0/REFUSED before execution, sealed receipt). Therefore the stack map is
read in one direction only: what we must **consume** to be pluggable, and what we must
**never re-implement**.

| Layer | Gold-standard tools | House decision |
|---|---|---|
| Front-end / DSL | Guppy, Catalyst (JAX JIT), CUDA-Q, Q#, Silq | NOT ours. We consume their outputs (QASM3 / QIR). |
| IR & compilation | MLIR, QIR, OpenQASM 3 | CONSUME. Our qasm3.py parses a **declared subset** only. |
| Optimization | ZX-calculus (PyZX/QuiZX), TKET, StaQ/VOQC | CONSUME, optional pre-pass. Never claim our own optimizer. |
| FTQC / QEC | Stim, PyMatching, lattice-surgery compilers | CONSUME for the decision of "is this circuit simulable / decodable". |
| Control & pulses | Qiskit Pulse/OpenPulse, ARTIQ, QUA | OUT OF SCOPE for Gen 1. Pulses are vendor physics. |
| Simulation | cuQuantum, Quimb/ITensor (MPS) | CONSUME behind the adapter contract (WP1). |

## 2. Consequences for Gen 1 (binding)

1. `docker/zephirum_core/qasm3.py` keeps the declared-subset parser; expanding the grammar
   requires a documented list plus adversarial tests (WP2). No OpenQASM 3 conformance claim.
2. Adapters must declare capability, never assume it (WP1). A backend that cannot execute
   an operation must be refused, not downgraded silently.
3. Precision contract (WP5) precedes any optimization pass: optimizing on unverified
   numerics is a claim without evidence.
4. The decision layer must be able to answer three questions about a circuit *before*
   execution: simulable classically (Clifford / Gottesman-Knill), requires non-Clifford,
   or outside the declared subset (REFUSED).

## 3. On the "Rust/C++ + MLIR, Python only as UI" recommendation

Assessed and **not adopted for Gen 1**. Reasons, stated as engineering trade-offs:

1. The current core is Python and already carries receipts, conformance and 257 passing
   tests. A rewrite would discard verified evidence for an unverified one.
2. Our product is a *gate*, not a compiler: latency budget is per-decision, not per-circuit
   synthesis. The measured path (3.4k decisions/s, docs/MATURITY.md) is adequate for the
   gate use case.
3. MLIR/QIR integration is a Gen 2 candidate, gated on: a written contract, a benchmark
   showing the current path is the bottleneck, and a migration plan with parity tests.

State of this decision: ESPECIFICAÇÃO (proposal recorded, founder decision pending).

## 4. What we adopt now, in order

1. WP2 conformance corpus (falsifiability of the declared QASM subset).
2. WP5 numerical precision contract.
3. WP1 adapter contracts with declared capabilities.
4. Stim / PyMatching as **optional** consumers for a future "is this decodable" verdict.
