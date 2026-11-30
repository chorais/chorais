# ECOS-F:9:4 — Execution Record

> Work unit: ECOS-F:9:4 — RE-EVALUATE Engine Realisation (engine
> implementation commission). Commission:
> AUTHORITY-ECOS-F-9-4-COMMISSION-01 (EFFECTUAL UPON ISSUE, received
> verbatim 2026-11-27, filed unmodified in this directory). Executor:
> Fugue agent · Date: 2026-11-27. Realisation work unit — the first
> code-writing work unit of ECOS-F:9; realises S-1 only (S-2/S-3
> lifecycle machinery belongs to :9:5).

## 1. Commission execution

Executed inside the ratified perimeter (S-1..S-4, BX-9-1..BX-9-9,
SR-1..SR-7, M7-1..M7-10) consuming without modification:
AUTHORITY-ECOS-F-9-2-REVIEW-01 (REQ-9-01..10, RI-1..RI-6, A-1..A-7,
RO-1..RO-5, PO-1..PO-10, LC-1..LC-6, NSR-1..NSR-7),
AUTHORITY-ECOS-F-9-3-REVIEW-01 (lifecycle/integration/certification/
evidence estates; EV-9-B/X/C/V), AUTHORITY-M-7-DEFINITION-01,
AUTHORITY-RC-9-0-1-DISPOSITION-01, and the accepted ECOS-F:8 estate
(B-1..B-5, CR-5/PR-1..PR-6, Layer-B trust, RP-1..RP-6/FM-1..FM-5,
M6-9, CP4-C1..C8, no CP-5). The engine realises REQ-9-01..REQ-9-10
including REQ-9-05 (Zero Grant Paths), REQ-9-04 (Governance Routing)
and REQ-9-08 (Pinned Replay) as executable capability with
determinism, replayability, traceability, governance safety and
fail-closed behaviour demonstrated at executable grade (D-7/D-8). No
settled boundary, ownership or governance determination was reopened.

## 2. Deliverables filed

| Deliverable | File | Content |
|---|---|---|
| D-1 | `ECOS-F-9-4-d1-engine-implementation.md` | Package layout; Engine surface; 4-stage evaluation pipeline (trust gate → grade-2 admissibility → derivation → construction/admission); REQ-9-01..10 realisation table; zero-grant posture; finding F-9-4-D1-1 |
| D-2 | `ECOS-F-9-4-d2-request-model.md` | Request/Reference surface; `gen.Reeval` field table; deterministic identity (sha256 request fingerprint); Trigger Origin wire-form decision; provenance context; finding F-9-4-D2-1 |
| D-3 | `ECOS-F-9-4-d3-input-admissibility.md` | Closed typed target set; two-grade admissibility; RI-4/RI-5 fail-closed; admission-never-resolves A-1 posture; vocabulary posture; T-DARK-1 anchors; finding F-9-4-D3-1 |
| D-4 | `ECOS-F-9-4-d4-outcome-realisation.md` | Closed outcome space table; RO-2-as-record-carriage decision; E1/E2/E3 rules; PO-1..10; finding F-9-4-D4-1 |
| D-5 | `ECOS-F-9-4-d5-governance-routing.md` | Data-only routing payload (`destination`/`executed`/`grants`/`executes`); per-outcome routing content table; zero-grant structural guarantees; finding F-9-4-D5-1 |
| D-6 | `ECOS-F-9-4-d6-replay-integration.md` | Fully pinned replay context (nil-resolver valid per VL-9 disposition); P-1..P-4 phases; boundary postures; T-DARK-2/T-INT-5 anchors; finding F-9-4-D6-1 |
| D-7 | `ECOS-F-9-4-d7-engine-verification-package.md` | T-GOLD-1..3, T-DARK-1..5, T-INT-1..5 corpus tables with per-test results; execution evidence `ok 0.316s`; regression posture; finding F-9-4-D7-1 |
| D-8 | `ECOS-F-9-4-d8-validation-report.md` | CLI transcript (byte-reproducible); behaviour table; outcome coverage; SR-1..SR-7 compliance table; M-7 posture at :9:4 grade (M7-8/M7-10 await :9:5/:9:V-01); finding F-9-4-D8-1 |
| CR-9 | `ECOS-F-9-4-cr9-delta-register.md` | Realisation deltas ΔR-1..ΔR-16 classified (family/register class, generated surface, fixtures, corpus constants, package/CLI, wire-form and token decisions, scan vocabularies, admissibility partition, digest pins, additive accessors, ET-1 posture); namespace registration recommendation flagged for Authority |

