# SPIN-QUBIT READINESS — internal development agenda

Founder request 2026-11-28: analyse spin qubits and put them on the agenda to improve the
internal development of the ZEPHIRUM language and the ZYQL decision algorithm.
**Status of every item here: ESPECIFICAÇÃO.** Nothing below has been validated on spin hardware.

## 1. What spin qubits are, and why they are not "another superconducting"

A spin qubit encodes the state in the spin of a single electron (or hole) confined in a
silicon quantum dot, manipulated electrically (ESR/EDSR) instead of with microwave lines.
Verified public state as of late 2026:

1. Silicon spin is pursued industrially: Diraq signed a US$38M letter of intent under the
   CHIPS Act and opened a Santa Monica hub; Intel shipped the 12-qubit Tunnel Falls research
   chip; QuTech runs a dedicated spin-qubit scaling conference.
2. Fidelities: superconducting two-qubit gates are quoted at 99.9%+ in production systems
   (99.921% average on H2-1, industry report 2026). Spin two-qubit fidelities are in the high
   99% range in single devices and degrade in dense arrays, which is the scaling problem.
3. The characteristic failure modes are different from superconducting: electrostatic
   crosstalk in dense gate arrays (arXiv 2309.01849), detuning and crosstalk calibration drift
   (arXiv 2507.10661), slower gate times, operation around 1-2 K, and readout via spin-to-charge
   conversion.

Consequence for the house: a decision layer that is hardware-agnostic must be able to express
these hazards. If ZYQL only knows "shots" and "backend name", it cannot refuse a spin job that
should be refused.

## 2. What the gate should be able to REFUSE on spin hardware

This is the concrete product value: the verdict happens *before* the job is queued.

| Hazard | Refusal code (proposed) | Condition |
|---|---|---|
| Circuit too deep for coherence | `DEPTH_EXCEEDS_T2` | estimated depth x gate time > declared T2 budget |
| Topology violation | `CONNECTIVITY_VIOLATION` | two-qubit gate on non-adjacent dots in the declared 2D array |
| Simultaneity hazard | `CROSSTALK_UNMODELLED` | parallel gates on neighbours without a declared crosstalk model |
| Stale calibration | `CALIBRATION_STALE` | device calibration older than the declared window |
| Readout statistics | `SHOTS_BELOW_POWER` | shots insufficient for the declared CI at the target effect size |

Each code is a first-class REFUSED reason, sealed in the receipt. No silent downgrade.

## 3. Agenda (ordered)

1. **A1 — capability profile for spin backends (extends WP1, #148).** The adapter contract must
   declare: native gate set, connectivity graph, T1/T2, readout fidelity, crosstalk model
   presence, calibration timestamp. A backend that cannot declare these cannot receive a job.
2. **A2 — spin hazard refusal codes (extends WP2, #146).** Implement the five codes above as
   adversarial conformance cases: for each code, a circuit that must be refused and one that
   must pass.
3. **A3 — precision contract for readout statistics (extends WP5, #147).** Shot noise, binomial
   confidence intervals, and the declared minimum shots for a target effect size.
4. **A4 — same-decision harness.** One decision, executed on simulator and on hardware, with the
   honest label (`SIMULADO` / `HARDWARE`) and no advantage claim. Comparison is evidence, not
   marketing.
5. **A5 — watch-list, no endorsement.** Diraq, Intel, QuTech/SiMOS, Quantum Motion. Criteria to
   add an adapter: public API, documented native gates, declared calibration endpoint. Vendor
   names stay out of product copy; the product says "quantum hardware bridge".

## 4. Honest limits

1. The house has no spin-qubit access today. Every item above is unvalidated design.
2. Do not claim spin readiness, spin advantage or device-level knowledge before a real job id
   exists with a sealed receipt.
3. This document does not alter any public contract; it feeds WP1/WP2/WP5.
