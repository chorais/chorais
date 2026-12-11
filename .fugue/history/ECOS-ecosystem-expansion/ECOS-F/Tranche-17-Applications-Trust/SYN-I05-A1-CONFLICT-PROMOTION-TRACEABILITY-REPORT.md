# SYN-I05-A1 — Relationship Conflict, Contradictory Evidence & Promotion Traceability Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-A1 (Addendum to AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

ADDENDUM-01 strengthens the Implementation-05 acceptance burden across contradictory evidence chains, contradiction promotion/persistence behaviour, conflict influence on promotion decisions, and promotion traceability. This report consolidates the addendum evidence. Part III's TM-1..TM-25 adjudication lives in D9 §4; CE-1..CE-8 dispositions in D5 §5; this report carries the addendum-specific determinations.

## 2. Contradictory evidence chains (Fact)

Every conflicting submission retains **both** the existing record and the challenging record, each carrying its own provenance chain and declared evidence. Verified pairs:

- CE-2 (`10-`/`11-ce2-*.txt`): ALPHA Causes 0.90 accepted; BETA Does-Not-Cause 0.88 → `ESCALATION REQUIRED`, Logical conflict, severity high. No silent winner, no last-writer-wins.
- CE-3 (`12-`/`13-`): reversal 0.92 → 0.12 (delta 0.80 ≥ ReversalDelta 0.50) → escalation; both confidences recorded in the conflict explanation; neither record overwritten.
- CE-7 (`18-`/`19-`): same claim, ALPHA vs BETA source actors → Source conflict; *"provenance chains are retained in full, no provenance collapse"*.
- CE-1: evidence-set disputes ride the same envelope — the challenging submission's declared evidence is carried into the contradiction entity's Evidence references (D5 §2), so the dispute is auditable, not discarded.

## 3. Contradiction promotion and persistence behaviour (Fact)

- **No auto-promotion under conflict:** a conflicted submission can never promote. `classify` precedence places escalation above acceptance; ESCALATION REQUIRED persists candidate + assertion rungs and a conflict entity, but no accepted relationship (verified: no `relationship:` line in legs 11/13/17/19).
- **Persistence:** conflict entities are persisted FA-RELATIONSHIP records (`rel-con-*`) in the estate, queryable via `synaptic contradictions [-impact]` (leg 07). Contradiction state survives the session; it is estate-resident, not in-memory.
- **Resolution routing:** the entity's `status` field and the persisted decision records give governance the handles for later admissibility disposition; Synaptic does not resolve conflicts itself (ADR-0124 D-3).

## 4. Conflict influence on promotion decisions (Fact + Inference)

**Fact:** conflicts deterministically route to escalation and thereby block promotion — conflict presence is a first-order input to the promotion decision, demonstrated across all four conflict classes (Logical/Semantic/Source, Temporal-as-distinct). **Inference:** because classification is a pure function with pinned constants, conflict influence is replayable: the same conflict will always produce the same routing, which is the audit property the addendum demands.

## 5. Promotion traceability (Fact — AC-11)

Verified reconstruction of an active relationship, end to end (leg `21-trace-accepted-relationship.txt`):

```
Relationship rel-act-b8b6c381ac78e0bd  (type Causes, Accepted, confidence 0.90)
  → Decision FB-GOVERNANCE-RECORDS/rel-decision-b8b6c381ac78e0bd
      authority class "Acceptance", instrument "Promotion", policy synaptic-governance-policy-v1,
      attribution "Approved By=synaptic-policy:...", recorded 2026-12-11T13:23:46Z
  → Assertion rel-assert-b8b6c381ac78e0bd (Supposed)
  → Candidate rel-cand-b8b6c381ac78e0bd (Proposed)
  → Evidence FA-ASSERTION/asrt-orbit-001
  → Source doc:EX-SUN (provenance class "User Created", created 2026-12-11T13:23:46Z)
missing links: none — the chain reconstructed in full (A1 AC-11)
```

The addendum's four questions are all answerable from the record set alone: **Where did it come from?** (candidate + source hop) · **Why was it accepted?** (auto-accept envelope reason + policy attribution) · **Who or what accepted it?** (policy-attributed decision record — no fabricated reviewer) · **Which evidence existed?** (evidence hop). Fail-closed complement verified: genuinely absent lineage is disclosed (`22-trace-missing-links.txt`), never fabricated.

## 6. Mass-contradiction batch (CE-8) — verified outcome and reconciliation (Fact)

1203-submission batch (`06-relate-batch-mass-import.txt`): `auto-accepted: 1 · review required: 3 · escalation required: 1 · duplicates recorded: 1198 · conflicts surfaced: 1 · records persisted: 13 · exit=0`.

**Reconciliation of record:** 1203 = 1 accepted (first Causes) + 3 review (first Influences/Supports/Related-To over the same participants — Stage-3 similar match) + 1 escalation (first Does-Not-Cause vs the accepted Causes rung — Logical) + 1198 duplicates (1196 in-predicate repeats + 2 negation re-submissions resolved by duplicate precedence). **Non-conflicting relationships continued processing throughout; the batch was never wholesale rejected** — the addendum's CE-8 failure condition ("entire batch rejected") does not occur. Lifecycle-rung reduction guaranteed exactly **one** contradiction entity for the mass conflict event (D5 §3).

## 7. Addendum acceptance criteria (Fact)

- Contradiction preservation — both claims + entity persist under all conflict classes: PASS.
- Contradiction visibility — inline outcomes + queryable `-impact` surface: PASS.
- Contradiction governance — escalation routing, no self-resolution: PASS.
- Contradiction traceability — evidence-carrying entities, provenance-retaining pairs: PASS.
- Promotion traceability — AC-11 reconstruction, fail-closed disclosure: PASS.

## 8. Determination

ADDENDUM-01's strengthened evidence burden is fully discharged: conflict handling verified as first-order stewardship behaviour across CE-1..CE-8, promotion fully traceable, and no silent winner, silent discard, silent overwrite or batch collapse exists anywhere in the evidence. Determination: **REALISED**.
