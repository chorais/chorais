# UT-D3 — Derivation Driver Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Which derivation drivers feed Understanding Tension, and is every admitted driver classified, evidence-backed and within the closed TDI-D6 matrix?

## 2. Driver catalogue of record

| Driver of record | Axis | Source surface | TDI-D6 standing |
|---|---|---|---|
| `contradiction` | relationship | Synaptic (TI-5A surface, `synthesis run -tension`) | accepted (TDI-D6 Input 1) — untouched |
| `support-opposition-balance` | relationship | Synaptic | accepted — untouched |
| `confidence-reversal` | relationship | Synaptic | accepted — untouched |
| `provenance-divergence` | relationship | Synaptic | accepted — untouched |
| **`understanding-divergence`** | **understanding** | **Synthesis (`internal/synthesis/tension.go`)** | **realised by this commission (TDI-D6 Input 6 — Understanding Divergence, Valid)** |

The driver set remains **closed**. `driverOfRecord` (`internal/tension/contracts.go`) admits exactly the five drivers above; any other driver string is a typed matrix refusal.

## 3. Consumed inputs of the understanding driver

The `understanding-divergence` driver consumes, per the UT-D2 model:

1. **Understanding divergence** (primary): distinct divergence digests within a declared formation scope — TDI-D6 Input 6, Valid.
2. **Recorded conceptual opposition**: the `conceptual-opposition` Metadata marker — realised as the recorded-opposition pass (UT-2), scoped to distinct-divergence pairs.

TR-D6-6 is honoured: **engram candidates never feed derivation.** No engram candidate, candidate-divergence or formation-interior state (lens state, MPV, conditioning state, adjudicated outcomes) is admitted as a driver input — the divergence digest is computed over formed, admitted results, signals and canonical-input digests only.

## 4. Rejected inputs (standing TDI-D6 determinations, preserved)

The rejected input families remain rejected and are structurally unreachable from the new provider:

- duplicate understandings (equivalence collapses them before signalling);
- low-confidence-alone signals;
- incompleteness;
- lens / MPV / conditioning state;
- adjudicated outcomes;
- engram candidates (TR-D6-6).

## 5. Driver classification evidence (UT-G2)

Required evidence — driver catalogue, driver classification, replay evidence — with the pass condition "every driver classified, no unsupported driver admitted":

| UT-G2 requirement | Evidence | Outcome |
|---|---|---|
| Driver catalogue | §2 table; `internal/tension/contracts.go` driver constants and `driverOfRecord` | catalogue closed at five drivers |
| Driver classification | `TestMatrixRefusesUnknownDriverAndSide` (unknown driver and unknown side each refused typed); `TestUTTN3UnknownDriverRefused` (driver not in T1..T5 rejected) | every admitted driver classified; unknown refused |
| Replay evidence | `TestUTT4ReplayConsistencyVarianceNone` — driver attribution is part of the assessment identity replayed with variance NONE | driver set is replay-stable |

## 6. Finding / Evidence / Determination / Implication

- **Finding**: the understanding axis contributes exactly one new driver to the closed set; its inputs are the TDI-D6 Valid Input 6 plus recorded conceptual opposition, and no rejected input family is reachable.
- **Evidence**: driver constants and `driverOfRecord` in `internal/tension/contracts.go`; derivation passes in `internal/synthesis/tension.go`; `TestMatrixRefusesUnknownDriverAndSide`, `TestUTTN3UnknownDriverRefused`, `TestUTT4ReplayConsistencyVarianceNone` — all PASS.
- **Determination**: every driver is classified; no unsupported driver is admitted; the matrix of record is enforced, not documented.
- **Implication**: future driver candidates require both a TDI-D6 matrix amendment and a derivation-revision change before they can feed any tension axis.

## 7. Determination

The derivation driver assessment is complete: the driver catalogue of record is the closed five-driver set, `understanding-divergence` is the sole new driver, realising TDI-D6 Input 6 without amendment to the matrix, and the fail-closed matrix enforcement is evidenced at test level.
