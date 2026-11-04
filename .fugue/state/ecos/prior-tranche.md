# Prior Tranche — ECOS-D

> **Relocation note (2026-11-04):** Relocated from `.fugue/state/prior-tranche.md`
> to `.fugue/state/ecos/prior-tranche.md` under ADR-GOV-CLARIFICATION-01
> (Programme State Domain Normalisation). Content unchanged except locators
> updated to the new programme state domain. Map:
> `.fugue/history/governance/ADR-GOV-CLARIFICATION-01-programme-state-domain-normalisation.md`.

> Authoritative inter-tranche reference, created at fugue-tranche-closure v1.1 Phase 13 (state retirement, 2026-10-22). This file and `.fugue/state/ecos/tranche-map.md` are the only programme-continuity state in `.fugue/state/ecos/`; all tranche-local working-state artefacts were retired after their verbatim preservation.
>
> Supersession note (2026-10-22): this file previously recorded ECOS-C
> (Registry Unification & Semantic Resolution — CLOSED WITH RECORDED
> RESERVATIONS 2026-10-21). ECOS-C's inter-tranche record remains legible
> through its own closure records (.fugue/history/ECOS-ecosystem-expansion/
> ECOS-C/: closure-record.md, closure-authority-record.md,
> ratification-record.md, SUCCESSOR_INPUTS.md, SUCCESSOR_TRANCHE_CHARTER.md,
> TRANCHE_CLOSE_SUMMARY.md, TRANCHE_CLOSURE_REPORT.md; preserved working
> state at ECOS-C/state/). This replacement follows the Batch-O/Batch-P →
> ECOS-A → ECOS-B → ECOS-C closure precedent (each closure replaces the
> prior-tranche reference) and is lossless with respect to the durable
> programme records.

## Tranche Identifier

ECOS-D (megatranche/branch: ECOS; programme: ECOS-ecosystem-expansion; DECOR anchor DECOR-ECOS.4 — ECOS-D Tranche Activation)

## Tranche Name

Plugin Formalisation & Architecture — 1st Pass (architecture-led formalisation tranche with foundational plugin-substrate implementation authority; formal name per the opening interview Q1; charter APPROVED WITH AMENDMENTS under AD-ECOS-D-CHARTER-01, binding as rulings D-R1…D-R6 + the D-R2 Authority Clarification adopted at activation)

## Closure Date

2026-10-22 (opened and activated 2026-10-21; reconciled 2026-10-22; ratified 2026-10-22; closed 2026-10-22)

## Closure Authority

figurativelycthulhu — Tech Lead, by authority act **AD-ECOS-D-CLOSE-REVIEW-01** (2026-10-22): "no closure-blocking findings exist; no undispositioned work remains; no unknown destinations remain; all recommendations have a destination; all commissioned units have completed review… ECOS-D completed its charter. ECOS-D completed its mission. ECOS-D is ready for tranche closure. DISPOSITION: fugue-tranche-closure — AUTHORISED. ECOS-D — READY FOR CLOSURE." The act followed the ratification act **AD-ECOS-D-R1** (2026-10-22 — ECOS-D RATIFIED: all seven units ECOS-D:1…:7 Accepted; capability determination — Delegated Provider Substrate IMPLEMENTED + DEMONSTRATED, NOT OPERATIONAL, NOT PRODUCTION-PROVEN, no further promotion; U-C×4 → ROUTE TO PLUGIN-ARCHITECTURE ADR; P-4 → DEFER; XM8 +1 → RECORDED; finding — "ECOS-D fulfilled its commissioned purpose. ECOS-D successfully transitioned the programme from architecture formation into architecture realisation."). Charter §11 determined by the acts: Strategic/Capability/Governance Success all SATISFIED. Verbatim acts: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/closure-authority-record.md` §Decision; `ratification-record.md` §Ratification Statement. Chronology: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/session-log.md` §1–§11.

## Closure Record Location

