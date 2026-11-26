# RA-TAX:2 — Registry Taxonomy — Tranche Open Summary

```text
Tranche:        RA-TAX:2 — Registry Taxonomy
Programme:      REGISTRY-ARCHITECTURE
Date opened:    2026-11-25
DECOR anchor:   DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2
Session:        RA-TAX-2-OPEN-01
Status:         ACTIVE
```

> This summary is informational and non-authoritative (FM-M1).
> The authoritative record of this opening is the session log
> (`session-log.md`), the DECOR (`DECOR.md`), and the verbatim authority
> acts cited below. Where any difference exists, the authority acts govern.

---

## Purpose

RA-TAX:2 defines the taxonomy of the Registry — Families, Types,
Instances, allocation rules, and classification semantics — as
implementation-neutral architectural concepts over the ratified Registry
Core (commission §1–§2). The tranche exists to organise **meaning**, not
files, storage, or implementation structures (commission §3; ACX-T1).

It answers, from evidence: what a Registry Family is (Q-A1), what a
Registry Type is (Q-A2), how Family/Type/Instance relate and how Registry
Objects participate in that hierarchy (Q-A2A), how objects are allocated
to Families (Q-A3), how Families preserve meaning, authority, and
classification (Q-A4), how cross-family references behave (Q-A5), whether
independently implemented registries can classify equivalent objects
identically (Q-A6), and which Families exist at the top level and why
(Q-A7). The taxonomy aspect of the primary question — are Personas,
Clusters, Pipes, Filters, Perspectives, and Lenses Registry Families or
Registry Types — shall be validated or rejected from evidence (ACX-T6).

The tranche contributes directly to programme completion conditions
CC-6 (Registry Families defined, justified, related, ratified, with
allocation rules) and CC-2 (tranche outputs).

## Success Criteria

Acceptance framework per commission §9 (AC-T1..AC-T7):

| # | Criterion |
|---|---|
| AC-T1 | Families are defined, justified, related, and ratified; family-allocation rules exist. Satisfies CC-6 at tranche level. |
| AC-T2 | The Family / Type / Instance distinction is explicitly defined and internally consistent. |
| AC-T3 | The taxonomy is implementation-neutral — no taxonomy element requires Python, Go, RegistryHub, Lattice, or any specific implementation. |
| AC-T4 | Equivalent objects can be classified consistently across multiple implementations, supporting One Logical Registry Surface. |
| AC-T5 | Cross-family references are defined without creating architecture contradictions. |
| AC-T6 | Every candidate family receives an explicit disposition — Accepted / Modified / Merged / Split / Rejected — with rationale. |
| AC-T7 | Outputs are sufficient to enable RA-REL:3 without additional recovery work. |

## In Scope

- Top-level Registry Families: definition, justification, and ratification (CC-6).
- Family-allocation rules and cross-family reference rules at taxonomy level.
- Family / Type / Instance hierarchy and Registry Object participation (Q-A2A).
- Type model and its relation to Families; type vocabulary reconciliation.
- Taxonomy aspects of T-7, T-10, G-7, G-8, G-10, and T-8 (taxonomy side only — A3).
- Candidate Family Inventory with explicit dispositions (AC-T6). Minimum
  candidates: Runtime, Authority, Evidence, Knowledge, Observation,
  Execution, Extension, Cognition (commission §7); additionally Governance,
  Capability, Topology (interview §4F). The inventory is a review input,
  not a pre-approved outcome.
- Deliverables D-5 `registry-taxonomy-v1.md`, D-6 `registry-family-v1.md`,
  D-7 `registry-type-v1.md` (see Expected Deliverables).

## Out of Scope

Commission §10 non-goals bind (R-TAX-2). The tranche shall not:

```text
Implement Go code

Modify RegistryHub

Implement Lattice

Define APIs

Define Federation

Define Convergence

Define Runtime Behaviour

Define Issuance Protocols

Define Identity Retirement

Repair ADR Status Drift
```

Nor produce a naming catalogue without ownership, allocation, authority,
and classification semantics.

Routed (observation permitted, disposition not):

- API side of T-8 — RA-API:4 (interview §2 A3).
- Relationship semantics beyond allocation rules — RA-REL:3.
- Federation and convergence — RA-FED:5.
- FCQR / GOV-DEBT disposition — observe only (A6/R-4).

## Expected Deliverables

| # | Artefact | Content |
|---|---|---|
| D-5 | `registry-taxonomy-v1.md` | Authoritative taxonomy specification. |
| D-6 | `registry-family-v1.md` | Authoritative family specification. |
| D-7 | `registry-type-v1.md` | Authoritative type specification. |

Deliverable numbering and content follow RA-TAX-2-COMMISSION-01 §8, which
governs over the TIER-1 successor charter where differences exist.

## Potential Follow-On Work

- **RA-REL:3 — Registry Relationships** (expected successor, AC-T7): builds
  on D-5..D-7 without additional historical recovery (Recover Once, Reuse
  Many Times — R-TAX-4).
- Route-outs become successor inputs: API side of T-8 → RA-API:4;
  federation implications → RA-FED:5.
- Any taxonomy conclusion bearing on CC-2/CC-6 is recorded against the
  programme completion model at tranche review.

## Executive Summary

RA-TAX:2 opened 2026-11-25 under commission RA-TAX-2-COMMISSION-01 with
TIER-1 charter provenance from the ratified RA-CORE:1 outputs
(closed AD-RA-CORE-1-REVIEW-01 §7, 2026-11-25). Entry preconditions: six
MET; EP-7 resolved by authority decision A3 (taxonomy side of T-8 owned
by RA-TAX:2; API side routed to RA-API:4). Standing pauses B1–B9 carried
in force unchanged (A1: no lift required). Governing inputs are the
ratified Registry Core outputs and Authoritative Input Set v1 — not
re-derived; findings WF-6..WF-8 and AF-1..AF-4 bind as architectural
context (R-TAX-5). Authority-supplied architecture context (interview
§4A–4F; Phase 3A ACX-T2..ACX-T6) is captured as hypotheses to be
validated or rejected from evidence — notably the Registry Domain vs
Registry Family distinction (ACX-T2), the five-layer working
interpretation with RegistryHub as entrypoint realisation (ACX-T3), and
the Family-or-Type question for Personas/Clusters/Pipes/Filters/
Perspectives/Lenses (ACX-T6). Transition confidence: 75 (MEDIUM), all six
opening signals applied, no negatives. Work proceeds through DECOR work
streams WS-1..WS-4 toward deliverables D-5, D-6, D-7.

---

```text
END OF TRANCHE OPEN SUMMARY — RA-TAX-2-OPEN-01
```
