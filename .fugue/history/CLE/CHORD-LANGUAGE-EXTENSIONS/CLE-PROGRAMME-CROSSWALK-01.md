# CLE PROGRAMME CROSSWALK — CHORD-LANGUAGE-EXTENSIONS

**Artefact:** CLE-O3 — navigable cross-references from the CLE tranche to the Chorais MVP workstreams, WS-LE milestones, WS-7 contracts, and dependency/integration owners.
**Tranche:** `CHORD-LANGUAGE-EXTENSIONS` (key `CLE`) — OPEN / DESIGN RECORDED / RATIFICATION PENDING / NOT STARTED. **[2026-12-22: tranche renamed from opening-time spelling `EXTERNSIONS` by AUTHORITY-CLE-TRANCHE-RENAME-EXTERNSIONS-TO-EXTENSIONS-01; posture subsequently superseded to OPEN / DESIGNED / RATIFIED / NOT STARTED.]**
**Recording basis:** identifiers and names verified against live records before recording, per addendum §3 ("verify their actual identifiers and names before recording; do not invent workstream IDs"). WS-1..WS-11 names verified from `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` (tranche row). LE-M0..M5 statuses verified from the corpus crosswalk D7 (`CHORD-WSLE-HANDOFF-AND-CLOSURE-CROSSWALK-01.md` §1), which is the authoritative recorded crosswalk at this baseline. Cross-references are navigational; nothing here activates any workstream, transfers semantic authority, or alters any recorded status.

## 1. Identifier variance recorded (WS-M\*)

The CLE addendum §3 directs cross-references to "the Chorais MVP WS-M1 through WS-M6 records". **No `WS-M*` identifiers exist anywhere in the repository records** (verified by repository-wide search at this baseline). The actual MVP workstream identifiers are **WS-1 through WS-11**. Per the addendum's own verification instruction, this crosswalk uses the actual identifiers **WS-1..WS-6 and WS-7** as the evidently intended set (execution, tools/plugins, data flow/memory, scheduling, persona, cluster, governance/provenance/evidence — the workstreams whose contracts the language-evolution corpus builds on and must not silently supersede) and records the `WS-M*` naming variance here rather than inventing identifiers. This variance does not block the tranche opening; it is returned for Authority awareness.

## 2. Chorais MVP tranche CHORAIS-MVP-ER-01 — workstream cross-references

Tranche: **CHORAIS-MVP-ER-01 — Declarative Execution and Cognitive Orchestration Realisation**, OPEN · ACTIVE-TRANCHE (implementation-gated), state domain `.fugue/state/CHORAIS-MVP-ER/`, records `.fugue/history/CHORAIS-MVP-ER/`.

| Workstream (actual identifier) | Name | Relevance to CLE |
|---|---|---|
| WS-1 | Chord and Chorais Execution Alignment | Established the execution-truth baseline the language corpus assumes; D8's feasibility evidence builds on its boundary design and audit outcomes. |
| WS-2 | Plugin and Tool Execution Realisation | Tool/capability execution surfaces that future `dispatch`/capability-manifest semantics must reconcile with (Phase 5 candidate work only). |
| WS-3 | Data Flow, Interpolation and Memory | Owns the `definitions` read-only root consumed by LE-M2 immutable `define`; AR-01 typed ExpressionIR must carry through without altering WS-3 resolution contracts. |
| WS-4 | Scheduling, Parallelism and Coordination | Single scheduler discipline preserved; callback scheduling (CB-4..CB-7) is future work and must not create a second scheduler. |
| WS-5 | Persona and Cognitive Execution | Persona-scoped `with` realised in LE-M3; persona/cluster execution is first-class in the proposed Chord identity (D1). |
| WS-6 | Cluster and Collective Cognition | WS6-C/WS6-D cluster and decision contracts preserved; the WS-LE workstream itself was designated via WS6-D D2 (see §3 note). |
| WS-7 | Governance, Provenance and Execution Evidence | Closed with successor handover; its error, accepted-output, provenance and recorded-replay contracts are binding and inherited by every WS-LE milestone and by the future-language direction (WS-7 mapping of typed errors; `on_error` as final governed disposition). See §4. |

The desirable workstreams WS-8 (MCP and External Capability Integration), WS-9 (Browser Demonstration and Integration), WS-10 (Lattice Knowledge Integration) and WS-11 (Understanding Continuity) are recorded for completeness; CLE holds no dependency on them at NOT-STARTED posture.

## 3. WS-LE: Chord Language Evolution — milestone cross-references

WS-LE is a workstream of CHORAIS-MVP-ER-01 (designated via WS6-D D2; opened for LE-M0 evidence-only assessment under its recorded opening instrument). Statuses below are verified from corpus document D7 §1 — the authoritative recorded crosswalk.