`.fugue/history/ECOS-ecosystem-expansion/ECOS-D/` — `closure-record.md` (historical interpretation, fifteen sections; §10 authorised-objective YES / programme-vision PARTIAL; §15 Final Closure Decision) · `closure-authority-record.md` (AD-ECOS-D-CLOSE-REVIEW-01 verbatim) · `ratification-record.md` (Tier-6 consolidation, 2026-10-22) · `BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` (CONDUCTED §6) · `reconciliation-report.md` (RECONCILIATION COMPLETE — 15 RECORDED / 6 PARTIAL-RECORDED / 0 UNRECORDED / 0 UNDECLARED / 4 DEFERRED; 12 routed rows, 0 UNKNOWN; confidence 100 HIGH) · `ECOS-D-CLOSURE-REVIEW-PACKAGE.md` (Part C: no closure-blocking finding) · `TRANCHE_OPEN_SUMMARY.md` (FM-M1) · `TRANCHE_CLOSE_SUMMARY.md` (FM-M1) · `TRANCHE_CLOSURE_REPORT.md` (Phase 15 verification) · `DECOR.md` (D-R1…D-R6; exit expectations) · `session-log.md` (§1–§11) · seven work-unit records (`ECOS-D-1-PLUGIN-CONTRACT-AND-REGISTRATION-SURFACE-FORMALISATION.md` … `ECOS-D-7-C2-SUBSTRATE-INTEGRATION-AND-PROVENANCE-BOUNDARY-ARCHITECTURE.md`, canonical FM-M2 identifiers) · the 13-pair results corpus `tests/results/ECOS/ECOS-D/`. The realised substrate: `chorais/runtime/delegated_provider.py` · `chorais/cli/provider_transport.py` · `run_cognition_delegation` delegation_request integration (CR-08 parameterised via `require_governance_carriage`; X.9 gate the single provider execution authority). All ECOS-D programme records are **protected post-closure** (amendment only with explicit user approval). Preserved working-state evidence: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/state/` (seven verbatim copies — active-tranche.md, initial-decor.md, startup-report.md, tranche-decor.md, tranche-map.md, tranche-open-report.md, tranche-reconcile-report.md — created before any closure mutation; SHA-256 verified).

## Successor-Input Location

`.fugue/history/ECOS-ecosystem-expansion/ECOS-D/SUCCESSOR_INPUTS.md` (11 routed rows, 0 UNKNOWN destinations; standing pauses and inherited constraints; the inherited baseline estate — ratified ADR-0095–0100, ratified FM-M1/M2/M3, the ASSESSED plugin formalisation estate, the demonstrated delegated-provider substrate with its CR-08/X.9 semantics, the 13-pair evidence corpus; unresolved capability questions ×6; capability boundaries carried; successor-consumption notes) · `SUCCESSOR_TRANCHE_CHARTER.md` (draft ECOS-E charter — Provider Expansion: Cognition & Memory; Status: DRAFT, Authority: NOT APPROVED; becomes consumable only if approved by a human authority). Consumption occurs through `fugue-tranche-open` at the next opening. Sequencing note: **ECOS-E remains NOT OPENED** — its charter evaluation consumes these artefacts, carries the P-6 adoption decision (routed to ECOS-E; adopt/defer/re-scope/reject with recorded justification; never silently carried) and the substrate-posture determination (CR-08/X.9; assessment A-1/A-2), and aligns against the ratified baseline and the ASSESSED formalisation estate. Programme-level streams (not tranche-level): the plugin-architecture ADR (designated successor vehicle for PG/DE/CA/FB + U-C set — not commissioned); XM8 re-freeze (§E3; census 78F); P-4 unification timing (ECOS-I / successor ADR); the §E1 register note (programme-record governance); `_diag_golden.py` (programme discretion).

## Standing Pauses

1. **"No ADR-RX-01 implementation"** — in force (source: `.fugue/history/HITL-3/Batch-M/session-log.md` §39; carried by AD-4; ECOS-A A-R5; ECOS-B A1; ECOS-C A1; ECOS-D A1 — "ADR-RX-01 remains IN FORCE"; never lifted by any ECOS-D act, including reconciliation, ratification, and closure).
2. **Post-closure cluster execution/activation and unfencing authority — ungranted** (P-S1/P-S2 expired with Batch P; ECOS-A A-R5): exercise requires separate recorded authority.
3. **P-R2 docstring first-contact grant — expired with Batch P, unexercised.**
4. **O-R10 consensus-before-arbitration — binding** on any arbitration work.

Also carried as inherited operating constraints: xm8 freeze discipline (frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; lockdown census **78F** = 77 Expected-Freeze-Event + the RECORDED `persona_executor.py` P7 drift; XM8 reconciliation = programme-close owned, register §E3; **Programme-Close Freeze Event**; no tranche-level refreeze); DP-7 provider-validation boundary unchanged (D-R6; external real-provider execution bounded to remote Ollama `gemma4:12b`, unexercised); HITL-3 five-fixture reference corpus as parse/IR regression sentinel; certified-surface authority requirement for provider-path/transport work; deterministic-path byte-identity expectation (D2 precedent); federated six-peer-root shape and frozen API surface; protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/` approval-gated; `archive/` always protected; ECOS-A/B/C/D records protected post-closure); the AD-ECOS-C-CLOSE recorded reservations and U-C5-1 blueprint Authority-Reserved status bound posture claims. P-S4–P-S8 were re-adopted for the duration of ECOS-D (D-R5) and **expired with its closure**; any successor re-adoption is a fresh A3 decision.

No closure artefact lifts, narrows, or reclassifies any pause or authority boundary.

## Deferred Items

