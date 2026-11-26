# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/session-log.md`

Status: ACTIVE
Tranche: RA-CORE:1
Megatranche/Branch: REGISTRY-ARCHITECTURE
Formal name: Registry Core
Opened: 2026-11-25
Authority grants:
  A1 pause lifts: none required — no standing pause names RA-CORE:1 or
    tranche-opening; the B1–B9 family carries forward as standing
    constraints (not pauses against this tranche) and is restated under
    Standing Pauses Carried Forward below.
  A2 opening authorisation: verbatim, RA-1-COMMISSION-01 —
    "The Authority commissions:
    ```text
    RA-CORE:1
    Registry Core
    ```
    the first tranche of REGISTRY-ARCHITECTURE." and
    "**TRANCHE STATUS:** APPROVED TO OPEN / **PROGRAMME STATUS:** ACTIVE"
    (`programme-history/AUTHORITY-RA-1-COMMISSION-01.md` §1, closing
    status block); confirmed by the Phase 3A response — "The tranche may
    proceed to activation." and "Proceed with: Phase 4 … Phase 8 and
    complete the opening transition for RA-CORE:1"
    (`programme-history/AUTHORITY-RA-CORE-1-PHASE-3A-CONFIRMATION.md` §5,
    Direction).
  A3 precondition decisions: none required — the Phase 2.5 queue was
    empty; every entry precondition is MET with evidence (see table
    below).
DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-CORE-1
Charter provenance: TIER-2 (documentary substitute — RA-1-COMMISSION-01
  §2 Mission, §3 Scope, §6 Architecture Questions, §8 Deliverables,
  §9 Corpus Review Requirements, §10 Non-Goals, §11 Acceptance Criteria;
  programme-charter.md §7/§9; no predecessor tranche exists to leave a
  TIER-1 successor charter)
Predecessor: None — first tranche of REGISTRY-ARCHITECTURE; the
  programme itself opened 2026-11-25 (AD-REGISTRY-ARCHITECTURE-OPEN-01)
  and no tranche has previously opened or closed
  (`.fugue/state/REGISTRY-ARCHITECTURE/tranche-map.md` §Prior Tranche).
Location (programme records): .fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/
Results location: tests/results/REGISTRY-ARCHITECTURE/RA-CORE-1/

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| P-1 | Fugue initialised and startup state present and current | MET | `.fugue/state/REGISTRY-ARCHITECTURE/startup-report.md` (2026-11-25, same day); `.fugue/fugue-config.yaml` present |
| P-2 | Inter-tranche state evidenced | MET | startup-report.md §Current Tranche; tranche-map.md §Prior Tranche ("None — the programme opened 2026-11-25 and no tranche has opened or closed") |
| P-3 | No active tranche exists | MET | Phase 1 listing of `.fugue/state/REGISTRY-ARCHITECTURE/` — no `active-tranche.md` present prior to this opening |
| P-4 | No live dormancy marker (FM-M5) | MET | No `programme-dormancy.md` in the programme state domain (startup-report.md §Evidence Sources item 1) |
| P-5 | Predecessor closure evidence | MET (N/A — first tranche; no predecessor exists) | tranche-map.md §Prior Tranche; programme-charter.md §1 "State: OPEN · INTER-TRANCHE (no tranche opened)" |
| P-6 | Opening authority (A2) recorded | MET | `programme-history/AUTHORITY-RA-1-COMMISSION-01.md` §1 + closing status block (APPROVED TO OPEN / PROGRAMME ACTIVE); Phase 3A confirmation §5 (activation direction) |
| P-7 | Charter provenance consumable | MET | TIER-2 documentary substitute consumed: commission §2/§3/§6/§8/§9/§10/§11 + programme-charter.md §7/§9; mandate, scope, non-goals, preconditions (AC-1..AC-7 as exit expectations), deliverables all present |
| P-8 | Programme governance artefacts consumed and validated; mandate consistent with programme purpose | MET | programme-charter.md §3/§7; programme-completion-model.md CC-1/CC-2; programme-map.md §Expected Tranches — RA-CORE:1 scope refines programme intent, contradicts nothing |
| P-9 | Tranche identity exists within programme topology | MET | programme-map.md §Expected Tranches row RA-CORE:1; tranche-map.md §Topology row RA-CORE:1 |
| P-10 | Inherited programme obligations dispositioned | MET | programme-debt-register.md §2 ("None recorded"); A6 — FCQR concerns are not inherited debt (§1 verbatim) |
| P-11 | Standing pauses check (Phase 2.6) | MET | No standing pause names RA-CORE:1 or tranche-opening. B1–B9 family carries as constraints (programme-debt-register.md §4); B1 (ADR-RX-01 no-implementation pause) is consistent with tranche non-goals and remains in force unlifted |
| P-12 | Target programme-record locations empty | MET | `.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/` did not exist prior to Phase 6; `tests/results/REGISTRY-ARCHITECTURE/RA-CORE-1/` did not exist prior to Phase 7 — no overwrite conflict |

