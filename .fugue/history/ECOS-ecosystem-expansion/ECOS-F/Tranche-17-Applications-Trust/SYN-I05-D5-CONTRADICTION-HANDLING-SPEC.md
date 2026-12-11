# SYN-I05-D5 — Contradiction Handling Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D5 (act §"Required Deliverables"; binds WSG-SYNP4 contradiction surfacing + ADDENDUM-01 Part I)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies contradiction surfacing as realised: incompatible relationships, opposing assertions and contradictory evidence become **explicit operational artefacts** (Contradiction Entities), never hidden state. Per ADDENDUM-01, contradiction handling is a first-order stewardship concern, not edge behaviour.

## 2. Contradiction entity of record (Fact)

`ContradictionEntity` (`synaptic.go`): `contradiction_id` (`rel-con-*`, FA-RELATIONSHIP class), left/right relationship references, `conflict_type` (closed set: **Logical / Temporal / Source / Classification / Semantic** — ADR-0140 D-6), `severity` (high when the counterparty stands at the Accepted rung — an accepted meaning is being challenged; medium otherwise), `status`, participants, and **Evidence references** carried from the challenging submission's declared evidence.

Verified entity (`07-contradictions-impact.txt`):

```
contradiction entity: FA-RELATIONSHIP/rel-con-47d48bd37b900392
  conflict type: Logical
  severity: high
  participant: FA-ASSERTION/asrt-sun-001
  participant: FA-ASSERTION/asrt-heat-001
  contradicts: FA-RELATIONSHIP/rel-act-963782b7a3119ff8
  contradicts: FA-RELATIONSHIP/rel-assert-003876e32366b5c8
  impact: FA-RELATIONSHIP/rel-act-963782b7a3119ff8 (claim in tension — conflicting relationship of record)
```

## 3. Lifecycle-rung reduction (Fact — settled determination)

One claim chain (candidate → assertion → accepted relationship) is **one claim at three lifecycle rungs**, not three competing claims. Conflict classification therefore runs against the authoritative Accepted rung of a claim when one exists (`graph.go classifyAgainstGraph`, acceptedClaims map); lower rungs of a claim whose Accepted record stands are skipped so a single conflict surfaces **exactly one** contradiction entity. Submitter-declared contradictions (rule R-C1) are classified **before** the rung skip, keyed on relationship id — declared conflicts are always surfaced (F:3 §11). Duplicate-precedence (dup return before conflict handling in `Relate`) is intended posture.

## 4. Conflict detection classes (Fact — all verified in run evidence)

| Class | Trigger | Verified leg |
|---|---|---|
| Logical | explicit negation pair over same participants (Causes vs Does-Not-Cause) | `11-ce2-beta-negation.txt` |
| Semantic | support/oppose family crossing (Supports vs Contradicts) or R-C1 declaration | `17-ce5-beta-contradicts.txt` |
| Source | confidence reversal ≥ 0.50 (CE-3) or same claim, different declared source actor (CE-7) | `13-ce3-beta-reversal.txt`, `19-ce7-beta-different-actor.txt` |
| Temporal | disjoint declared validity windows → **not** a contradiction: temporally distinct claim entering review (CE-4) | `15-ce4-beta-2026.txt` |

## 5. A1 edge-case dispositions (Fact — each verified)

- **CE-1 same relationship, conflicting evidence:** realised by the CE-2/CE-3 envelope — evidence-set disputes surface as escalation; negative evidence is never silently discarded (`11-`, `13-`).
- **CE-2 competing trusted sources:** both assertions retained, conflict exposed, no silent winner — ALPHA accept + BETA negation → `ESCALATION REQUIRED`, both records persist (`10-`, `11-`).
- **CE-3 confidence reversal:** 0.92 vs 0.12 (delta 0.80 ≥ ReversalDelta 0.50) → escalation; confidence history of both records preserved, never overwritten (`12-`, `13-`).
- **CE-4 temporal contradiction:** disjoint windows (2023 vs 2026) → `REVIEW REQUIRED` with reason prefix `temporal distinction:` — identified as temporal, not logical (`14-`, `15-`).
- **CE-5 vocabulary contradiction:** Supports vs Contradicts between identical entities → semantic escalation, governance classification required (`16-`, `17-`).
- **CE-6 relationship-chain contradiction:** impact visibility — the contradiction entity's `impact` map names the claims in tension first ("claim in tension — conflicting relationship of record"), then downstream dependents (`07-contradictions-impact.txt`). **Fact:** the flat test estate contains no downstream dependents beyond the claims in tension, so the impact set is the tension set; chain-propagation behaviour is exercised by the mechanism and demonstrated by the impact map.
- **CE-7 provenance conflict:** identical relationship, different declared source actors → source conflict; provenance chains retained in full, no provenance collapse (`18-`, `19-`).
- **CE-8 mass contradiction event:** 1203-submission batch → exactly 1 conflict surfaced and escalated, 1198 duplicates recorded, **non-conflicting submissions continued processing**; the batch was never wholesale rejected (`06-relate-batch-mass-import.txt`).

## 6. Visibility model (Fact)

Contradictions are discoverable two ways: (1) inline in every `Relate` outcome (`Contradictions` field, rendered per submission); (2) as a queryable surface `synaptic contradictions [-impact]` over the estate (`ListContradictions`), making conflict visible to operators and available to Synthesis — never hidden (SYNP4-T3 posture; WSG-SYNP4 "contradiction visibility model").

## 7. Governance boundary (Fact)

Synaptic surfaces conflict; **governance determines admissibility** (SYNAPTIC CONTRADICTION MODEL, act §CONTRADICTION MODEL; ADR-0124 D-3 propose/decide). Both competing claims persist as records; neither is promoted by the conflict itself. Escalation is the routing to governance, not the verdict.

## 8. Determination

Contradiction handling is realised as first-class, typed, evidenced, visible operational artefacts with lifecycle-rung deduplication of conflict records and full A1 Part I edge-case coverage. Determination: **REALISED**.
