# E1-R-D1 — Signal Family Contract Review (Section A)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §5, deliverable D1 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-1 Signal Family Contracts
- **Scope:** Section A — Signal Family Registry (WS-E-1-D1) · Review questions E1-RQ-1, E1-RQ-3 (family completeness)
- **Ground truth:** `lattice/internal/stimulus/family/family.go` (`adoptedFamilies`, `Registry`, `AdoptedRegistry`), `family_test.go` (RAT-E1-G1..G4)

---

## 1. Completeness determination (E1-RQ-1)

Every adopted family carries a **complete contract**: identity (ID/Name/Purpose/Scope/Ownership), Outcome Space Declaration (Permitted/Required/Prohibited + RequirementNote), Retention declaration (default + per-outcome overrides), Replay declaration (guarantee + replay-bearing retention + satisfaction mechanism + standing detail), signal-type routing, and disclosures. Verified structurally by `validateFamily` and by test (RAT-E1-G1..G4).

| Family | Identity | Outcome space | Retention | Replay | Types/routing | Complete |
|---|---|---|---|---|---|---|
| F-1 Usage | ✓ | ✓ closed | ✓ RET-2 | ✓ SUMMARY/Aggregate | ✓ 2 types | **YES** |
| F-2 Interpretation | ✓ | ✓ closed | ✓ RET-2 | ✓ HISTORICAL/**Derivation** | ✓ 5 types (3 reused) | **YES** |
| F-3 Lifecycle | ✓ | ✓ closed (SCR-9-2) | ✓ RET-4/RET-3 | ✓ AUTHORITATIVE/Persisted | ✗ disclosed (untyped) | **YES (with disclosure)** |
| F-4 Review | ✓ | ✓ closed | ✓ RET-4/RET-2 | ✓ AUTHORITATIVE/Persisted | ✓ 7 types | **YES** |
| F-5 Runtime | ✓ | ✓ closed | ✓ RET-3/RET-1 | ✓ HISTORICAL/Persisted | ✓ 3 types | **YES** |
| F-6 Governance | ✓ | ✓ closed | ✓ RET-4/RET-2 | ✓ AUTHORITATIVE/Persisted | ✓ 2 types | **YES** |
| F-7 Discovery | ✓ | ✓ closed | ✓ RET-2 | ✓ SUMMARY/Aggregate | ✓ 2 types | **YES** |
| F-8 Replay | ✓ | ✓ closed | ✓ RET-3/RET-1 | ✓ HISTORICAL/Persisted | ✓ 4 types (2 reused) | **YES** |

Existing Stimulus Surface constants are reused verbatim (`SignalUnderstanding*` → F-2; `SignalReplay*` → F-8); no spelling collisions with WS-B-4 (RAT-E1-G1 routing tests).

## 2. Ambiguity determination (E1-RQ-3, with D2/D3/D4 cross-reference)

Each family declares Retention Class, Replay Guarantee **and** Satisfaction Mechanism as first-class fields (`DefaultRetention`/`RetentionByOutcome`, `Replay`/`ReplayRetention`, `Satisfaction`) — the three independent dimensions of RETENTION-DISPOSITION-01 §4. No family leaves any dimension undeclared; `validateFamily` raises architecture defects for missing/unknown declarations (proven by RAT-E1-F2's family-level refusal path).

**Ambiguities examined and resolved:**

1. **F-3 "AUTHORITATIVE / HISTORICAL"** (WS-E-SR-D1 §6 records two guarantees). Resolved: the family floor is AUTHORITATIVE (records, RET-4, Persisted); typed failures persist RET-3 and replay alongside the records they reference (`ReplayDetail`). Unambiguous as encoded.
2. **F-5 "NONE / HISTORICAL"**. Resolved: the guarantee binds the declared `ReplayRetention` (RET-3 ledger); Observational traces are RET-1 with no replay obligation. The two-part adopted declaration is preserved exactly, with the binding class made explicit.
3. **F-6 "SUMMARY / AUTHORITATIVE"**. Resolved identically: records RET-4 AUTHORITATIVE; act telemetry RET-2 replays by aggregate.
4. **Per-outcome retention below family default** (F-3, F-5, F-8). Resolved: overrides never fall below the outcome's durable floor (RL-1); the replay guarantee binds the explicitly declared `ReplayRetention`, never the overrides. No adopted artefact contradicted.

## 3. Registration integrity

- Adopted set registers cleanly in doctrine order F-1..F-8 (RAT-E1-G1).
- Duplicate family IDs refused (ET-1, WS-E-1-D1).
- Signal-type routing conflicts refused (ET-1, WS-E-1-D1) — one type, one family.
- Structurally invalid families refused with rule-named ET-1s (CLOSURE defect proven firing).

## 4. Findings

| # | Classification | Finding | Disposition |
|---|---|---|---|
| A-1 | DISCLOSED ACCEPTABLE DIFFERENCE | F-3 declares no code-level signal type labels (ST-9 machinery is SIF-9-1..6-typed); contracts declared without type routing per commission §2 (contracts only) | Declared in `Family.Disclosures`; family fully served by contract-only fixtures (WS-E-1-D5 §2). Tracked; routing realised when ST-9 signal emission is commissioned |
| A-2 | DISCLOSED ACCEPTABLE DIFFERENCE | F-7 is contracted ahead of emission (F12-FC2 deferral) | Declared in `Family.Disclosures` |
| A-3 | DISCLOSED ACCEPTABLE DIFFERENCE | F-1 evidence materialisations (RET-3) are retained by the emitting evidence contract, outside the family declaration | Recorded in `ReplayDetail`; no code invalidated |

**Section A verdict:** every family has a complete contract; no CONTRACT DEFECT found; disclosures are declared, not silent.

*End of E1-R-D1.*