- **P-4 — `strip_injected_values` unification at the three envelope exits (assembly/cluster/scena)** — destination: **authority timing decision** (AD-ECOS-D-R1 §P-4: DEFER — "Not required to demonstrate ECOS-D success… Timing remains future-authority controlled"; recorded options: ECOS-I or successor ADR; design + regression bar at `ECOS-D-7-…ARCHITECTURE.md` §5 P-4/§8; the asymmetry remains live and bounded until it executes; DEFER is not permission).
- **Plugin-architecture ADR** — the designated successor vehicle (AD-ECOS-D-CLOSE-REVIEW-01 §Successor Posture) for the PG-1…PG-10, DE-1…DE-5, CA-1…CA-6, FB-1…FB-5 (+PB-1…PB-3) gap registers, CA-2's two recorded UNKNOWNs, the :4 §5 intake decision (a)/(b), and the U-C×4 items (all ROUTE TO PLUGIN-ARCHITECTURE ADR per AD-ECOS-D-R1); **no ADR is commissioned** — drafting + ratification remain the authority-owned protected-area process.
- **XM8 +1 drift** (`persona_executor.py` P7; census 78F) — RECORDED (AD-ECOS-D-R1 §XM8): "Future handling remains: Programme-Close Freeze Event. No local action required."
- **§E1 debt-register disposition note** — programme-record governance (proposed by reconciliation, never enacted; carried, not dropped).
- **Carried obligations unchanged:** P-5 upgrade chain + P-8 expander → DX Programme (RETAIN PENDING); P-6 versioning stubs (`chorais/execution/versioning.py`) → **ECOS-E** (RETAIN PENDING; adoption decision at the ECOS-E charter evaluation); `chord/lowering/inheritance_sanity.py` — standing **RETIRE CANDIDATE** (successor consumption only; no retirement/archive/code-modification authority; RET-1 doctrine: Copy → Verify → Archive → Then Retire, preserved path `archive/retired/chord/lowering/inheritance_sanity.py`); `_diag_golden.py` — programme-level discretion; §A5 suite-green concern — owners B1/B2.
- Full itemisation with rationale: `SUCCESSOR_INPUTS.md` §1 (11 rows).

## Capability Summary

As consolidated at closure (`BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` §6, conducted under AD-ECOS-D-CLOSURE-REVIEW-01 and accepted by AD-ECOS-D-R1; nothing promoted): ECOS-D delivered and evidenced — **exactly one new executable capability class, the delegated-provider plugin-execution substrate (Implemented + Demonstrated; NOT Operational; NOT Production-Proven)**: the shared delegated-provider execution mechanism (`chorais/runtime/delegated_provider.py`), the handler-layer CLI Mode B transport boundary (`chorais/cli/provider_transport.py`), and operator-facing installed-CLI provider invocation through `run_cognition_delegation`; governance semantic CR-08 parameterised via `require_governance_carriage` (host True-pinned; CLI False under explicit operator `--provider` authorisation); X.9 gate the single provider execution authority; validated real-wired (10-test provider-path suite, zero provider-path mocks) with deterministic-path byte-identity verified. Plus the **ASSESSED plugin formalisation estate** (a ratification posture, distinct from the runtime truth scale): plugin contract & registration surfaces (:1), dependency-expression semantics (:2 — no query language or resolver created), capability advertisement census & model (:3 — CA-2 unknowns bound its coverage), registry intake & fallback (:4), provenance-boundary architecture (:7 — envelope-exit asymmetry characterised, P-4 deferred). Discovery/registration: Implemented + Demonstrated at workspace scope (first genuinely-installed-distribution execution; installed population ZERO; ecosystem UNKNOWN). Deterministic-path preservation: verified for the tested gate set. No new first-class system created outside :5's authorised substrate scope (AC4 held across :1–:4/:6/:7). Unresolved capability questions ×6 (assessment §6.6) — all routed, none blocking.

## Final Disposition

**CLOSED** — determined by authority act AD-ECOS-D-CLOSE-REVIEW-01 ("ECOS-D completed its charter. ECOS-D completed its mission. ECOS-D is ready for tranche closure"): the authorised objective was achieved on its recorded terms (closure-record.md §10: authorised objective **YES** — all seven units Accepted; Strategic/Capability/Governance Success SATISFIED; "ECOS-D fulfilled its commissioned purpose. ECOS-D successfully transitioned the programme from architecture formation into architecture realisation"). The programme vision is **PARTIAL** by recorded evidence and carried as dispositioned successor inputs, not reservations: O4's ratified-ADR component awaits the plugin-architecture ADR (designated successor vehicle; the formalisation estate is ASSESSED, not ratified — consuming the models as ratified architecture before the ADR would exceed the recorded posture); O7 is achieved (§A1 dispositioned at opening D-R3, executed as ECOS-D:5 under its certified-surface authority event AD-ECOS-D-5-CS-01, accepted 2026-10-22). Recorded disposition: **CLOSED** (plain — the act records no reservations); **DECOR-ECOS.4 closed with the tranche**; every deferred item has a recorded destination (0 UNKNOWN); ECOS-E…I remain NOT OPENED. Ratified determinations carried forward: the demonstrated substrate posture and its CR-08/X.9 semantics; the ASSESSED formalisation estate as ADR drafting material; the 11-row successor-input set; the standing pauses. Nothing upgraded: the truth-scale ceiling (Demonstrated), the ASSESSED estate, the workspace census bounds, and all recorded boundaries remain visible. The ECOS-E opening decision, the plugin-architecture ADR, the P-4 timing decision, the XM8 re-freeze, and the §E1 note are subsequent authority events — this closure performed none of them.