| Milestone | Recorded status (per D7) | Cross-reference |
|---|---|---|
| LE-M0 | Accepted (opening + iteration contract; error-handling scope addendum) | WSLE-M0 acceptance/ratification instrument |
| LE-M1 | **Accepted GREEN** — computed indexing; parser regeneration | M1 final acceptance + M2 progression disposition |
| LE-M2 | **Accepted GREEN** — immutable `define` publication | M2 final acceptance + M3 progression disposition |
| LE-M3 | **Accepted GREEN** — bounded `for each`; persona-scoped `with`; pre-M4 documentation matrix accepted | M3 + pre-M4 documentation final acceptance |
| LE-M4 | **Accepted GREEN** — Model A′ authored ERROR-stage reachability; normative `on_error` contract; certified-surface addendum (`stage_validation.py` + `"error"`); parser graduation 117 → 118; R-31 accepted OPEN/DEFERRED | M4 final acceptance + M5 progression disposition (with Authority §10 SHA correction) |
| LE-M5 | **Verification COMPLETE — AC01..AC28 28/28, GREEN / REQUEST: CLOSE**; acceptance **PENDING — no acceptance instrument exists** | `WSLE-M5-FINAL-INTEGRATION-AND-CLOSURE-READINESS-REPORT-01.md` |

**Closure boundary (binding):** WS-LE closure requires exactly three further acts, in order, each separate: (1) Authority acceptance of the LE-M5 evidence package; (2) execution and acceptance of the mandatory pre-closure full-regression and preservation reconciliation commission against rollback anchor `46c7172a856a2e6133c808ad1ab22995e55713b9` (RESERVED-UNEXECUTED); (3) a separate Authority WS-LE closure determination. **Opening the CLE tranche is not WS-LE closure evidence, and ratification of the future-language direction is not a substitute for any of the three steps.** D7 §6 confirms the future concern can remain open indefinitely while WS-LE closes separately.

**Source-variance recorded honestly:** the CHORAIS-MVP-ER-01 state-domain tranche-map WS-LE bullet journal lags the D7-recorded status (its last recorded WS-LE bullet is the `:01-ws-le-m3-implemented` entry, while D7 records LE-M3 and LE-M4 as accepted). Both sources are recorded here as found. Reconciling the tranche-map bullet journal belongs to the CHORAIS-MVP-ER domain, not to CLE; this tranche does not touch it.

## 4. WS-7 contract cross-references (by reference, binding)

WS-7 (Governance, Provenance and Execution Evidence) closed with successor handover; its contracts are binding and inherited. The CLE corpus references, and must not supersede:

- **Error contracts:** the WS-7 canonical error taxonomy; LE-M4's normative `on_error` contract as the final governed error-disposition boundary; typed-error direction (AD-04) maps onto WS-7, no new competing taxonomy is permitted.
- **Accepted-output contracts:** accepted outputs as execution facts; atomic successful-return publication (P1-M4 candidate) must preserve the existing accepted-output/accepted-output-journal semantics.
- **Provenance and attribution contracts:** execution identity and attribution requirements (carried forward by C-1 and the HOOK-8/HOOK-9 boundary model).
- **Recorded-replay contracts:** recorded replay does not re-emit accepted effects (I-2); AR-03 recorded-causal-order refinement operates within, not against, these contracts.
- WS6-C/WS6-D cluster and decision contracts: execution quorum never implies governance decision quorum (retained in Phase 5 candidate semantics).

## 5. Dependency and integration owners (no activation)

The following programmes/substrates are cross-referenced as **dependency or integration owners** for future CLE slices. None is activated, scheduled, or resourced by this tranche; none of their records is touched by CLE.

| Owner | CLE relationship |
|---|---|
| **ECOS** | NATOS envelope consolidation (P0-A-1 design / P0-B-1 separately authorised remediation); Registry/export contracts for modules and exported functions (P1-M5 coupling avoided until contracts are stable). |
| **DX (Developer Experience)** | Compiler tooling, editor diagnostics, module-resolution tooling and build integration as natural entry points for P1-M0/P1-M1/P1-M5; DX means Developer Experience (corrected usage throughout the corpus). |
| **GOV** | Effect-admission policy before effectful-function syntax is final (P1-M3); hook admission and lifecycle governance; hook-driven resumption is a deferred candidate future GOV model (AR-04 / ND-4). |
| **RC** | Candidate implementation workstream if Authority later commissions a dedicated Chord implementation slice; the CLE programme need not itself have a dedicated execution workstream. |
| **Registry / Sutarti** | Capability discovery and communication/routing substrates; Phase 5 distributed work only; no multi-node transport exists today (assessment finding). |
| **NATOS** | Cross-runtime envelopes; v1/v2 incompatibility recorded in the assessment; schema reconciliation gates cross-runtime work, not pure local arithmetic (per-slice prerequisite maps, no blanket Phase-0 dependency). |
| **Lattice** | Knowledge/understanding substrate; *Lattice Signals* retain their existing domain-specific meaning, distinct from outbound Chord `signal` semantics and from execution notices (ND-3). |
| **CHORAIS-MVP-ER-01** | Predecessor programme context: WS-LE is its workstream; WS-1..WS-7 contracts inherited. CLE is not a tranche of CHORAIS-MVP-ER-01 and does not retroactively enlarge WS-LE. |

## 6. Crosswalk attestation

- All identifiers and names in §2-§5 verified against live repository records at this baseline before recording; the one variance found (`WS-M*` nonexistence) is recorded in §1 rather than silently resolved.
- This crosswalk creates no activation, no scheduling, no resource allocation, and no authority transfer; every referenced programme's records remain untouched.
- The WS-LE three-step closure sequence is preserved unmodified; LE-M5 acceptance remains pending; the pre-closure preservation commission against `46c7172a` remains RESERVED.
