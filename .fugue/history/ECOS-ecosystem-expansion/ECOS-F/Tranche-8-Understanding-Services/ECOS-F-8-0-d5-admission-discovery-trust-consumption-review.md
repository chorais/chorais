# ECOS-F:8:0 — D-5 Admission, Discovery and Trust Consumption Review

> Work unit: **ECOS-F:8:0** · Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> · Date: 2026-11-27. Consolidates commission questions **Q5 (Artefact
> Admission), Q6 (Discovery Consumption), Q7 (Trust Consumption)** into one
> consumption model.
>
> **ANALYSIS RECORD — CONSUMPTION MODEL ONLY.** Governed by BC-1 (ECOS-CON-ADM-01),
> BC-2 (ECOS-CON-DIS-01), BC-3 (ECOS-CON-TRUST-01). No behaviour changes,
> no semantics amended, nothing implemented.

---

## 1. Admission — how Understanding Artefacts enter the system (Q5)

### 1.1 Governing rule

All admission-related activity is governed by **ECOS-CON-ADM-01** (BC-1),
tracing to ADR-0154. ECOS-CON-ADM-01 §5: successor artefact classes
(a) begin from the recorded mapping, (b) consume certified pipeline
machinery for any stage the Store seam does not realise, (c) classify
every delta per D-CON-1 CR-9, (d) treat pipeline-stage extension as
Realisation Activity under D-CON-1.

### 1.2 Admission path for the class

The Understanding Artefact enters exclusively through the named pipeline
**Construct → Ingest → Validate → Arbitrate → Coerce** (ADR-0154 D-2
L244–255), staged as mapped by ECOS-CON-ADM-01 §3:

| Stage | Consumption posture | Notes |
|---|---|---|
| Construct | Identity binding per ADR-0151 (`namespace/name@version`); namespace = authority decision item | Class is a new artefact class — full pipeline machinery consumed, not a seam extension (ECOS-CON-ADM-01 §4 D1) |
| Ingest | Carriage of PR-1..PR-6 provenance begins here (ADR-0157 D-5 carriage floor) | Provenance travels with the record; never becomes trust |
| Validate | Fail-closed validation; typed failures at the earliest layer (FR-CAN-1 map, ADR-0154 D-6 L321–334); denials persist nothing | Round-trip byte-identity posture inherited from the certified estate (RESTART-BASELINE-01 §7 L110–112) |
| Arbitrate | **Conformant-by-absence** at the seam (ECOS-CON-ADM-01 §3); the class itself consults no authority at understanding time | If any future class requires authority consultation, that is new Realisation Activity (ECOS-CON-ADM-01 §4 D2) — not authorised here |
| Coerce | Output integrity; fail-closed output posture (ECOS-CON-ADM-01 §3 row 4, Conformant) | No permission records persisted (ADR-0154 D-4) |

### 1.3 Provenance obligations (within admission)

- PR-1..PR-6 as the carriage model (ECOS-CON-TRUST-01 §3 provenance row);
  chains extend only (D-CON-1 CR-5; ADR-0157 D-6).
- Trust verdicts, grants, interpretations, acceptance decisions MUST NOT
  travel as provenance (ADR-0157 D-5); carried provenance ≠ trusted
  provenance.
- Unanswerable required provenance element = FF-9 fail closed
  (ADR-0157 D-5); partial lineage never lowers the carriage floor
  (D-2 #17).

### 1.4 Classification requirements

Every admission delta introduced by the new class is classified through
**CR-9** (conformance ≠ total realisation) as required by M6-5; the
classification record is a certification-evidence obligation (M6-5),
produced in successor work unit :8:3 scope.

### 1.5 Fail-closed obligations

Fail closed at every stage; deny rather than default; denials persist
nothing; no bypass of the named pipeline (RBRIEF §7 red-flag consumed by
ECOS-CON-ADM-01 §1). No weakening of any certified fail-closed property.

## 2. Discovery — how Understanding consumes discovery outputs (Q6)

### 2.1 Governing rule

All discovery-related activity is governed by **ECOS-CON-DIS-01** (BC-2)
and ADR-0156. R-2/R-3 are moot for ECOS successor scope (authority
rulings; AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01 §3 R-2/R-3):
ECOS-F:8 consumes ADR-0156 doctrine exactly as certified; no
equivalence exercise, no grammar work, no discovery runtime (GC-12/13).

### 2.2 Candidate-set consumption posture

- Understanding production consumes discovery outputs **as candidate
  sets only** — never as interpretations, copies, resolutions, or
  authority signals (ADR-0156 D-1 L212–231).
- Candidate sets remain candidate sets: consumption never promotes a
  candidate; promotion occurs only through admission (M6-6; §1 above).
- Discovery expressions are never persisted as references on the
  artefact (ADR-0152 D-I); the artefact records sources by typed
  reference, not by discovery expression.
- Governance-first pipeline posture inherited: Governance Filter →
  Collection Filter → Discovery Execution → Candidate Set; monotonic
  narrowing; Filter Trail provenance; Realised-Empty is first-class
  (ADR-0156 D-3). Understanding never widens a candidate set beyond its
  discovery posture, and resolution never widens authority scope
  (ADR-0152 D-D).

### 2.3 Surface classification discipline (ECOS-CON-DIS-01 D2)

Any F:8 work touching `internal/discovery` or `internal/query` must
first classify every touched surface against ADR-0156's layer model
using ECOS-CON-DIS-01's vocabulary ("registry-side discovery substrate"
vs "discovery layer under ADR-0156"), and must not extend
`internal/discovery` into ADR-0156 layer semantics without a fresh
commission tracing to D-CON-1 (ECOS-CON-DIS-01 §4 D2).

