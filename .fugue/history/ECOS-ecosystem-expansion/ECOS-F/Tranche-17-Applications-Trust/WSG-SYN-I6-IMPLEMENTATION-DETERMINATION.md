# SYN-I6 — Implementation Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I6) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Determination posture

The executor recommends:

```text
SYNTHESIS SERVICE REALISATION
COMPLETE · ACCEPTED (recommended)
```

with one explicit item reserved for Authority determination rather than self-dispositioned: the **ENG-EQ-2 echo posture** (SYN-I4 §4). No rollback gate tripped; no boundary violated; no silent claim recorded.

## 2. Commission §16 exit questions — answered without ambiguity (Fact)

| Question | Answer of record |
|---|---|
| Who forms understanding? | **Synthesis** (RS-3..RS-10 chain; RG-1 parity with the `understand` chain of record) |
| Who evaluates it? | **The Governance Framework** (RS-15 carries, never decides; promotion is governance's alone) |
| Who stores it? | **Lattice** (zero estate writes by Synthesis; persistence only through `lattice persist`) |
| Who preserves it? | **Iceberg** (no snapshot/archive/retention surface touched) |

## 3. Acceptance criteria roll-up

Commission §12 (AC-SYN-1..13):

| AC | Requirement | Determination | Evidence |
|---|---|---|---|
| AC-SYN-1 | Service identity explicit | SATISFIED | `StewardshipService` / `ServiceRealisation` / `RealisedChain` on every output |
| AC-SYN-2 | Understanding lifecycle surfaces realised | SATISFIED | RS-3..RS-15 chain; SYN-I1 §2 |
| AC-SYN-3 | Understanding event surfaces realised | SATISFIED | SYN-I2 |
| AC-SYN-4 | Engram candidate ownership demonstrated | SATISFIED | ENG-2; SYN-I3 §3 |
| AC-SYN-5 | Derived assertion candidate ownership demonstrated | SATISFIED | ENG-6 carriage; SYN-I3 §4 |
| AC-SYN-6 | Governance boundary preserved | SATISFIED | RAT-RS14-F1/F4/F5; RS-15 carry-not-decide; TD-SYN-4 = 0 bypasses |
| AC-SYN-7 | Persistence boundary preserved | SATISFIED | zero estate writes (TD-SYN-5 = 0) |
| AC-SYN-8 | Preservation boundary preserved | SATISFIED | no preservation surface touched (TD-SYN-6 = 0) |
| AC-SYN-9 | Replay remains valid | SATISFIED | SYN-I5; TD-SYN-7 = 0 divergences |
| AC-SYN-10 | SDK remains valid | SATISFIED | SDK untouched; SDK-C1..C6 posture preserved |
| AC-SYN-11 | `lrv` remains untouched semantically | SATISFIED | `lrv` read-only, unreferenced |
| AC-SYN-12 | Reviewer can explain understanding → Engram Candidate | SATISFIED | SYN-I3 §2/§4/§6 |
| AC-SYN-13 | Reviewer can explain Candidate ≠ Accepted Engram | SATISFIED | governance boundary carriage; only governance promotes |

ADDENDUM-01 (AC-SYN-14..28):

| AC | Determination | Evidence |
|---|---|---|
| AC-SYN-14/15/16 equivalence, replay reconstruction, source references | SATISFIED | Fixture A: byte-identical reformation (`40-replay-identity.txt`); package `TestFixtureAEquivalence` |
| AC-SYN-17/18/19 divergence via source mutation | **NOT DEMONSTRATED at this surface — superseded by the echo-boundary classification of record** (flagged for Authority determination; divergence discharged through Fixtures C/D/MPV) | `41-fixture-b-echo-posture.txt`; SYN-I4 §4 |
| AC-SYN-20 replay valid despite divergence | SATISFIED | conditioned/MPV runs replay zero-divergence (02/03/21) |
| AC-SYN-21..28 strong criteria (equivalence, divergence, identities, no unexplained divergence, no unsupported admission, reviewer explanation) | SATISFIED except the source-mutation divergence dimension as above | SYN-I4 §3–§6, §7; SYN-EC2/EC3 |

ADDENDUM-02 (AC-SYN-29..35):

| AC | Determination | Evidence |
|---|---|---|
| AC-SYN-29 equivalent recreation | SATISFIED | byte-identical (empty permitted-difference set by construction) |
| AC-SYN-30 divergent recreation | SATISFIED (conditioning + relationship mutation channels) | 01 vs 02/03; Fixture C package test |
| AC-SYN-31 candidate replay sufficient for reconstruction | SATISFIED | SYN-EC4: Existing Model Sufficient |
| AC-SYN-32 source-change influence | NOT DEMONSTRATED — echo boundary (flagged) | `41-fixture-b-echo-posture.txt` |
| AC-SYN-33 relationship-change influence | SATISFIED | Fixture C (declared corpus membership) |
| AC-SYN-34 conditioning-change influence | SATISFIED | Fixtures D + MPV (`02`, `03`) |
| AC-SYN-35 reviewer can explain equivalence/divergence | SATISFIED | SYN-EC2/EC3 explanation columns |

## 4. Threshold roll-up

TD-SYN-1..7 (commission §13): all SATISFIED — 100% responsibilities mapped (SYN-I3), 100% candidate fields attributable (SYN-EC1), 100% lineage preserved (digest pins + replay), 0 governance bypasses, 0 persistence violations, 0 preservation violations, 0 replay divergences.
TD-SYN-8..11 (ADDENDUM-01 §9): all SATISFIED as recorded in SYN-I4 §7.

## 5. Rollback gates (commission §14) — none tripped (Fact)

Synthesis persisted no accepted Engram; governance ownership was never lost; candidate lineage and attribution are complete; no replay divergence was introduced.

## 6. Execution checklist (SYN-X1..X10)

All ten realised (Fact): service identity; runtime boundaries preserved; governance handoff explicit; understanding-event visibility; candidate visibility; Engram-candidate visibility; replay compatibility; SDK compatibility; `lrv` compatibility; Makefile updated (`evidence-synthesis` target — the battery entry point; no new runtime command required a build-rule change).

## 7. Reserved item for Authority determination (explicit, not self-dispositioned)

**SYN-RES-1 — ENG-EQ-2 echo posture.** Source-content mutation does not manifest at the deterministic echo surface (SYN-I4 §4). The Authority is asked to determine one of:

1. **Accept as boundary of record** — content sensitivity is a future-estate/operational-review question (the CF-PFR-2 pattern); Synthesis acceptance proceeds unchanged. *(Executor's recommendation — Inference: consistent with the programme's honest-classification posture and with the accepted WS-D-UR-01 C5 echo constraint.)*
2. **Commission a content-resolving formation surface** — a separate definition act; does not reopen this realisation (the candidate artefact, ownership model, replay identity and boundaries are independent of the finding).

## 8. Deliverables of record

SYN-I1..I6 (this set), SYN-EC1..EC4 (ADDENDUM-02 matrices), aggregate `WSG-SYN-Implementation-ALL_DELIVERABLES.md`, session-log §22. Implementation artefacts (read-only evidence, not committed): `internal/synthesis/`, `cmd/lattice/synthesis.go`, `scripts-syn/`, `Makefile` `evidence-synthesis` target; battery evidence `/tmp/syn-evidence/`.
