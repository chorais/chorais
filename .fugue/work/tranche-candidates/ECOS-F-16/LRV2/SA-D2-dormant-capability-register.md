# SA-D2 — Dormant Capability Register (SR-3)

**Programme:** ECOS-F:16 (Tranche-16) · **Workstream:** T16-W2 (LRV2)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 §4 (SR-3: Implemented · Rarely Executed)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10 · lattice HEAD `559619a` · G-11/G-12 preserved

---

## 1. Register

Ten capabilities classify **SR-3 Dormant**: implemented in the platform of record (or retained as first-class harness surfaces), rarely executed, with no disqualifying evidence-of-absence across ALL corpora — earlier tranches exercised several of them, which is precisely why none is classified SR-4.

| # | Capability | Implementation of record | Last exercised | Operational-corpus footprint | Dormancy character |
|---|---|---|---|---|---|
| D1 | **Absence Preservation** | `internal/absence` (harness-isolated: `cmd/absencecheck`) | Tranche-15 LLM-DARK-D2 (absence-preservation, 6,963 corpus hits) | **0 `fa-absence*` records anywhere in OUV-1..6 estates** (verified); the 90 "absence" OUV hits are prompt-capture text only | Implemented and dark-validated; never carried into operational estate records |
| D2 | **Certify / Conformance** | `internal/certify` (zero external importers) | Earlier-tranche conformance exercises | 0 OUV hits (QF "certify" occurrences are a "discovery outcome" table caption — verified) | Package exists but is not wired into any operational path |
| D3 | **Lifecycle Services** | `internal/lifecycle` (`cmd/lifecycle`); `internal/reeval` partially active | cmd/lifecycle: not in operational corpora; reeval: OUV-6 (active) | Lifecycle command surface dormant; reeval exception recorded (SA-D1 S5) | Command surface dormant while its trigger half is operationally alive |
| D4 | **Topology** | `internal/topology` (imported by cmd/lattice + addressing) | Tranche-15 documentation (20 doc hits) | **0 operational evidence** in any OUV estate | Import-path active but behaviour never observed operationally |
| D5 | **Stimulus Behaviour Nominations** | `internal/stimulus` (via understandingevent → formation chain) | WS-B-4 ia06 conformance | Thin: 1–6 per OUV run | Conformance-proven, operationally shallow |
| D6 | **Operator Surfaces** | `internal/operator` (cmd/lattice only) | 16 OUV files | Thin footprint | Present but minimal operational depth |
| D7 | **Behaviourgen** | `internal/behaviourgen` (zero importers) | Tranche-14 tooling logs | None | Generator tooling, not runtime behaviour |
| D8 | **`platform` package** | `internal/platform` (zero importers) | Not traced in operational corpora | None | Zero-importer package |
| D9 | **`record` package** | `internal/record` (zero importers) | Not traced in operational corpora | None | Zero-importer package |
| D10 | **`contract` package** | `internal/contract` (zero importers) | Not traced in operational corpora | None | Zero-importer package |

## 2. Why None of These Is SR-4 (Inert)

SR-4 requires "implemented · no observable effect" — a claim of inertness. The audit standard applied here is the inverse of the SR-1 standard: without an evidence sweep across **all** corpora (Tranche-12/13/14 estates are NOT under `tests/results/ECOS/ECOS-F/` — only Tranche-14/15/16 are), absence of operational evidence cannot be converted into a claim of no effect. D1, D2, D3, D4, D7, D8, D9, D10 were all exercised or at least present in earlier tranches; therefore they are Dormant, not Inert. **No capability is classified SR-4 in this audit** (see SA-D3 §3 for the full reasoning).

## 3. Key Asymmetry Worth Recording (D1)

The collections/absence asymmetry is the sharpest dormancy finding: both are behaviour-class record families with implemented semantics, but OUV-1 Phase B carries `FA-COLLECTION/fa-collection-001.yaml` (verified: Membership Rules Manual, Lifecycle Draft, ADR-0125 refusal semantics exercised via the unknown-field arm) while **no operational corpus contains a single `fa-absence` record**. Absence preservation remains a Tranche-15 dark-corpus capability. This is a Lens-pattern candidate: structure present, operational influence unexercised.

## 4. Disposition Request

Each register row carries an **exercise-or-document** recommendation (SA-D5 R1..R6): either a targeted operational arm is added to a future OUV-class corpus, or the capability is explicitly documented as harness/tooling-scoped in the implementation register so future audits do not re-derive this classification. The choice between the two is an Authority disposition, not an executor act.
