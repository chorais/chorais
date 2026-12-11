# SYN-I3 — Candidate Traceability Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I3) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Purpose

Reports the candidate chain of record — Derived Assertion Proposal → Derived Assertion Candidate → Engram Candidate → Governance Handoff — with per-stage ownership, digests, lineage pins and ENG-6 carriage visibility (SYN-X5/X6; AC-SYN-4/5; TD-SYN-2/3).

## 2. Chain of record (Fact)

Observed on every realisation output (`/tmp/syn-evidence/01-run-unconditioned.txt`, unconditioned run):

| Stage | Artefact | Digest of record | Governance boundary carried |
|---|---|---|---|
| RS-11 | Proposal estate | `8fd4adacb9ec73d86ca9a745c93b4ce72c1b3e6f09654039caef520aea8523db` | — |
| RS-13 | Candidate estate | `da6d4e87930fcc40a95015f9f6cd2da7723c008efe2ed53a1fcaedf8c0fb6853` | `Proposal != Candidate != Assertion — RS-13 constructs candidates only: no knowledge status, no assertion semantics, no promotion path; candidates enter Engram construction (RS-14) and the governance handoff (RS-15) unchanged, and only governance promotes` |
| RS-14 | Engram Candidate | `f62b16047f15245f8e64c44e674de4a5d1f968fde4b344696ca362705883381c` | `Candidate != Engram Candidate != Assertion — RS-14 assembles Engram Candidates only: … the Engram Candidate enters the governance handoff (RS-15) unchanged, and only governance promotes` |
| RS-15 | Governance handoff | `7d7e5968bbaaf0b74efd83d3109d5ecbf583d742140a67aa8407cf26e19501a3` | `handoff pins: engram candidate f62b1604…883381c; understanding event fa-understanding-event-syn-fe38f66e…c66ea (RS-15 carries, never decides)` |

Lineage pins (EI-5/GI-3 — one lineage throughout): `result a8611f90…; goal 4ab1a2c0…; strategy 9649a837…; working set cae25417…`. Every stage pin is re-derived and verified by the replay stage before the output is emitted (zero divergence, TD-SYN-7).

## 3. Ownership at each stage (Fact — ratified model exercised)

| Responsibility | Owner of record | Demonstrated by |
|---|---|---|
| Formation, proposals, candidates, Engram Candidate construction, provenance, handoff | **Synthesis** (this surface) | `produced-by lattice-synthesis` on every candidate lineage line; ENG-2 test asserts candidate owner = Synthesis |
| Admissibility / promotion | **Governance Framework** | RS-15 carries and never decides; no promotion path on any candidate; no estate write anywhere |
| Persistence | **Lattice** | zero-estate-write statement on every output; persistence only via `lattice persist` in the battery estate build |
| Preservation | **Iceberg** | untouched; no snapshot/archive surface invoked |

ENG-2/ENG-3/ENG-4/ENG-5 tests assert the ownership and boundary invariants directly (candidate owner = Synthesis; Candidate ≠ Accepted Engram; Synthesis cannot persist or preserve accepted Engrams).

## 4. ENG-6 derived-assertion candidate audit (Fact)

The CLI renders, per candidate, the full ENG-6 carriage with **verbatim evidence quotes** (observed):

```
derived assertion proposal [0] Primary (Adopt): Conditioned Derived Assertion Proposal [priority 0] under perspective fa-perspective-001 over admitted item FA-ASSERTION/asrt-bob-001 — perspective-conditioned echo posture; a recommendation, never a decision. (evidence ordinals: 0)
derived assertion candidate [0] Adopt: Conditioned Derived Assertion Proposal [priority 0] under perspective fa-perspective-001 over admitted item FA-ASSERTION/asrt-bob-001 — perspective-conditioned echo posture; a recommendation, never a decision.
  lineage: understanding event fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea; produced-by lattice-synthesis
  conditioning: absent (disclosed — no declared lens/perspective conditioning carried)
  evidence [0]: FA-ASSERTION/asrt-bob-001 — "included by the default selection posture — no Perspective rule decided this item"
```

Per-field carriage (ADDENDUM-01 §10 ENG-6 requirements):

| Required carriage | Demonstrated |
|---|---|
| Lineage | understanding event identity + produced-by, per candidate; estate-level lineage pins per stage |
| Evidence | evidence references with ordinals and **verbatim quotes** from the finding surface of the result |
| Confidence | producer recommendation class (Adopt/Discard) rides verbatim; Understanding Confidence carried as classification when declared, absent remains absent (DP-UE-D); no value fabricated |
| Perspective | `under perspective fa-perspective-001` in the candidate statement; explicit-None disclosed when nil |
| Lens | `conditioning:` line per candidate — carries the declared lens/perspective-set conditioning digest, or discloses the absence verbatim |
| Reasoning goal | the declared question enters the goal digest (`goal digest: 4ab1a2c0…`) and the reasoning trace (`PI-3 reasoning question: …`) |

**Disclosed absence:** attribution roles beyond produced-by (reviewed-by/approved-by) and signal envelopes are disclosed absences at this surface, never fabricated (SYN-I2 §3, §6).

## 5. Candidate explanation (ENG-7 — Fact)

The output answers *why was this candidate formed* through evidence: the finding surface (per-item disposition, e.g. "included by the default selection posture — no Perspective rule decided this item"), the prioritisation trace (PI-1..PI-5 with the working-set digest), the conditioning line, and the evidence quotes — all reconstructable without runtime state (EI-2/EI-5). The conditioned run (`02-run-conditioned.txt`) additionally demonstrates the *conditioning explanation*: the lens conditioning digest `0264971f…` appears both at the surface level and per-candidate, tying the outcome difference to the declared lens chain (Fixture D divergence, SYN-EC3).

## 6. Traceability matrix (Fact — trace of record)

| AC / TD | Requirement | Evidence |
|---|---|---|
| AC-SYN-4 | Engram candidate ownership demonstrated | ENG-2 test; `produced-by lattice-synthesis`; RS-15 "carries, never decides" |
| AC-SYN-5 | Derived assertion candidate ownership demonstrated | ENG-6 carriage lines; RS-13 boundary statement |
| AC-SYN-6 | Governance boundary preserved | RAT-RS14-F1/F4 refusals in tests; RS-15 carry-not-decide; exit-1 typed refusal on injected governance |
| AC-SYN-12 | Independent reviewer can explain how understanding becomes an Engram Candidate | §2 chain + §4 carriage: every stage digest-pinned and re-derivable |
| AC-SYN-13 | Independent reviewer can explain why an Engram Candidate is not an accepted Engram | governance boundary lines: no knowledge status, no promotion path, only governance promotes |
| TD-SYN-2 | 100% of Engram candidate fields attributable | SYN-EC1 sufficiency matrix — every field classified and sourced |
| TD-SYN-3 | 100% of candidate lineage preserved | lineage pins EI-5/GI-3; replay re-derivation matches all pins |

## 7. Determination

The candidate chain is traceable end-to-end: every artefact digest-pinned, every pin replay-verified, every candidate attributable to its owner, every boundary carried as text on the artefact itself. No unattributed responsibility, no ownership ambiguity, no silent promotion path exists at this surface.
