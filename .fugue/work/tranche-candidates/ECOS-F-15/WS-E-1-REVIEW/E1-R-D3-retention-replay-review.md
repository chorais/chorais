# E1-R-D3 — Retention & Replay Review (Sections C/D)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §5, deliverable D3 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-1 Signal Family Contracts
- **Scope:** Section C — Retention Class Registry (WS-E-1-D3) · Section D — Replay Guarantee Registry (WS-E-1-D4) · Review questions E1-RQ-3, E1-RQ-5, E1-RQ-6 (retention/replay dimension)
- **Ground truth:** `lattice/internal/stimulus/family/retention.go`, `replay.go`, `family.go` (adopted families), `verify.go` (Retention/Replay sections), `family_test.go` (RAT-E1-G3, G4, D2, D3, D4, F2)

---

## 1. Retention registry completeness (Section C — E1-RQ-3)

All four retention classes are declared as a ranked, closed vocabulary (`retention.go`):

- **RET-1..RET-4** carry the ADOPTION-01 §9 RETAIN-AND-DISAMBIGUATE naming (RT-1..RT-9 remain Repository Truth in `internal/platform`; the one-to-one mapping is documented at the type declaration and no bare RT-* identifier appears in the family package).
- **RT-4 ⊃ RT-3 relationship documented and executable:** `AtLeast` implements strict-superset ordering; `DurableFloor` raises every Candidate and Governed outcome to RET-4 under the ambiguity rule (ADOPTION-01 §5). RAT-E1-D4 (governed family) proves a Governed-outcome contract is held to the RET-4 floor.
- **Ambiguity handling documented:** `EffectiveRetention` raises, never lowers — the only direction doctrine permits. There is no downward override path in code, matching WS-E-1-D6 §9 (per-outcome retention below a family's *default* remains legal where the adopted matrix declares it — F-3 operational failures RET-3, F-4 observations RET-2, F-6 telemetry RET-2, F-8 requests RET-1 — provided the durable floor is honoured).
- **Durable vs transient examples present:** F-5 (ledger RET-3 / traces RET-1), F-8 (outcomes RET-3 / requests RET-1), F-1 (summaries RET-2) exercise both ends of the spectrum.
- **Recording ≠ Persist Forever honoured:** `RetentionTransient`'s documentation records that an Observational outcome may be RET-1 and remain fully recorded (Resolved + Classified + Observable) — the RETENTION-DISPOSITION-01 §4 definition, not persistence.

**RL-1 acknowledged** on the registry: the Durable Witness Rule is enforced structurally at handler registration (see §3), not merely acknowledged.

## 2. Replay guarantee registry completeness (Section D — E1-RQ-3)

All four guarantees (NONE/SUMMARY/HISTORICAL/AUTHORITATIVE) are declared, and every family declares a guarantee **plus a satisfaction mechanism** (`Persisted` / `Aggregate` / `Derivation`):

| Family | Guarantee | Mechanism | Retention basis |
|---|---|---|---|
| F-1 Usage | SUMMARY | Aggregate | RET-2 default |
| F-2 Interpretation | HISTORICAL | **Derivation** | RET-2 carriage, replayed from FA-UNDERSTANDING-EVENT (WS-E-RT-D2 §2 standing case) |
| F-3 Lifecycle | AUTHORITATIVE | Persisted | RET-4 records; RET-3 typed failures replay alongside |
| F-4 Review | AUTHORITATIVE | Persisted | RET-4 candidates; RET-2 observational de-duplications |
| F-5 Runtime | HISTORICAL | Persisted | RET-3 dispatch ledger; RET-1 traces carry no replay obligation |
| F-6 Governance | AUTHORITATIVE | Persisted | RET-4 records; RET-2 act telemetry |
| F-7 Discovery | SUMMARY | Aggregate | RET-2 default |
| F-8 Replay | HISTORICAL | Persisted | RET-3 outcomes/audit; RET-1 transient requests |

Key correctness properties verified in code and test:

1. **AUTHORITATIVE cannot be stood in for:** `GuaranteeCapable` requires RET-4 **and** `Persisted` for AUTHORITATIVE — neither aggregation nor derivation substitutes (RT-4 strict-superset clarification, ADOPTION-01 §5). RAT-E1-D4 exercises a governed family under this rule.
2. **Derivation is bounded:** `GuaranteeCapable` accepts Derivation for SUMMARY and HISTORICAL only. RAT-E1-D2 (historical-by-derivation, F-2) proves the lossless-projection route validates; RAT-E1-D3 (aggregate-only, F-1) proves SUMMARY-by-aggregate validates.
3. **Two-part guarantees bind the explicit retention:** F-4, F-5 and F-6 declare both a family `Replay` guarantee and an explicit `ReplayRetention` (the retention class bearing the guarantee, distinct from per-outcome overrides). `EffectiveReplayRetention` raises `ReplayRetention` to the durable floor, so a guarantee-bearing retention class can never itself be dragged below its floor by an outcome override. This was reviewed as the resolution of the dual-guarantee ambiguity recorded in E1-R-D1 §2.
4. **Guarantee declaration is typed:** `ParseReplayGuarantee` / `ParseSatisfactionMechanism` refuse unknown values as ET-1 under AC-E1-3 (RAT-E1-G4 proves the refusal path).

## 3. RL-1 and RL-2 enforceability (E1-RQ-5)

Both rules are executable, not declarative:

- **RL-2 (Replay Guarantee Floor Constraint):** enforced at **three** points.
  1. *Family declaration:* `Registry.Register` runs `CheckFloor(fam.Replay, effective replay retention, fam.Satisfaction)` — a family cannot adopt a guarantee its retention/mechanism cannot honour (RAT-E1-G4).
  2. *Handler registration:* a durable contract's `ReplayRequirement` must rank at or above every served family's guarantee (`validateContractRegistration`, ET-1 rule RL-2) — RAT-E1-F2 proves the undershoot refusal fires with the RL-2 rule named in the error.
  3. *Deployment dimension:* `RetentionPolicy.Validate` (WS-E-2) will re-run `CheckFloor` against deployment-declared retention per family, so the floor survives the doctrine/deployment split (RETENTION-DISPOSITION-01 §8). Present at WS-E-1 as design, active from WS-E-2 — see E1-R-D6 condition tracking.
- **RL-1 (Durable Witness Rule):** `RL1MinimumIdentifiers = [SignalID, EventID, Subjects, Source]` and any `DurableOutcomes` contract whose `LineageFields` omit a minimum identifier is refused at registration (ET-1 rule RL-1) — RAT-E1-F3 proves the refusal fires. Lineage never depends on preservation of transient signal instances: the identifiers, not the envelopes, are what durable artefacts must embed.

## 4. Does the architecture prevent replay undershoot and lineage loss? (E1-RQ-6 — retention/replay dimension)

- **Replay undershoot:** prevented structurally at family and handler registration (above); the floor check is a pure function (`CheckFloor` → `GuaranteeCapable`) with no deployment escape hatch. An undershoot is a Conformance Failure (ET-1, rule RL-2), never a choice.
- **Lineage loss:** prevented at registration for durable producers (RL-1 superset check). Runtime-side enforcement (every durable *outcome* embedding the identifiers) is the WS-E-2 D3/D5 commissioning scope and is tracked, not assumed.
- **Silent outcomes:** the explicit-failure refusal (RAT-E1-F5) is the same no-silent-path guarantee applied to retention/replay: every terminal disposition is a classifiable, recordable outcome with a declared replay class.

## 5. Findings

| # | Classification | Finding | Disposition |
|---|---|---|---|
| C-1 | DISCLOSED ACCEPTABLE DIFFERENCE | Per-outcome retention overrides sit *below* family defaults (F-3 RET-3 failures, F-4 RET-2 observations, F-6 RET-2 telemetry, F-8 RET-1 requests); an earlier draft RET-FLOOR downward check was removed during implementation | Legal per the adopted matrices and WS-E-1-D6 §9; durable floor (RL-1) + explicit `ReplayRetention` are the binding constraints. Reconciled — no action |
| C-2 | DISCLOSED ACCEPTABLE DIFFERENCE | Deployment-side retention policy enforcement (`RetentionPolicy.Validate`, RL-2 at the deployment dimension) is designed and specified at WS-E-1 but becomes executable at WS-E-2 D5 | Correct sequencing per the commission boundary (WS-E-1 = contracts, WS-E-2 = enforcement); carried into WS-E-2 acceptance (AC-E2-5/AC-E2-9) |

**Sections C/D verdict:** retention and replay declarations are complete, unambiguous, and both floor rules are genuinely enforceable at the contract layer; no RETENTION DEFECT or REPLAY DEFECT found.

*End of E1-R-D3.*