All deliverables are REALISATION CANDIDATE / RECOMMENDATION grade —
PROPOSED, not ratified, binding nothing until Authority review.

## 3. Acceptance criteria self-assessment

| AC | Criterion | Status |
|---|---|---|
| AC-9-4-1 | REQ-9-01..REQ-9-10 implemented | **PASS** (D-1 realisation table; all ten realised in `internal/reeval`) |
| AC-9-4-2 | RI-1..RI-6 implemented | **PASS** (D-3: closed typed target set RI-1/2/3/6 registered; RI-4/RI-5 unrepresentable → typed fail-closed, documented honest realisation) |
| AC-9-4-3 | RO-1..RO-5 implemented | **PASS** (D-4: closed outcome space enforced at admission; E1→RO-1, E2→RO-4, E3→RO-3, grade-1→RO-5; RO-2 as record carriage) |
| AC-9-4-4 | PO-1..PO-10 prohibited | **PASS** (D-4/D-5: structural zero-grant posture; routing data-only; T-GOLD-3) |
| AC-9-4-5 | REQ-9-05 demonstrably enforced | **PASS** (T-GOLD-3 governance-safety corpus: zero direct grant/reconsideration/authority-mutation paths; routing `grants:false executes:false executed:false`) |
| AC-9-4-6 | REQ-9-08 demonstrably enforced | **PASS** (D-6: fully pinned replay context incl. nil-resolver pinned; CLI `carried == recomputed, match=true`) |
| AC-9-4-7 | All Golden tests pass | **PASS** (T-GOLD-1..3 in `reeval_test.go`) |
| AC-9-4-8 | All Dark tests pass | **PASS** (T-DARK-1..5 incl. 10-subtest invalid-input corpus) |
| AC-9-4-9 | All Integration tests pass | **PASS** (T-INT-1..5) |
| AC-9-4-10 | Determinism demonstrated | **PASS** (T-GOLD-2 byte-identical outcomes; CLI transcript md5-stable across runs) |
| AC-9-4-11 | No direct grant path exists | **PASS** (structural: the engine emits routing data only; no grant/execution/mutation path of any kind) |
| AC-9-4-12 | No reconsideration path exists | **PASS** (reconsideration remains exclusively a governance act — :9:2 review AD-8; routing never enacts) |
| AC-9-4-13 | No trust persistence exists | **PASS** (T-DARK-3: trust caching/persistence/propagation/scheduler-driven attempts all fail FF-8; nothing persisted) |
| AC-9-4-14 | No BX-9 violation exists | **PASS** (CR-9 ΔR-1..16 aggregate: no lifecycle machinery, no distributed execution machinery, no scheduling/stimulus/projection implementation — those are :9:5 scope) |
| AC-9-4-15 | No SR violation exists | **PASS** (D-8 SR-1..SR-7 compliance table; NSR-1..7 conformance; zero conflicts) |
| AC-9-4-16 | Implementation is executable through automated tests | **PASS** (`go test ./internal/reeval/` → `ok` 15/15) |
| AC-9-4-17 | Implementation is buildable in the certified repository | **PASS** (`go build ./...` PASS; `go vet ./...` PASS) |
| AC-9-4-18 | No doctrine changes required | **PASS** (zero doctrine/ADR/D-CON/BX-9/SR/M-7/SI-1 deltas; Register stays Revision 14 additive in-14) |

