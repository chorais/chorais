# ECOS-CON-ADM-01
## Admission Reconciliation Record — ECOS-F Store-Seam Admission Model vs ADR-0154 Named Pipeline

> Tranche: ECOS-F:POST-7-RESTART · Commission: RESTART-ECOS-01 · Phase 4
> Date: 2026-11-27
> **RECONCILIATION RECORD — CLASSIFY · MAP · TRACE · ROUTE ONLY.**
> This record changes no behaviour, amends no ADR, and implements nothing.
> It consumes both surfaces exactly as realised and routes every delta.

---

## 1. Concern

The ECOS-F:7-certified admission policy riding the Store seam predates
ADR-0154 (Admission Governance, adopted in the REGISTRY-ARCHITECTURE
corpus). Successor ECOS work that extends admission on the ECOS pattern
risks forking a parallel ingestion path — an explicit corpus red flag
(RBRIEF §7, "Bypassing the named admission pipeline"; ADR-0154 D-1
single-sourcing). This record maps the two without changing behaviour.

## 2. Surfaces as realised (no reinterpretation)

**A — ECOS-F:7 Store-seam admission policy** (certified at CP-4; unchanged
since; DI-4 NOT ACTIVATED, `internal/store` untouched by later work):

| Property | Realised posture | Locator |
|---|---|---|
| Admission steps | Layer-1 validation; identity assignment; duplicate rejection | `ECOS-F/Tranche-7-Knowledge-Execution-Determinations/ECOS-F-7-2-d2-persistence-report.md` L24–25 |
| Failure behaviour | Fail-closed; round-trip byte-identity; denials persist nothing; collisions classified ET-1 at record identity | same, §D-2 detail |
| Provider posture | Three-provider equivalence (Filesystem, SQLite, PostgreSQL); new semantics cost fixtures, not providers | CR §Capability Summary; PCSA L412–414 |
| Artefact classes admitted | ECOS-F knowledge-execution classes (FF-EVOLUTION-CANDIDATE, FB-GOVERNANCE-RECORDS) via `store.Store.Persist` | :7:2 deliverables |
| Trust interface | Trust consumed at use, never cached (CP4-C3; see ECOS-CON-TRUST-01) | CR §Historical Determination L106–119 |

**B — ADR-0154 named pipeline** (adopted corpus, normative):

Construct → Ingest → Validate → Arbitrate → Coerce; pre-resolution;
never constructs candidate sets, never selects, never consults authority,
never invokes capability; admission single-sourced (ADR-0154 D-1/D-2);
migration items D-10 (OB-2/OB-4/OB-7) reserved to authority acts.

## 3. Stage mapping (classification only)

| Store-seam stage (realised) | Nearest pipeline stage (ADR-0154) | Classification |
|---|---|---|
| Layer-1 validation | Validate | **Conformant-by-absence** (D-CON-1 CR-9): the seam performs validation-equivalent work; it neither constructs candidate sets nor selects, satisfying the pipeline's prohibitions by not having those capabilities at all |
| Identity assignment | Construct/Ingest (identity binding) | **Authorised-behavioural-delta candidate**: identity assignment at Persist predates the corpus; assignment semantics match ADR-0151 (canonical triple) — no widening observed |
| Duplicate rejection | Validate/Arbitrate (refusal) | **Conformant-by-absence**: fail-closed refusal with typed classification (ET-1) aligns with typed-failure doctrine |
| Round-trip byte-identity; denials persist nothing | Coerce (output integrity) | **Conformant** — fail-closed output posture |
| Trust consumption at use | (Pipeline-external) | **Out of scope here** — mapped in ECOS-CON-TRUST-01 |

## 4. Deltas and their disposition

| # | Delta | Disposition |
|---|---|---|
| D1 | The seam realises a *narrow* admission policy (three steps) while ADR-0154 names five stages | **Route, no change.** The narrower surface is a subset, not a fork. Any successor artefact class requiring full pipeline stages (Arbitrate as authority consultation, Coerce transformations) must consume the certified pipeline machinery, not extend the seam ad hoc. Routed to successor-tranche charter constraints (see TRANCHE-REFORMULATION-01 §3.1, F:8 revised constraints) |
| D2 | Pipeline "Arbitrate" (authority consultation) has no seam equivalent | **Conformant-by-absence.** ECOS artefact classes to date require no arbitration. If a future class does, it is new realisation work tracing to D-CON-1 — not a seam extension |
| D3 | Register Revision baseline: seam certified against Rev 11; corpus generates Rev 12 | **Consumption rule recorded** (RA session-log §26): successor work generates against Rev 12; Rev 11 remains supported for conformance exercise only. No re-certification commissioned here |
| D4 | ADR-0154 D-10 migration items (OB-2/OB-4/OB-7) unexecuted | **Authority-reserved.** Migration is excluded from every successor ECOS tranche scope without an explicit authority act |

## 5. Governance conclusion

- The ECOS-F store-seam admission policy and the ADR-0154 named pipeline
  are **compatible layers, not competing admissions**: the seam is the
  ECOS-era persistence-admission realisation; the pipeline is the certified
  admission doctrine. No conflict of behaviour was found; no fail-closed
  property is weakened on either side.
- **Concern routed** (not resolved): all successor charters that admit new
  artefact classes MUST (a) begin from this mapping, (b) consume certified
  pipeline machinery for any stage the seam does not realise, (c) classify
  every delta per D-CON-1 CR-9, and (d) treat pipeline-stage extension as
  Realisation Activity under D-CON-1. No code change is authorised by this
  record.

*End of ECOS-CON-ADM-01.*
