# Tranche DECOR — ECOS-CORE

> Working-state staging copy. Authoritative copy promoted to:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-CORE/DECOR.md`

Status: ACTIVE (staged)
DECOR anchor: DECOR-ECOS.5 (ECOS-CORE Tranche Activation) — activated 2026-11-04 by user commission directive "Proceed with ECOS-CORE Plugin Foundation Implementation."
Charter provenance: TIER-3 (user commission; promoted opening record = charter-of-record)

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| CORE-R1 | ADRs binding as written | ADR-0101…ADR-0106 are implemented exactly as written. The programme may design implementation details; it may not redesign the architecture. Changes to any ratified foundation remain authority acts expressed in dedicated ADRs (inherited ECOS-C posture). |
| CORE-R2 | Per-ADR evidence-gated status model | Each ADR carries exactly one status: NOT STARTED → IMPLEMENTING → IMPLEMENTED → VALIDATED → ACCEPTED FOR OPERATIONAL USE. Progression requires recorded evidence; progression by assertion is prohibited. (Commission Addendum A, converted to ruling at activation.) |
| CORE-R3 | Mandatory ADR Validation Matrix | For every ADR, all four test categories — Unit, Integration, Golden, Dark — are Required. No ADR reaches VALIDATED without complete coverage. (Commission Addendum B, converted to ruling at activation.) |
| CORE-R4 | ADR Compliance Register | An ADR Compliance Register shall be maintained tracking, per ADR: Implemented By, test coverage per category, acceptance result, status. (Commission Addendum A, converted to ruling at activation.) |
| CORE-R5 | Per-ADR acceptance criteria | Acceptance criteria for each ADR are defined independently of implementation tasks — describing what success looks like, how it is measured, and how it is demonstrated — never merely what code was written. (Commission Addendum C, converted to ruling at activation.) |
| CORE-R6 | Non-goals binding | The commission's explicit non-goals bind this tranche: no ECOS-E capabilities, no business workflows, no ADR-0101…0106 redesign, no alternative plugin models, no alternative registry models. ECOS-CORE implements the foundation; ECOS-E consumes it. |
| CORE-R7 | Standing pauses carried | All inherited standing pauses remain in force unlifted (no A1 grant issued; none required). See Inherited Constraints and Standing Pauses. |

## Mandate and Scope

ECOS-CORE is a Programme Extension within ECOS (ECOS-ecosystem-expansion), inserted between ECOS-D (CLOSED) and ECOS-E (NOT OPENED). Its mandate: convert the ratified plugin-architecture corpus (ADR-0101…ADR-0106) from architectural design into executable platform infrastructure — a complete and operational plugin substrate with sufficient completeness, reliability and validation that future tranches (ECOS-E as first consumer) can safely build upon it.

By programme completion it must be possible to: register plugins, discover plugins, load plugins, resolve plugins, activate plugins, govern plugins, and test plugins — through executable code.

Deliverables (commission CORE-D1…CORE-D7):

- CORE-D1 Foundation Design Consolidation → Plugin Foundation Implementation Plan (open implementation questions, implementation dependencies, host assumptions, platform constraints)
- CORE-D2 Plugin Runtime — discovery, registration, resolution, activation, loading
- CORE-D3 Capability Registry — registration, discovery, resolution, metadata, introspection
- CORE-D4 Plugin Contracts — executable contract definitions for Plugin, Capability, Extension, Registry, Lifecycle
- CORE-D5 Governance Integration — governance hooks, audit surfaces, traceability records, resolution logging, capability provenance (per ADR direction; no governance redesign)
- CORE-D6 Validation Framework — unit / integration / dark / golden test frameworks with automated execution
- CORE-D7 Operational Validation — all suites executed; validation evidence, coverage assessment, acceptance assessment, platform readiness assessment

Work-item identity follows FM-M2 canonical form (`ECOS-CORE:<n>:<unit-id>`). Test results live under `tests/results/ECOS/ECOS-CORE/`.

## Programme Alignment

Supported Programme Outcomes (programme-completion-model §2, O1–O9; per programme-open-report §7)

- O4 — one ratified plugin architecture, first pass: the ratified-ADR component (left PARTIAL at ECOS-D closure pending the plugin-architecture ADR) is now carried forward: the six ADRs are ratified, and ECOS-CORE converts them into an operational implementation. ECOS-CORE completes the O4 trajectory into realised capability.
- O5 (enabling) — providers across four domain groups (ECOS-E…H): ECOS-CORE delivers the plugin substrate those tranches consume. ECOS-E remains the first consumer and is NOT OPENED by this tranche.
- O6 (enabling) — second-pass frozen plugin surface (ECOS-I): the foundation ECOS-CORE delivers is what ECOS-I re-pins.

Programme Acceptance Criteria Supported (AC1–AC7)

- AC1 capability demonstrated — executable plugin substrate, not merely compiled.
- AC3 governance integrated — CORE-D5 governance integration per ADR direction.
- AC4 discovery unified across ECOS-owned surfaces — implementation honours the inventory-before-extension binding (ADR-0104 §21 seven estate surfaces; ADR-0102 §13.3 five capability-enforcement surfaces + ADR-0068 disposition; ADR-0103 §12.5 compatibility markers; ADR-0106 §19C).
- AC7 honest boundaries maintained — truth-scale triage; per-ADR status never upgraded without evidence (CORE-R2).

Inherited Programme Obligations (from ECOS-D SUCCESSOR_INPUTS.md §1, dispositioned)

| Source row | Item | Disposition for ECOS-CORE |
|---|---|---|
| Rows 1–4, 7 | U-C×4 closures + gap registers (PG/DE/CA/FB/PB) routed to the plugin-architecture ADR | ADOPTED-BY-RATIFICATION — the designated successor vehicle materialised as ADR-0101…0106 (ratified 2026-10-27/28); the implementation surfaces those ADRs require are ECOS-CORE work. The ASSESSED estate was consumed as drafting material by the ADRs, exactly as recorded |
| Row 5 | P-4 `strip_injected_values` unification timing | DEFERRED — authority timing decision; recorded destinations (ECOS-I / successor ADR) unchanged; not ECOS-CORE scope |
| Row 6 | XM8 +1 drift | DEFERRED — programme-close owned; XM8 discipline in force; no tranche-level action |
| Row 8 | §E1 debt-register disposition note | DEFERRED — programme-record governance, authority-owned, carried |
| Row 9 | Plugin-architecture ADR drafting + ratification | ALREADY SATISFIED — ADR-0101…0106 ratified via AD-ADR-010X-RATIFICATION-01 (2026-10-27/28) |
| Row 10 | ECOS-E…I consumption of the plugin surface | DEFERRED — ECOS-E…H and ECOS-I open through their own fugue-tranche-open events; ECOS-CORE enables but does not open them |
| Row 11 | Carried obligations (§A5 suite-green; P-5/P-8 → DX Programme; P-6 → ECOS-E; inheritance_sanity.py RETIRE CANDIDATE; _diag_golden.py discretion) | DEFERRED — recorded destinations unchanged; never silently dropped |

Relevant Programme Constraints (programme-charter / programme-completion-model / programme-inputs)

- Foundation-not-policy: trust scoring, governance taxonomy, admission policy, grammar and operators land as pluggable surfaces, not foundation internals (ADR-0105 §4B/§21A; ADR-0106 OQ-1/OQ-2).
- ADR-GOV remains OPEN · DORMANT, consumed by reference only (registry row; FM-M5 CF-01).
- The delegated-provider substrate (`runtime/delegated_provider.py`, `cli/provider_transport.py`) is Implemented + Demonstrated, NOT Operational — inherited posture, never upgraded without recorded authority.
- Cognition protection absolute — the HITL3-M estate is evidence, pattern, precedent; never an ownership transfer target.

### Non-Goals

- Do not implement ECOS-E capabilities (no provider features: memory, knowledge, data/flow, identity/trust content).
- Do not implement business workflows.
- Do not revisit ADR-0101…ADR-0106 architecture (implement as written; implementation-design details permitted only).
- Do not create alternative plugin models or alternative registry models.
- Do not modify `docs/adr/` (approval-gated); do not modify ADR-GOV; do not open ECOS-E.
- Do not create FM-M6 concepts (Project Scope formalisation remains a future concern).

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| SUCCESSOR_INPUTS.md §1 rows 1–4, 7 | U-C×4 + PG/DE/CA/FB/PB registers → plugin-architecture ADR | Ratified ADR corpus → ECOS-CORE implementation surfaces | Adopted (via ADR-0101…0106, binding as written per CORE-R1) |
| SUCCESSOR_INPUTS.md §1 row 5 | P-4 unification timing | ECOS-I / successor ADR | Still Open (deferred; authority timing) |
| SUCCESSOR_INPUTS.md §1 row 6 | XM8 +1 drift | Programme-close freeze event | Deferred (no tranche action) |
| SUCCESSOR_INPUTS.md §1 row 8 | §E1 note | Programme-record governance | Deferred (authority-owned) |
| SUCCESSOR_INPUTS.md §1 row 9 | ADR drafting + ratification | Protected-area process | Already Satisfied (ADR-0101…0106 ratified) |
| SUCCESSOR_INPUTS.md §1 row 10 | ECOS-E…I consumption | ECOS-E…H, ECOS-I | Deferred (separate openings) |
| SUCCESSOR_INPUTS.md §1 row 11 | Carried obligations | Recorded destinations unchanged | Deferred (carried, never dropped) |

## Inherited Constraints and Standing Pauses

All pauses listed in `.fugue/state/ecos/active-tranche.md` §Standing Pauses Carried Forward carry forward unlifted (CORE-R7): ADR-RX-01; post-closure cluster authority ungranted; XM8 freeze discipline (census 78F, frozen digest `72586f2b…328c6`); certified-surface authority requirement; deterministic-path byte-identity expectation; DP-7 boundary; O-R10; HITL-3 five-fixture sentinel; federated six-peer-root frozen API surface; protected-area rules; reserved concerns incl. U-C5-1 Blueprint Status authority-reserved. ECOS-D programme records are protected post-closure (cite by `path + locator` only).

Cross-cutting implementation findings consumed from the per-ADR digests (recorded as tranche context, to be resolved in CORE-D1):

1. ADR-0105 §6B provenance-chain links require ADR-0101 implementation first (dependency ordering).
2. ADR-0104 OQ-7 hard gate — selection policy-layer precedence must be resolved/frozen before deterministic candidate progression (potential authority decision; to be surfaced in CORE-D1).
3. FB-3 committed work — remove `runtime_hub_fallback` synthesis in favour of loud failure.
4. Resolution-time vs admission-time evaluator surfaces must not collapse (ADR-0104 §10.4/§21; ADR-0105 §11A).
5. Inventory-before-extension binding (ADR-0104 §21; ADR-0102 §13.3 + ADR-0068 disposition; ADR-0103 §12.5 compatibility markers X7CP25/X7CP26; ADR-0106 §19C).
6. Foundation-not-policy — trust scoring/governance taxonomy/admission policy/grammar/operators land as pluggable surfaces (ADR-0105 §4B/§21A; ADR-0106 OQ-1/OQ-2).

## Exit Expectations

ECOS-CORE closes only when (commission Success Definition + Addendum E):

- Architecture exists, implementation exists, tests exist, tests pass, acceptance criteria pass, platform is operational.
- Every ADR (0101…0106) has reached VALIDATED through recorded evidence: implementation traceable to the ADR, all four test categories executed and passing, per-ADR acceptance criteria demonstrated.
- The ADR Compliance Register (CORE-R4) records the full status progression with evidence locators.
- AC-1…AC-7 (commission acceptance criteria) demonstrated: architectural fidelity, runtime completeness, registry completeness, test completeness, tests pass, governance traceability, extensibility (new plugin introduced via documented extension mechanisms without modifying platform internals).
- Validation evidence under `tests/results/ECOS/ECOS-CORE/`; reconciliation and closure per fugue-reconcile / fugue-tranche-closure.
- No ADR status upgraded by assertion; no standing pause violated; no protected area mutated.