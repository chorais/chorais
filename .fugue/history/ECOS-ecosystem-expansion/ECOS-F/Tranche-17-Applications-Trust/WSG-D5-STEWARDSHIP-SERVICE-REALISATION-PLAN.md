# WSG-D5 — Stewardship Service Realisation Plan

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§14 WSG-D5)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. Governing Boundaries

- **Stewardship first** (commission §3/§15): a surface is built only where a
  stewardship responsibility of record demands it — never because a
  technical decomposition suggests it (AC-WSG-6).
- **`lrv` protection** (R-17-2/R-17-3; ADDENDUM-01): no plan item below
  alters `lrv` behaviour. Any item that would require behavioural change in
  the reference instrument (LC-1..LC-9) is flagged **AUTHORITY-GATE** and
  stops at the escalation triggers (AT-1..AT-5).
- **Serial commissioning** (R-17-4): each phase below becomes work only
  under its own recorded WS-G commission. This plan sequences; it does not
  pre-authorise.
- **Naming discipline** (CF-WSG-4) and **invocation guidance** (CF-WSG-5)
  bind every artefact produced under this plan.
- **Runtime distinction** (R-17-5): everything built here is Operational
  Runtime; `lrv` remains Reference Runtime; Application Runtime is not
  entered by this plan.

## 1. Phase Structure

### P1 — Assessment & Groundwork (this commission — COMPLETE)

WSG-D1..D7 delivered: independence matrix, storage/dissemination analysis,
operator + developer inventories, this plan, usage assessment, determination.

### P2 — Developer-Experience Backbone (canonical examples & guidance)

The recognised route to Proof Of Usability (DECOR-ECOS.F-17 Opportunities).

| # | Item | Inputs of record | Output |
|---|---|---|---|
| P2-1 | **EX-CONF** — Confidence Family Canonical Example (CF-WSG-1) | `internal/confidence`; confidence families (R-17-1 foundation) | Developer walkthrough doc + executable example over `lattice` surfaces |
| P2-2 | **EX-EXCH** — Exchange Canonical Walkthrough (CF-WSG-2) | `cmd/lattice-exchange` Model-1 behaviour (WSF-D7-OD1 realisation) | Canonical walkthrough: two participants, export → gate → write-once point → import → provenance extension → governance record |
| P2-3 | **EX-LENS-101** — Lens Behaviour Canonical Explanation (CF-WSG-3) | `internal/lens`; `lattice lens`; ADR-0121 | EX-LENS-101 doc, embedding CF-WSG-5 invocation guidance verbatim |
| P2-4 | **Invocation Guidance enforcement** (CF-WSG-5) | LV-02 finding of record | Binding doc rule: Lens Conditioning requires the multi-perspective execution path — embedded in P2-3 and all lens/perspective docs |
| P2-5 | **Public SDK proposal** | `internal/` module-visibility observation (WSG-D4 §0) | ADR-candidate for an exported stable API package — **requires ADR approval gate** (`docs/adr/` protected) |

### P3 — Operator Surface Completion (synaptic · pathfinder · synthesis · registry · governance)

| # | Domain | Items (from WSG-D3 gaps) | Notes |
|---|---|---|---|
| P3-1 | Synaptic | relationship inspection/traversal surfaces; contradiction exploration (read-plane first, per WSG-D1 row 2) | Relationship aggregates (F:12 §10) as the read-scale mechanism |
| P3-2 | Pathfinder | navigation & collection traversal workflows; path analysis (Tier-3 state only) | Independently scalable — safe parallel track (WSG-D1 row 3) |
| P3-3 | Synthesis | composition review surface; multi-perspective execution workflow docs | CF-WSG-5 guidance embedded in every surface |
| P3-4 | RegistryHub | family review; administration; change-history surfaces | Registry family model of record (ADR-0158/0159 lineage) |
| P3-5 | Governance | review / challenge / approval / decision operator surfaces | Zero-grant discipline (REQ-9-05) maintained; decision surfaces route as descriptive data through the certified governance path |

### P4 — Preservation Surfaces (Iceberg)

Snapshot, archive, recovery, rehydration operator surfaces over the F:12
§6–§9 models of record. Order within phase follows the recovery sequence
(F:12 §9). **Governance-coupled by design:** destructive operations remain
policy-driven; AI-controlled delete stays "Not Recommended" absent explicit
governance approval (F:12 §13). Iceberg is lattice-scoped — surfaces must
preserve that boundary (WSG-D2 Q4/Q5).

### P5 — Service Interfaces & APIs (justified deferral until here)

Service Interface / API / Administrative Surface classes (commission §5)
are **deferred with justification** (commission §4 permits "unless
explicitly justified otherwise"): the realised runtime exposes
stewardship capability through the library + instrument layer; stable
multi-tenant service interfaces presuppose WS-S trust fabric decisions
(CF-WSS-1..2 — WS-S territory) and the storage-posture decisions this
package records (WSG-D2). Deferral is a sequencing judgement, not a gap.

## 2. Sequencing Rationale

- **Read-plane before write-plane:** P3 leads with read-heavy, independent
  domains (Synaptic reads, Pathfinder) where independent scaling is safe
  (WSG-D1 §2), before governance-coupled write surfaces (P3-5, P4).
- **Developer experience before operator breadth:** P2 canonical examples
  make existing realised surfaces usable without harness knowledge — the
  cheapest measurable usability gain (commission §1).
- **Preservation last:** Iceberg surfaces depend on the maturity of the
  artefact surfaces they preserve, and are the most governance-coupled.

## 3. Authority Gates Register

| Gate | Trigger | Consequence |
|---|---|---|
| AG-1 | Any P2–P5 item requires `lrv` behavioural change | Stop; Authority act required (LC-1..LC-9; ADDENDUM-01 §6) |
| AG-2 | P2-5 SDK extraction | ADR approval gate (`docs/adr/` protected; Governance Core §9) |
| AG-3 | Any item would alter replayability / traceability / evidence lineage / governance | AT-5 escalation (ADDENDUM-01 §8) |
| AG-4 | Service-interface realisation (P5) | Requires WS-S trust-fabric posture (CF-WSS-1..2) + fresh WS-G commission |
| AG-5 | Absence-preservation operationalisation or any OPENING-01 §9 candidate surfaces in P4 | Candidates, not pre-approved — Authority act required (ADDENDUM-01 §9) |

## 4. Acceptance Hooks

Each phase inherits commission §13 acceptance criteria; phase closure under
R-17-4 will require measurable demonstration (DECOR Exit expectations):
surface inventories re-statused (WSG-D3/D4 pattern), workflows executed
without RTM/CEM/harness knowledge (commission §1), and CF-WSG register
items re-dispositioned — no item silently disappears.

## 5. Classification Discipline

- **Facts:** P1 complete (this package); realised-surface inventory
  (WSG-D3/D4); model baselines for all P3/P4 items.
- **Inferences:** phase ordering and the P5 deferral justification —
  reasoned from WSG-D1 independence findings, WSG-D2 storage posture and
  CF-WSS routing of record; not authority decisions.
- **Assumptions:** none beyond inherited foundations (R-17-1).

**Confidence Score: 83 · Level: HIGH** — grounded in delivered
assessments and accepted models; sequencing and deferral judgements are
labelled inferences; nothing pre-authorised (R-17-4 preserved).
