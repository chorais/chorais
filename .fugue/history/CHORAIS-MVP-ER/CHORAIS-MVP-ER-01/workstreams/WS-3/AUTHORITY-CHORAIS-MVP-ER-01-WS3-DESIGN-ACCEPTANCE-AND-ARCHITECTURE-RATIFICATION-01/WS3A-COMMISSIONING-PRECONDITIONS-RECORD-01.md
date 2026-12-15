# WS3A-COMMISSIONING-PRECONDITIONS-RECORD-01

Verification of the ten §16 implementation preconditions of
AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01 (recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01.md`).

Date: 2026-12-14. Executor: Zed. Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.

Instrument §16: *"The Authority determines that WS3-A implementation may be commissioned only when: [a–j].
Failure to satisfy a precondition requires return to the Authority."*

All verification below is read-only. No production file, test, fixture or manifest was modified in this session.

## Precondition verification (a–j)

| # | Precondition (§16) | Status | Evidence |
|---|---|---|---|
| a | AD-1 and AD-2 are recorded as ratified | **SATISFIED** | Instrument recorded verbatim this session; AD-1 (five qualified roots + R1–R8) and AD-2 (loud resolution, EBC-1A re-disposition) carried in `AD-DISPOSITION-LEDGER-01.md` in this work dir, with full §3–§4 determinations |
| b | The five-root contract is adopted | **SATISFIED** | AD-1 ratified: `inputs.` / `stages.` / `joins.` / `memory.` / `error.` as the WS-3 binding namespace; R1–R8 binding; second-resolution-mechanism prohibition carried. Adoption is contractual; operational roots materialise only under the WS3-A commission |
| c | Both silent-serialisation surfaces are included in the implementation scope | **SATISFIED** | Instrument §4.3 names both surfaces explicitly: `chorais/scena/ast.py` (EBC-1A serialisation choke point `:57–97`; PINNED per D12 §1.5) and `chorais/runtime/hydration.py` (silent `${...}` carriage `:97–120`; UNPINNED per D12 §1.5). Both are scoped into the WS3-A draft commission with no alternative silent fallback permitted |
| d | The B-G-1 reserved-key correction is explicitly scoped | **SATISFIED** | Instrument §11.1 determines B-G-1 SHALL be corrected before the `stages.` root becomes operational (`_policy_state`, `__last_error__` etc. SHALL NOT become author-facing). Verified write/read sites: `stage_executor.py:1772–1780` / `:1743` (`_policy_state`), `:154` (`__last_error__`); protection scope = binding-source read admission `_resolve_binding`/`_lookup_path` `:1895–1906`. The correction is explicitly scoped inside the WS3-A draft commission (Scope item "Reserved-key protection") |
| e | The GOV-1 enforcement point is identified | **SATISFIED (identification recorded; Authority adjudication outstanding)** | §10.3 finding recorded in `AD-DISPOSITION-LEDGER-01.md`: memory root — existing enforcement point at the resolution locus (`_governance_preflight` `stage_executor.py:1244–1270` → `memory_governance.validate_request`, refusal via `{"__binding_error__": …}` before adapter execution); tool root — existing post-resolution content governance (`tool_invoker.py:164–170`, allow/deny from `context.governanceMetadata` `tool_governance.py:72–115`, capability profile `:475–481`, P4-11 precedent); root/path-level binding-source eligibility — **no dedicated existing enforcer**; candidate host = the resolution locus consuming `_effective_governance_metadata` (`stage_executor.py:1718–1726`), per the memory-preflight precedent and §10.2. Presented as an Authority decision input — the Executor does NOT self-authorise the resolver as the enforcement point. Per §10.3, if the Authority finds no suitable point, implementation stops for a narrow decision (stop condition carried in the draft commission) |
| f | The hosted-input source is identified and validated | **SATISFIED** | AD-16 carriage chain verified read-only: `chord/bootstrap/run_chord.py` `_to_persona_runtime_context` (`:473–518`) builds `initial_payload = dict(runtime_context.scena_metadata)` with governance merged from the canonical schema `context.initial_payload["metadata"]["governance"]` (`_resolve_unified_bootstrap_governance` `:138–148`); context construction passes `initial_payload` (`:508–518`); resolver consumes it at `stage_executor.py:1096–1097` (`source == "initial_payload"`). Authorised by §11 as the `inputs.` source "subject to explicit source and scope validation" — that validation obligation is carried into the WS3-A draft commission |
| g | The interim XM8 ledger is current | **SATISFIED (re-verified this session)** | Authoritative ledger `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` (9 rows). This session's independent recomputation: manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 = `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` — matches the frozen reference exactly, manifest unmodified; membership **397** entries in `files` (verified by parse). All 9 row digests recomputed and matched exactly: runtime_loop.py `0b4dacd9…`, ir/builder.py `2bf83b42…`, parser/ast.py `5dab9f08…`, ChordParser.py `9d5ba6c2…`, golden_artifact_fingerprints.json `9f26bc98…`, ir_error.chord `89c15117…`, ir_error.json `d87032f0…`, validation_error.chord `583ab009…`, validation_error.json `1fb00616…`. Zero new drift; zero unexplained drift |
| h | The permitted implementation surfaces are enumerated | **SATISFIED** | Enumerated by D12 §3 (verified pinned-surface exposure table for every WS-3 design surface, all paths checked against the manifest and filesystem) and D12 §4 (forward-looking cost table; every prospective change labelled PENDING AUTHORITY). Carried into the WS3-A draft commission's permitted-surfaces table with pinned-surface ledger obligations: new interim ledger rows for `stage_executor.py`, `chorais/scena/ast.py`, `runtime_classes.py`, `runtime_loop.py` modifications; extension of existing rows 1–2 where applicable; unpinned surfaces disclosed in evidence only |
| i | The applicable standing pauses are reviewed | **SATISFIED** | Thirteen standing pauses all RETAIN (`.fugue/state/CHORAIS-MVP-ER/programme-open-record.md:20`; reaffirmed throughout `active-tranche.md`). Directly constraining WS3-A: no System Probe extension (AD-10 SP-X2 requires separate bounded commissioning — no probe change in WS3-A); no XM8 re-freeze execution (deferred to post-WS-3); no general language evolution / no grammar-parser change (WS3-A is runtime-consumption scope only); WS-4 remains CLOSED; WS-5 NOT OPENED. All pauses remain in force after the ratification |
| j | The acceptance population is incorporated without weakening | **SATISFIED** | Instrument §13 adopts D10 as the binding baseline: C8A reference resolution 10 (C8A-01..10), SP-A 4 (SP-A1..A4) for Stage 1; the previously recorded WS3-C8A-01..06 requirements are incorporated and extended, not superseded (C8A-01..10 is a superset). C8B-01..12, INT-01..08, MEM-01..08 (MEM-03 conditional per AD-11), SP-B1..B5 preserved for Stages 2–4. Evidence standard §13.1 (full Chord source → observable result; component-only tests insufficient for R4/R5 claims) and fixture requirement §13.2 (sanity baseline 106 verified 106/106 at the transition session and unchanged since — no fixture-affecting change has occurred) are carried into the draft commission |

## Result

**All ten §16 preconditions are satisfied.** WS3-A is ready for a separate Authority implementation commission. The draft commission at `WS3A-IMPLEMENTATION-COMMISSION-DRAFT-01.md` in this work dir is a **DRAFT FOR AUTHORITY ISSUE** — it grants no authority until issued by the Authority.

Two open Authority decision inputs are embedded in the draft (not self-resolved):

1. **GOV-1 adjudication**: acceptance or redirection of the identified candidate enforcement host (§10.3).
2. Issue of the commission itself.

> **Addendum (additive, 2026-12-14): both decision inputs resolved.** The Authority adjudicated precondition (e): **GOV-1 (MVP-GOV1-01) APPROVE WITH CONDITIONS** — the canonical resolution locus approved as enforcement host, subject to GC1–GC8 and acceptance tests GOV1-01..10 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01.md`). The commission was issued as `AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01.md` (programme history). Precondition (e) now reads **SATISFIED AND ADJUDICATED**; the conditions are binding implementation constraints. All other preconditions stand as verified above.

## Post-verification state

- HEAD `9932b613`; working tree contained only the known stray untracked file `ER-01-RC-FCP-01-AGGREGATE-STRATEGY-ALL.md` (left untracked, never committed).
- XM8 manifest unmodified (`c29c6aeb…`, 397 entries); interim ledger current; all 9 rows clean.
- D1–D14 and `WS3-DESIGN-PACKAGE-CONSOLIDATED-DIGEST-01.md` untouched (instrument §18).
- No standing pause altered; WS-3 implementation not opened; WS-5 not opened; no remote push.