## Standing Pauses Carried Forward

- None lifted under A1 (none required). The following standing constraints
  carry forward in force, none naming RA-CORE:1 (source:
  `programme-debt-register.md` §4; underlying register
  `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §B; FCQR
  Stream E §B-1..9):
  - B1 — ADR-RX-01 standing pause: no implementation; lift is its own
    authority act. Consistent with tranche non-goals.
  - B3 — O-R10 consensus-before-arbitration (binds any arbitration wiring
    in contract design).
  - B5 — XM8 freeze discipline (authoritative digest `c9561e06…93`).
  - B6 — HITL-3 reference corpus sentinels.
  - B7 — Protected areas: `docs/adr/`, `docs/design/`, `docs/architecture/`
    approval-gated; `archive/` always protected.
  - B8 — Thirteen ECOS-F standing pauses carried unlifted; Lattice DF-B/DF-C
    uncommissioned (ADR-0142 AD-05) — relevant to the SAC-4 review.
  - B9 — AP-6 additive baseline discipline; historical records never edited.
  - B2, B4 — recorded in force and adjacent (runtime activation,
    provider-claim content).
- FCQR concerns are not inherited debt; disposition authority remains with
  FCQR and successor authorities (A6 — `programme-debt-register.md` §1).

## Authority Context (FM-M3 — informational)

Captured at Phase 3A (RA-CORE-1 Phase 3A Confirmation, filed verbatim at
`programme-history/AUTHORITY-RA-CORE-1-PHASE-3A-CONFIRMATION.md`). Context
only — creates no scope, alters no authority; non-authoritative unless
later converted through normal governance processes:

- ACX-1: The Registry is not primarily a storage system. Focus first on
  Meaning, Identity, Authority, Relationships, Evidence; the architecture
  question is "What information model exists?", not "How is the
  information stored?"
- ACX-2: Families are expected to become first-class concepts. Do not
  assume Type = highest-level classification without analysis.
- ACX-3: The Logical Registry Surface is the architectural unit — the
  tranche defines The Registry, not a RegistryHub.
- ACX-4: Registry Objects are expected to outlive implementations; favour
  concepts valid independent of Python, Go, Chorais, Lattice.
- ACX-5: Authority, Evidence, Lineage are candidate core architectural
  concepts — not automatically implementation metadata.
- Anti-patterns as risks: AP-1 (reconstructing RegistryHub instead of
  discovering Registry Architecture); AP-2 (confusing implementation
  behaviour with architecture); AP-3 (treating the current Python
  structure as normative); AP-4 (prematurely designing federation,
  replication, or implementation concerns).

## Transition Confidence

Score: 50 (MEDIUM)
Reason: per the tranche-opening confidence signals — all entry
preconditions MET with evidence (+15); verbatim authority grants complete
(A2 + Phase 3A activation direction; A1/A3 none required) (+10); consistent
lineage — commission ↔ programme charter ↔ tranche map ↔ registry agree on
identity and topology (+10); startup state agrees with repository signals
(+10); TIER-2 provenance (+5). No predecessor-closure signal applies (first
tranche). No negative signals fired. Assumptions recorded: TIER-2-vs-TIER-3
classification of the commission as documentary substitute; directory form
`RA-CORE-1` (colon-free, filesystem-safe, DEMO-AL precedent); B-family
applicability determined per item at execution. The score is decoupled from
lawfulness — the opening proceeded on complete grants and a fully MET
precondition table, not on the score.

## Reconciliation Status

Reconciliation: 2026-11-25 — COMPLETE (report:
`.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/reconciliation-report.md`
§§1–14; working-state staging mirror:
`.fugue/state/REGISTRY-ARCHITECTURE/tranche-reconcile-report.md`)

Dispositions: 12 RECORDED / 0 PARTIAL-RECORDED / 0 UNRECORDED /
0 UNDECLARED / 15 DEFERRED (all routed to evidence-backed destinations;
0 UNKNOWN). Open decisions: none blocking (OC-1..OC-10 NON-BLOCKING per
AD-RA-CORE-1-REVIEW-01 §4). Capability assessment: NOT mandatory
(artefact-creation tranche). Confidence: 45 (MODERATE) — decoupled from
closure authority, which is separately recorded
(AD-RA-CORE-1-REVIEW-01 §7: RA-CORE:1 COMPLETE; closure approved upon
transition execution).

*End of active tranche state.*