## 4. Success conditions self-assessment

| SC | Condition | Status |
|---|---|---|
| SC-1 | A functioning RE-EVALUATE engine exists | **MET** (`internal/reeval` Engine; live CLI transcript `REEVAL: PASS`) |
| SC-2 | The engine satisfies REQ-9-01..REQ-9-10 | **MET** (D-1; AC-9-4-1) |
| SC-3 | The engine demonstrates deterministic behaviour | **MET** (T-GOLD-2; CLI md5 stability) |
| SC-4 | The engine preserves all ratified boundaries | **MET** (AC-9-4-11..15; CR-9 register; zero BX-9/SR conflicts) |
| SC-5 | The tranche may proceed to :9:5 | **MET** (S-1 realisation complete; S-2/S-3 machinery remains :9:5 scope) |

## 5. Non-objectives compliance (commission Explicit Non-Objectives)

All honoured: no lifecycle machinery implemented (S-2/S-3 untouched —
the engine consumes the certified estate directly; no scheduler,
stimulus engine, projection engine or lifecycle-state machinery
exists); `ecos/reeval` NOT registered (remains PROPOSED — a
registration recommendation is included in the CR-9 register per
commission §5; approval remains an Authority act); M-7 and M7-1..10
unmodified; BX-9-1..9 unmodified; SR-1..SR-7 unmodified; no CP-5
created; no paused capability opened (thirteen pauses UNLIFTED); no
distributed execution machinery; SI-1 unmodified. The only substrate
deltas are the CR-9-classified additive set (new family/class at Rev
14 in-14, generated artefacts, fixtures, corpus-constant test
maintenance, additive Enumerate accessors).

## 6. New identifier families

DEF-A-1-EXISTENCE, DEF-A-7-PAUSE (grade-1 deficiency codes); grade-1 /
grade-2 admissibility taxonomy; F-9-4-D1-1..F-9-4-D8-1 (per-deliverable
findings); ΔR-1..ΔR-16 (CR-9 register, consuming the :8:9 values —
none invented). T-GOLD/T-DARK/T-INT identifiers are commission-specified
(commission §6). EV-9-B-1..B-3, EV-9-X-4, EV-9-C-2 are the :9:3-ratified
evidence classes used as-is (EV-9-V validation evidence remains
:9:V-01 scope). All verified distinct from existing corpus families.

## 7. Repository truth

lattice: `go build ./...` PASS; `go vet ./...` PASS;
`go test ./internal/reeval/` → `ok` (15/15 tests, 0.316s); neighbour
packages `./internal/understanding/... ./internal/assertion/...` PASS;
`go run ./cmd/registergen -verify` → **REGENERATION GATE: PASS (empty
diff)** — Register stays **Revision 14**, additive in-14 (ECOS-REEVAL
added as the 45th class in-14); the demonstration CLI transcript is
byte-reproducible; no ADR, D-CON, certification-floor or Registry
Architecture change. All deltas CR-9-classified (ΔR-1..ΔR-16).

## 8. Programme state after execution

ECOS-F:9 OPEN · ACTIVE-TRANCHE; :9:0..:9:3 COMPLETE · ACCEPTED; :9:4
EXECUTED — AWAITING AUTHORITY REVIEW; **M-7 remains unachieved**
(governing open obligation; at :9:4 grade M7-1..M7-7 and M7-9 are
demonstrated at engine grade, M7-8 awaits :9:5 lifecycle machinery,
M7-10 awaits :9:V-01 independent validation); thirteen standing pauses
UNLIFTED. Next eligible Authority action:
AUTHORITY-ECOS-F-9-4-REVIEW-01 consideration; then possible
AUTHORITY-ECOS-F-9-5-COMMISSION-01 (PROPOSED — NOT OPENED).

*End of execution record.*
