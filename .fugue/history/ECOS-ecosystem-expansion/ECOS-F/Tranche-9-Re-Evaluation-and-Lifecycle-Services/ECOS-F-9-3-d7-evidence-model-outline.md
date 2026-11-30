# ECOS-F:9:3 — D-7: Evidence Model Outline (Evidence Estate for :9:4 / :9:5 / :9:6 / :9:V-01)

> Deliverable of ECOS-F:9:3 (commission §5 D-7; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: Q5, Q6 (AC-9-3-8).
>
> **Status: SPECIFICATION CANDIDATE (outline grade)** — PROPOSED, not
> ratified. Defines the evidence estate that later implementation work
> SHALL produce; full evidence specifications are produced at
> implementation stage (:9:4/:9:5) and assembly (:9:6) per the adopted
> baseline. FCQR-8-04/06/08 are consumed as design guidance only;
> ownership unchanged.

## 1. Evidence class structure (EV-9 families)

The future F:9 evidence estate comprises four classes, each with typed
evidence items, each traceable to the specification clauses it
exercises and to the CP-4 components (D-5) it serves:

### EV-9-B — Behavioural evidence (Q5)

Executable demonstrations that the specified behaviour exists. Items:

- **EV-9-B-1 — Live re-evaluation executions:** REVAL request →
  outcome on the certified estate (M7-1; CD-9-1).
- **EV-9-B-2 — Understanding consumption executions:** admitted
  `ecos/understanding/<name>@<version>` artefacts consumed in live
  re-evaluations (M7-2; CD-9-2).
- **EV-9-B-3 — Deterministic reproductions:** same pinned input set →
  identical outcome class and content, including provider-lineage-
  invariant reproductions (M7-3; CD-9-3; PV-9-3).
- **EV-9-B-4 — Lifecycle machinery executions:** schedule evaluations,
  trigger firings, stimulus handlings, review instances, projection
  refreshes as lineage-appending record chains (D-1/D-2/D-3 clauses).
- **EV-9-B-5 — Fail-closed executions:** typed failures on uncovered
  conditions (RO-5 posture; REQ-9-10; SCR-9-3; RST-9-B).

### EV-9-X — Boundary evidence (Q5)

Evidence that boundary doctrine holds across F:9 surfaces:

- **EV-9-X-1 — Canonical-identifier conformity:** all Engram-adjacent
  interaction on B-1..B-5 (BPC-9-1; M7-7; CD-9-7).
- **EV-9-X-2 — Refusal-path exercises:** typed IX-catalogue refusals
  exercised and recorded as evidence-bearing records (BPC-9-4).
- **EV-9-X-3 — Zero-prohibited-crossing demonstrations** over
  lifecycle and re-evaluation surfaces (BPC-9-3).
- **EV-9-X-4 — Zero-grant-path verification:** structural and
  behavioural verification that no lifecycle surface contains a grant
  path (NSR-1; REQ-9-05; M7-7/M7-8 posture; CP4-C4 zero-grant-search
  lineage).

### EV-9-C — Certification evidence (Q5; consumed at :9:6)

- **EV-9-C-1 — CP4-C1..C8 re-demonstrations** per the D-5 mapping
  (CD-9-1..CD-9-10), including CP4-C5 floor revalidation unchanged
  (CEM-9-2).
- **EV-9-C-2 — Trust-separation verification:** no-verdict-persistence
  demonstrations across all lifecycle surfaces (M7-5; CD-9-5).
- **EV-9-C-3 — Audit-truth demonstrations:** full lineage
  reconstruction of lifecycle progressions (M7-4/M7-8; CD-9-4/CD-9-8).
- **EV-9-C-4 — Provider-neutrality verification** at the PV-9-1..3
  level (D-6; M7-2 posture).

### EV-9-V — Validation evidence (Q6; consumed at :9:V-01)

- **EV-9-V-1 — Validation-package inputs:** the assembled
  certification estate (:9:6) with complete traceability (M7-10;
  CEM-9-3).
- **EV-9-V-2 — Disproof-favouring validation targets:** validator
  examination points chosen to challenge claims, not confirm them —
  including lifecycle behaviour specifically (Q6 answer: validation
  SHALL examine lifecycle behaviour through (a) deterministic
  reproduction of schedule/trigger/stimulus chains, (b) zero-grant
  path inspection across machinery, (c) lineage reconstruction audits,
  (d) trust-separation scans, (e) boundary refusal exercises — each
  against the closed specification clauses, not against
  implementation self-reports).
- **EV-9-V-3 — Challenge-log readiness:** each evidence item carries
  the repository references and reproduction steps a validator needs
  (repository-grounded per the :8:V-01 pattern, 40-citation /
  0-broken-reference posture).

## 2. Evidence production routing across the baseline

| Work unit | Produces | Evidence focus |
|---|---|---|
| **:9:4** — RE-EVALUATE Engine Realisation (S-1) | EV-9-B-1..3, EV-9-X-4, EV-9-C-2 partial | Engine behaviour, determinism, replay, zero-grant |
| **:9:5** — Lifecycle Machinery & Integration Realisation (S-2/S-3) | EV-9-B-4..5, EV-9-X-1..3, EV-9-C-2/3 completion | Machinery behaviour, boundary, audit |
| **:9:6** — Certification Assembly | EV-9-C-1..4 assembled; traceability matrix | CP-4-extension package (no new family; no CP-5) |
| **:9:V-01** — Independent Validation | EV-9-V-1..3 consumed and extended | Disproof-favouring validation |

## 3. Design guidance consumed — ownership unchanged

The following FCQR records are **design guidance only** for this
evidence model; their ownership and destinations remain unchanged
(commission §5 D-7):

- **FCQR-8-04 — External Replay Baselines** (DX): where feasible,
  EV-9-B-3 reproductions SHOULD compare against externally generated
  baselines rather than self-comparison (VL-12 lineage — "reproduced
  := a" tautology avoided by construction guidance).
- **FCQR-8-06 — Tautological Evidence Detection** (GOV): evidence
  items SHOULD be constructed to *observe* behaviour (outputs of
  executed paths) rather than emit constants; key-vocabulary-only
  scans SHOULD be supplemented where applicable (VL-21/VL-22 lineage
  acknowledged for design posture).
- **FCQR-8-08 — Conditional Evidence Builder Execution** (RC): future
  evidence builders SHOULD execute conditionally on the behaviour they
  claim to evidence (VL-23 lineage — unconditional-constant builders
  avoided by construction guidance).

These are inheritance-of-guidance obligations on F:9's future evidence
work, not ownership transfers and not new routed concerns.

## 4. Finding

**F-9-3-D7-1.** The future evidence estate is defined at outline grade:
four typed evidence classes (EV-9-B behavioural, EV-9-X boundary,
EV-9-C certification, EV-9-V validation) with routed production across
:9:4/:9:5/:9:6/:9:V-01, validation-examination answers for lifecycle
behaviour (Q6: five examination modes), and FCQR-8-04/06/08 consumed as
design guidance with ownership unchanged. AC-9-3-8 is served at
candidate grade.

*End of D-7.*
