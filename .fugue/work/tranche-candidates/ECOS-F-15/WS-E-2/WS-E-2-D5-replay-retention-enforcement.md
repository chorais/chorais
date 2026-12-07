# WS-E-2-D5 — Replay Guarantee & Retention Enforcement

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-2-COMMISSION-01 (COMMISSIONED) §4, deliverable D5, §§6–7 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-2 Handler Framework & Registration
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour/policy.go` — `RetentionPolicy`, `DefaultRetentionPolicy`, `Effective`, `Validate`; floor arithmetic `family.CheckFloor` (WS-E-1 D4 estate); enforcement points in `runtime.go` (`NewRuntime`, `recordFor`) and `verify.go` (SectionPolicy)
- **Architectural basis:** WS-E-RETENTION-DISPOSITION-01 §§4–9 (adopted); WS-E-ARCHITECTURE-ADOPTION-01 §§4–8 (RT-4 clarification, RL-1, RL-2, provider split)

---

## 1. Enforcement of record

The adopted architecture separates **outcome class**, **retention class** and **replay guarantee** as independent dimensions (RETENTION-DISPOSITION-01 §4) and fixes the provider split (ADOPTION-01 §8). WS-E-2 enforces it at three executable points:

| Point | Mechanism | When |
|---|---|---|
| Construction | `RetentionPolicy.Validate(reg)` → `family.CheckFloor` per family; any undershoot refuses `NewRuntime` | commission §7 |
| Registration | `family.ValidateContract` refuses a contract whose `ReplayRequirement` undershoots any served family's guarantee | D2 §3 |
| Report time | `Verify` re-checks policy floors over the live registry (`SectionPolicy`, rule `RL-2`) — defense-in-depth | D6 |

## 2. Deployment retention policy

`RetentionPolicy.ByFamily` declares, per family ID, the retention class through which the deployment intends the family's replay guarantee to be honoured. Semantics:

- **Doctrine owns guarantees** — each family's `Replay` + `Satisfaction` declaration (WS-E-1-D4) defines its floor and how it may be satisfied: AUTHORITATIVE = RET-4 + Persisted alone (derivation or aggregation cannot stand in); HISTORICAL = RET-3+ or Derivation; SUMMARY = RET-2+ or Aggregate/Derivation.
- **Deployment owns retention behaviour** — `Effective(fam)` resolves the policy declaration when present, otherwise the family's own doctrine declaration (`fam.EffectiveReplayRetention()`). `DefaultRetentionPolicy()` defers every family to doctrine — the floor-equality default posture.
- **Providers own storage** — the policy never touches storage mechanics (D3).
- **Retention determines retention** — the policy declares retention behaviour only and **never reclassifies outcomes**; it is orthogonal to outcome class by construction (no outcome-class input exists in the policy type).

## 3. RL-2 Replay Guarantee Floor Constraint (commission §7)

Binding rule, enforced as typed ET-1 refusals naming `RL-2`:

> Deployment Policy **may exceed** Replay Guarantees.
> Deployment Policy **may never undershoot** Replay Guarantees.
> An undershoot constitutes a **Conformance Failure** — not a deployment choice.

Evidence (`TestRATE2G5ReplayFloorEnforcement`):

- F-5 (HISTORICAL / Persisted) declared at RET-2 by deployment policy → **construction refused, RL-2**.
- F-5 declared at RET-4 (excess) → accepted.
- Default (floor equality) → accepted.

Handler-level undershoot is equally refused at registration: a contract declaring `HISTORICAL` against F-6's AUTHORITATIVE floor is refused (`TestRATE2F2ReplayFloorUndershoot`, rule `RL-2`), while a floor-equality derivation binding on F-2 (HISTORICAL / Derivation) is accepted (`TestRATE2D2HistoricalByDerivationFamily`). A `ReplayRequirement` must satisfy **every** family the contract serves — the check is per-served-family, not per-first-family.

Per-outcome retention below a family's default remains legal where the WS-E-1 matrices declare it (F-3/F-5/F-8 per-outcome carve-outs): no downward retention check is reintroduced; the durable floor (RL-1) and the explicit declared retentions are the only constraints — exactly as reviewed and dispositioned.

## 4. RL-1 Durable Witness Rule (commission §6)

Durable outcomes must demonstrate the four minimum identifiers — Signal Identity, Event Identity, Subject References, Source References — sufficient to reconstruct lineage after transient retention expiry. Enforced at three independent points:

1. **Contract declaration** — durable contracts must declare the full `family.RL1MinimumIdentifiers` set (registration refusal, `TestRATE2F3DurableMissingLineage` first half).
2. **Provider floor** — `MemoryLedger.Record` refuses any record failing `validateLineage`, never persisting incomplete (D3 §3).
3. **Runtime pre-check** — `recordFor` surfaces the same refusal before recording, so dispatch evidence never silently loses a record (runtime.go).

Lineage never depends on preservation of transient signal instances: escalation envelopes carry the original's Event/Source/Subject lineage verbatim (D4 §3).

## 5. RT-4 clarification as code posture

ADOPTION-01 §5 (RT-4 strict superset of RT-3) is honoured by the floor arithmetic itself: an AUTHORITATIVE guarantee can only be satisfied at RET-4 with Persisted satisfaction — every RT-4 posture satisfies all RT-3 guarantees, not conversely. Code identifiers are `RET-1..RET-4` exclusively (naming determination ADOPTION-01 §9: RT-1..RT-9 remain Repository Truth in `internal/platform`; no rename migration).

## 6. Checklist disposition (commission §4, D5)

- [x] Replay guarantee enforcement operational — construction, registration and report-time gates (AC-E2-5, AC-E2-9)
- [x] Retention enforcement operational — per-class retention on records; policy-declared retention behaviour; never reclassifying (AC-E2-2)
- [x] RL-2 — undershoot refused as Conformance Failure at both deployment and handler level (§3)
- [x] RL-1 — three-point durable witness enforcement (§4)
- [x] RT-4 > RT-3 relationship expressed in floor arithmetic, not convention (§5)
- [x] Provider split binding — doctrine/deployment/provider each own exactly their dimension (§2)

## 7. Test evidence

`go test ./internal/stimulus/behaviour/` — RAT-E2-G5 PASS; TestRATE2F2 PASS; TestRATE2D1/D2/D3/D4 (transient RET-1, derivation HISTORICAL, aggregate RET-2, governed RET-4 postures all enforced) PASS; TestRATE2F3 PASS. Full `go test ./...` green.

*End of WS-E-2-D5.*