### 2.4 Prohibited behaviours (M6-6)

Discovery never grants; query never grants; no discovery runtime
construction; no discovery grammar; no visibility-policy grammar; no
materialisation of discovery candidates through discovery (D-2 #23
contact); no trust/governance evaluation inside discovery.

### 2.5 Certification obligations

M6-6 demonstrations + ADR-0156 prohibitions demonstrated as part of the
Understanding Capability Extension (DI-A); candidate-set-only behaviour
is a certification claim, evidenced in :8:2 scope.

## 3. Trust — how Understanding consumes trust (Q7)

### 3.1 Governing rule

All trust-related activity is governed by **ECOS-CON-TRUST-01** (BC-3)
and ADR-0157. The ECOS-F:7 TRUST-USE-DECISION is **Layer B — confirmed
and subsumed**; Layer A is **absent in the ECOS estate
(conformant-by-absence)** (ECOS-CON-TRUST-01 §3).

### 3.2 Layer-B consumption posture

- Trust relevant to Understanding is Layer B only: use-posture
  evaluation, INV-2-owned, local and sovereign (ADR-0157 D-2/D-7).
- **Evaluated at use** — at the moment the artefact (or its sources) is
  consumed, not before, not at production (M6-8).
- **Never cached** — no trust state persists on the artefact, in caches,
  or in any materialised surface (ECOS-F:7 CP4-C3 lineage).
- **Never propagated** — zero propagation paths; Layer B outcomes never
  travel with the artefact, in provenance, or across boundaries
  (ADR-0157 D-7; GC-8; BC-4).
- **Layer A stays admission-side**: no Layer-A surface is created by
  F:8; any admission-side authority-trust concern routes through
  ECOS-CON-ADM-01 (ECOS-CON-TRUST-01 §4 D2).
- Outputs are conditions-not-records; favourable provenance never writes
  a trust outcome (ADR-0157 D-6).

### 3.3 Provenance interactions

- Provenance (PR-1..PR-6) travels with the artefact and is consumed
  read-only; it never substitutes for trust and never produces a trust
  outcome (ADR-0157 D-5/D-6).
- No stored trust metadata of any kind on the class (supersedes the
  historical Engram trust-metadata concept — D-2 #19).

### 3.4 Certification obligations

M6-8 demonstrations (evaluate-at-use, never-cached, never-propagated)
evidenced in :8:7 scope; trust posture traces to ECOS-CON-TRUST-01 and
CP4-C3.

## 4. Consolidated consumption model (one view)

```text
                ┌────────────────────────────────────────────┐
                │ certified discovery surfaces (ADR-0156)    │
                │ candidate sets ONLY (M6-6)                 │
                └──────────────┬─────────────────────────────┘
                               ▼
        Understanding Event (execution-scoped, deterministic, M6-2)
                               ▼
        Understanding Artefact (the one class, DI-C)
                               ▼
   ADMISSION: Construct → Ingest → Validate → Arbitrate → Coerce
   (ECOS-CON-ADM-01 mapping; CR-9 deltas; fail-closed; M6-5)
                               ▼
        Durable record: identity ADR-0151 · provenance PR-1..PR-6 (CR-5)
                               ▼
   USE: resolution via Registry Seam ONLY (M6-7, ADR-0152)
        trust = Layer B, at use, never cached, never propagated
        (M6-8, ADR-0157, ECOS-CON-TRUST-01)
                               ▼
   (optional, separate governance-gated stage)
   Engram Construction → Engram Candidate → Governance → Engram
   (ACA-09 D-1/D-2 — unchanged; see D-6)
```

## 5. Routed concerns

| # | Concern | Route |
|---|---|---|
| RC-A | Arbitrate has no seam equivalent; the class requires none — any future authority-consultation need | New Realisation Activity under D-CON-1, authority-commissioned (ECOS-CON-ADM-01 §4 D2) |
| RC-B | ADR-0154 D-10 migration items (OB-2/OB-4/OB-7) unexecuted | Authority-reserved; excluded from all successor ECOS tranches (ECOS-CON-ADM-01 §4 D4) |
| RC-C | AC-08-2 / ADR-C11 live item (discovery/visibility scoping) | Authority-owned; no F:8 work proceeds against it (D-2 RC-2) |
| RC-D | Any field design approaching a trust surface (D-2 RC-1) | D-CON-1 CR-3 routing at work-unit design time |

*End of D-5.*
