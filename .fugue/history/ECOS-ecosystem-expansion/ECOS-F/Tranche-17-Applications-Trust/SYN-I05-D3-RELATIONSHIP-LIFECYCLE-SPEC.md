# SYN-I05-D3 — Relationship Lifecycle Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D3 (act §"Required Deliverables"; binds WSG-SYNP1 relationship governance policy)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the realised relationship lifecycle — the governance stages, validation rules, approval pathways and escalation conditions of the act's WSG-SYNP1 objective — as the realised chain of record: **candidate → assertion → governance review → promotion → relationship graph** (service identity line, run evidence).

## 2. Lifecycle of record (Fact)

```
Submission ──► REL-CANDIDATE (Proposed)
        │ Stage 2: normalise (vocabulary governance)
        │ Stage 3: deduplicate / classify against graph
        ▼
REL-ASSERTION (Supposed) ──► governance classification (Stage 4)
        ├─ AUTO ACCEPT ──────► promotion ──► REL-ACT (Accepted) ──► graph
        ├─ REVIEW REQUIRED ──► governance review queue (no promotion)
        ├─ ESCALATION REQUIRED ► governance escalation (no promotion)
        ├─ AUTO REJECT ──────► verdict recorded, nothing persisted
        └─ DUPLICATE RECORDED ► dedup record, existing relationship stands
```

Every stage is a persisted, traceable record hop (D2 §2). Nothing transitions silently: each transition is a record with an identifier, a decision record and provenance (verified by `relationship-trace`, evidence `21-trace-accepted-relationship.txt`).

## 3. Governance stages and validation rules (Fact)

**Stage 1 — Structure validation.** Submission structure, participant classes, confidence decimal in [0.0, 1.0]. Failure → AUTO REJECT.

**Stage 2 — Vocabulary validity.** `NormalisePredicate` against `synaptic-vocabulary-v1` (D4). Unknown spelling → REVIEW REQUIRED with vocabulary-extension reason (verified `03-relate-vocabulary-review.txt`); retired spelling → AUTO REJECT (verified `04-relate-retired-predicate.txt`).

**Stage 3 — Graph classification.** `classifyAgainstGraph` (D5/D6 details): participant-set comparison, same-claim detection, duplicate/revision/temporal/provenance/negation-family analysis. Phantom participants → AUTO REJECT (verified `05-relate-phantom-subject.txt`: *"phantom reference: subject participant 'asrt-phantom-999' does not resolve in the declared estate — the candidate is rejected, never silently admitted"*).

**Stage 4 — Deterministic classification.** `classify` executes the pinned policy. Precedence: escalation > review > acceptance (code, `synaptic.go:532`). Closed outcome set (ADR-0140 D-6).

**Stage 5 — Promotion.** AUTO ACCEPT promotes: candidate + assertion + decision record + accepted relationship persisted; the promoted relationship receives `relationship_id`, revision lineage and provenance chain (act §SYNAPTIC ENTITY MODEL, "Relationship Revision": relationships are never silently overwritten — realised as Derived-From lineage per D8 §4).

## 4. Approval pathways (Fact — verified outcomes)

| Pathway | Requirements (policy of record) | Verified evidence |
|---|---|---|
| AUTO ACCEPT | trusted source actor + approved vocabulary member + no detected conflict + confidence ≥ 0.70 | `01-relate-auto-accept.txt` |
| REVIEW REQUIRED | below-floor confidence, untrusted source, vocabulary extension, revision candidate, temporal-distinct claim | `02-`, `03-`, `15-ce4-beta-2026.txt` |
| ESCALATION REQUIRED | logical / semantic / source / provenance conflict with an existing record | `11-`, `13-`, `17-`, `19-*.txt` |
| AUTO REJECT | invalid structure, retired predicate, phantom reference, invalid provenance | `04-`, `05-*.txt` |
| DUPLICATE RECORDED | same claim, same actor, confidence within ExactDuplicateDelta 0.05 | batch leg (1198 recorded) |

## 5. Escalation conditions (Fact)

Escalation fires when the submission conflicts with an existing graph record: explicit negation pair (Logical — CE-2), support/oppose family crossing (Semantic — CE-5), confidence reversal ≥ 0.50 (Source — CE-3), same claim different source actor (Source — CE-7), submitter-declared contradiction (R-C1, Semantic, keyed on relationship id — deliberately classified before lifecycle-rung reduction). All escalations retain **both** records: no silent winner, no last-writer-wins (A1 Part I failure conditions — none of which occur in run evidence).

## 6. Automated governance options (Fact)

AUTO ACCEPT is the automated pathway: it is the *mechanical execution* of the declared policy, not a governance decision made by Synaptic (ADR-0118; D1 §5). The decision record attributes acceptance to `Approved By=synaptic-policy:synaptic-governance-policy-v1` — policy attribution, never a fabricated reviewer (declared-surface-actor discipline, evidence `21-trace-accepted-relationship.txt`).

## 7. Lifecycle ownership (Fact — DESIGN-05-DISPOSITION-01 §3 conformity)

Synaptic owns relationship formation, classification, confidence, strength, decay, contradiction and lifecycle stewardship **within this chain**. It does not own knowledge (assertions are referenced, never created), discovery, understanding, governance doctrine, preservation, or registry definition. TM-24/TM-25 boundary review: no synthesis ownership violation and no governance bypass exist in the realised code path (D7).

## 8. Determination

The relationship lifecycle is realised exactly as ratified, with every transition a persisted record hop, deterministic classification under a pinned policy, and closed outcome sets. Determination: **REALISED**.
