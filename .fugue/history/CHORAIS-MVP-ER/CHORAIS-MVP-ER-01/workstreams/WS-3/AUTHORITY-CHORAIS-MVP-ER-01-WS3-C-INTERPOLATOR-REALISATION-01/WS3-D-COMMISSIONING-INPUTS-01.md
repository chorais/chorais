# WS3-D Commissioning Inputs

Prepared per disposition AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01 §10/§11
for the directed (NOT YET ISSUED) commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-AND-PERSISTENCE-REALISATION-01
Executor: Zed · Date: 2026-12-14

These are commissioning INPUTS only. WS3-D is not opened; issuing the commission is an Authority act.

## 1. Mandatory consumed contracts (disposition §10)

| Contract | Source | WS3-D obligation |
|---|---|---|
| WS3-A reference resolution | Accepted WS3-A implementation (five-root vocabulary, canonical resolver) | `memory.` root joins the accepted resolution machinery; no second resolver, no competing binding namespace |
| WS3-B result binding | Accepted WS3-B implementation (joins. root, eligibility from `join_evidence`, reserved internal keys) | Memory values must respect the same governance/refusal and reserved-key boundaries |
| WS3-C transformation chains | Accepted WS3-C implementation (ordered FilterRegistry chains, explicit failure taxonomy, provenance `authored_marker`+`transformation`) | Memory values flow through chains unchanged: resolve → transform → consume, with explicit failure for absent values |

## 2. RC-WS3C-1 (R-21) — mandatory WS3-D requirement

WS3-D SHALL determine and implement accepted semantics for (disposition §3):

1. Missing versus null values.
2. Empty versus absent values.
3. `default` fallback eligibility.
4. `exists` boolean results.
5. Type preservation.
6. Filter chaining.
7. Memory-root consumption.
8. Governance refusal.

**Binding safety rule (binding on WS3-D): a governance refusal SHALL NOT be converted into a successful default value.**

Closure criteria for RC-WS3C-1 (disposition §3): both filters execute through the canonical WS3-C chain; absence semantics accepted; invalid inputs fail explicitly; governance refusal remains distinct from absence; Chord fixtures and System Probe end-to-end tests pass; provenance and replay evidence retained.

## 3. WS3-D core objective (disposition §10)

- Implement governed `memory.` root consumption.
- Establish persistent retrieval across executions.
- Preserve the existing memory architecture and governance.
- Use System Probe for end-to-end evidence (existing four-operation plugin; no modification authorised).
- Maintain Chord fixture and documentation-matrix coverage (DOC-MATRIX-01 §15 standing contribution requirement).
- Preserve interim XM8 discipline.

## 4. Standing constraints carried into any WS3-D commission

- No grammar/parser/AST/EffectiveIR change (unless separately authorised).
- Existing memory architecture authoritative — no new memory architecture (cf. WS3-C commission §15 exclusion, carried forward).
- MVP-GOV1-01 boundary remains binding; RC-WS3A-2 (binding-root permission authoring) is a **review dependency** for WS3-D (routing matrix §6).
- Interim XM8 ledger continues; exact path-and-digest reconciliation at each gate; manifest unchanged at `c29c6aeb…`; consolidated re-freeze deferred until WS-3 completion.
- No remote Git push.
- The 124-fixture Chord sanity baseline and the accepted WS3-A/B/C regression populations must remain green.

## 5. Candidate WS3-D0 opening-gate items (for the drafting Authority, informed by WS3-B/C practice)

1. WS3-A/B/C baseline verification (sanity 124/124; compatibility suites green; regression population valid).
2. Existing memory architecture inventory (current `memory.` vocabulary-only state, persistence surfaces, scoping model).
3. Governance boundary inspection (binding-root enforcement applicability to memory values; RC-WS3A-2 review dependency).
4. RC-WS3C-1 semantics determination scope confirmation (missing/null/empty/absent taxonomy).
5. System Probe availability and unchanged-operation confirmation.
6. Proposed-surface classification against permitted/excluded surfaces.
7. Interim XM8 reconciliation.
8. Fixture-corpus and documentation-matrix impact plan.
9. Standing-pause and stop-condition review.

## 6. Non-goals to restate in the WS3-D commission

- No persona/cluster execution (WS-5/WS-6 unopened), no MCP transport, no Lattice integration.
- No interpolation-syntax change (RC-WS3C-2 remains with language evolution).
- No join-strategy, coordinator-selection or System Probe change.
- No legacy-module removal (`chord/ir/filter_evaluator.py`, `chord/ir/interpolation_validator.py` remain assessment-only under RC-WS3C-3).
