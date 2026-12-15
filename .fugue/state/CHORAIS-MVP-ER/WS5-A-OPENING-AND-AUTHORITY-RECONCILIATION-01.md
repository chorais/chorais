# WS5-A-OPENING-AND-AUTHORITY-RECONCILIATION-01

## Gate WS5-A0 Opening Verification — Opening Baseline (A-D1) and Certified-Surface Request (A-D2)

| Field | Value |
| --- | --- |
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01.md`) |
| Parent scope | AUTHORITY-CHORAIS-MVP-ER-01-WS5-SCOPE-AND-PHASE-BOUNDARY-01 (recorded verbatim, same directory) |
| Programme / Tranche / Phase | Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 (OPEN AND ACTIVE) / WS5-A Single-Persona Realisation |
| Record class | Working-State record (`.fugue/state/CHORAIS-MVP-ER/`) per commission §17 and the C-2 evidence-location determination; consolidating precedent: WS5-ASSESSMENT-DELIVERABLES-01 |
| Executor / Authority | Zed / figurativelycthulhu |
| Date | 2026-12-15 |
| Baseline | Chorais main `cbbe3e07` (recording commit for both WS5-A instruments) |
| Posture | Opening verification per commission §2/§3. **Behavioural implementation remains STOPPED** pending the narrow persona-dispatch certified-surface Authority act (§4). No certified surface modified. No pause lifted. No remote push. |

---

## 1. Repository HEAD and working-tree state (§3 item 1)

- HEAD: `cbbe3e07` — "governance(ws5): WS-5 SCOPE RATIFIED AND WS5-A COMMISSIONED…" (recording of both WS5-A instruments). Prior: `136cc477` (WS5-D1..D12 deliverables), `03d5e6fc` (WS-5 opening recording).
- Working tree: tracked governance/code paths clean. Pre-existing untracked strays at repo root are NOT touched and NOT committed by WS5-A: `chord-test-all-run.log`, `chord-test-all-failures.json`, `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/…AGGREGATE-STRATEGY-ALL.md`, and pre-existing `chorais/web/static/` build deletions/additions. These predate WS5-A and remain outside every WS5-A population.
- No `.fugue/work/` population created or to be created for WS5-A (commission §17; FM-M8).

## 2. Tranche state (§3 item 2)

CHORAIS-MVP-ER-01 **OPEN AND ACTIVE** (`.fugue/state/CHORAIS-MVP-ER/active-tranche.md`). WS-1/WS-3/WS-4 CLOSED; WS-5 OPEN FOR ASSESSMENT AND PLANNING with scope ratified; WS5-A commissioned upon issue (recorded `cbbe3e07`); WS5-B NOT OPENED; WS-6 NOT OPENED; ECOS-F:17 unaffected.

## 3. WS-1/WS-3/WS-4 accepted baselines (§3 item 3)

| Workstream | Baseline evidence |
| --- | --- |
| WS-1 | `workstreams/WS-1/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/COMMISSION.md` (CS-B preserved + A-2 bridge extension, :855; :166-184); readiness package `READINESS-PACKAGE.md` (AC-01..20 satisfied; D7 exclusion register) |
| WS-3 | `workstreams/WS-3/…` closure and acceptance records; WS3-C8B-01..10 binding contract (no second resolver); WS3-D final acceptance (all R4) |
| WS-4 | `workstreams/WS-4/…` acceptance :359 (R4 concurrency as WS-5 substrate) and closure confirmation |

## 4. Thirteen standing pauses reconciled (§3 item 4)

Authoritative enumeration: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md` — all 13 RETAIN; none lifted or narrowed by the scoping determination (§8) or this opening.

WS5-A-relevant pauses and their WS5-A boundary:

| # | Pause | WS5-A boundary |
| --- | --- | --- |
| 1 | ADR-RX-01 cluster cognition/handoff | Disjointness demonstrated in §5; cluster machinery untouched |
| 2 | Post-closure cluster execution/activation/unfencing | Same disjointness; no cluster activation |
| 3 | XM8 freeze discipline | Pin status verified §7; drift expected on pinned surfaces → separate re-freeze request prepared at implementation gates; no automatic re-pin |
| 4 | HITL-3 reference-corpus sentinel | Grammar/parser invariance (§10) keeps the sentinel structurally green; T9 gate |
| 6 | Certified-surface authority requirement | Narrow request prepared in §8 (A-D2); act required before behavioural implementation |
| 7 | Deterministic-path byte-identity | Persona dispatch must stay inside determinism/replay contracts (PA-19/PA-20, T11) |
| 9 | Protected-area rules | No `docs/` edits before acceptance; designators updated additively at acceptance (§16) |

Untouched by WS5-A scope: #5 (consensus/arbitration — WS-6), #8 (federated API), #10 (SD-1 PostgreSQL), #11 (TA-01 D-7), #12 (ADR-0137 snapshot), #13 (IA-01 concurrency).

## 5. Disjointness from cluster cognition under pauses #1/#2 (§3 item 5) — DEMONSTRATED

WS5-A permitted modification population (design, subject to the certified-surface act):

- `chord/ir/effective_builder.py` — authored PersonaIR carriage (persona-kind sites :1144, :1344, :2081)
- `chorais/runtime/scena_executor.py` — replace synthetic PersonaIR construction (:776-783); authored-identity provenance (:970-978)
- `chorais/runtime/stage_executor.py` — persona stage-kind dispatch → delegate to PersonaExecutor (:458-480)
- `chorais/runtime/scena_persona_builder.py` — persona build integration
- Admission wiring on the new dispatch path (invocation of the existing `admission_runtime.py` machinery)

Cluster surfaces explicitly OUTSIDE the WS5-A population (untouched): `chorais/runtime/cluster_executor.py`, all cluster cognition/config grammar sections (`clusterCognitionDecl`, `clusterCognitionBody`, `chorais/scena/ast.py:520-548` cluster behaviour), consensus/O-R10 machinery, orchestration delegation, ADR-RX-01 handoff machinery. WS5-A scope A-01..A-12 contains no cluster capability; the scoping determination §7 excludes cluster cognition and consensus. **Disjointness holds by construction and will be enforced by an explicit do-not-touch register at implementation.**

## 6. D-REQ-1 status verification (§3 item 9; scoping §9; commission §15) — CURRENCY CORRECTION RECOMMENDATION

**Finding: D-REQ-1's outstanding obligations are SATISFIED by the accepted WS-3 consolidated re-freeze. The assessment's OPEN classification is stale.**

Evidence chain (all authoritative):

1. Accepted execution record: `workstreams/WS-3/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/` + gate record at `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` §"CONSOLIDATED WS-3 RE-FREEZE GATE RECORD (2026-12-15) — EXECUTED, LOCKDOWN GREEN" under `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01`; XM8-AC-01..12 **12/12 PASS**.
2. The re-freeze executed **18 digest re-pins + one membership addition** (membership 397→398), including exactly the D-REQ-1 populations: Row 6 `tests/golden/errors/ir_error.chord` (`15f1e03b…` → `89c15117…`), Row 8 `tests/golden/errors/validation_error.chord` (`ac96e0bf…` → `583ab009…`), Row 5 `tests/fixtures/mvp/golden_artifact_fingerprints.json` (→ `9f26bc98…`).
3. Supersession note 1 of the gate record (verbatim): *"this consolidated re-freeze supersedes and completes the deferred six-entry re-freeze population of AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01 (A1–A4 runtime/parser files, B1–B2 golden-error fixtures); all six paths are re-pinned at their final post-WS-3 digests above, and the act's recorded stop at §4.3 is resolved by this execution."* Both §4.3 blockers are also resolved in evidence: the fingerprint pin was re-pinned (Row 5) and the dark-named module population ran 755/0 green at the gate.
4. **Live verification performed by this opening (2026-12-15)**: manifest `tests/fixtures/mvp/lockdown_manifest.json` digest recomputed = `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` (matches the accepted post-freeze digest); 398 pinned files; **0 drifted, 0 missing**; B1/B2 on-disk digests match their pins exactly.

**Recommendation to the Authority (currency correction)**: record D-REQ-1 as **SATISFIED** by the accepted WS-3 consolidated re-freeze, superseding the six-entry act's stop, per scoping §9 ("the assessment's OPEN classification SHALL NOT override a later accepted preservation determination"). **No administrative closure is performed by the Executor**; no additional re-pin is proposed. The active-tranche OPEN flag at `active-tranche.md:168` reflects the six-entry act's stop and is superseded in evidence; the Authority may direct its additive currency annotation.

## 7. XM8 manifest verification and WS5-A pin status (§3 item 8; §15)

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json` — status verified live (§6 item 4). Digest `0cb17142…`; membership 398; drift population zero. The WS-3 re-freeze remains the accepted baseline; `rebaseline.consolidated_ws3_refreeze` recorded in the manifest.
- Pin status of the planned WS5-A population (pin value = frozen pre-change baseline; on-disk all MATCH today):

| Surface | Pinned? | Frozen baseline (current pin) |
| --- | --- | --- |
| `chorais/runtime/persona_executor.py` | **PINNED** | `f0588c919332…` |
| `chorais/runtime/stage_executor.py` | **PINNED** | `86f6dd2a61ad…` |
| `chord/ir/effective_builder.py` | **PINNED** | `54cf3c6999a0…` |
| `chorais/runtime/runtime_classes.py` | **PINNED** | `050f1b1c64d2…` |
| `chord/parser/ast.py` | **PINNED** | `33b2fe43a95f…` |
| `chord/parser/generated/ChordParser.py` | **PINNED** | `dbaaa60f3ec6…` |
| `chord/parser/generated/ChordLexer.py` | **PINNED** | `cfc9c0c6e87c…` |
| `chord/parser/generated/ChordVisitor.py` | **PINNED** | `d75fff33c7a6…` |
| `chorais/runtime/scena_executor.py` | not pinned | — |
| `chorais/runtime/scena_persona_builder.py` | not pinned | — |
| `chorais/runtime/admission_runtime.py` | not pinned | — |
| `chorais/runtime/parallel_coordinator.py` | not pinned (deliberately) | — |
| `chord/grammar/Chord.g4`, `spec/chord.ebnf` | not pinned | — |

- Consequence: modifications to pinned surfaces (`stage_executor.py`, `effective_builder.py`, and any others touched) produce controlled, loud lockdown drift → attributable WS5-A drift ledger established at implementation (where authorised) → separate re-freeze request → re-freeze only under a specific Authority act. No automatic re-pin (commission §15). The parser-chain pins are expected to remain untouched under the no-grammar-change constraint.
- `locked_surfaces` (documentation_version, ebnf_version, grammar_version, ir_version, runtime_surface_version, scena_version, test_corpus_version, governance_metadata_version) — unchanged; no version bump authorised by this opening.

## 8. A-D2 — Certified-Surface Request (PREPARED; NOT GRANTED)

**Request**: a narrowly scoped certified-surface Authority act authorising the minimum WS5-A persona-dispatch bridge, per commission §4.

| Required element | Content |
| --- | --- |
| Exact files and functions | 1) `chorais/runtime/stage_executor.py` dispatch table (:458-480): persona stage-kind → delegate to PersonaExecutor; 2) `chorais/runtime/scena_executor.py` persona node construction (:776-783): authored PersonaIR carriage replacing synthetic construction; provenance nodes (:970-978) authored-identity attribution; 3) `chord/ir/effective_builder.py` persona-kind carriage (:1144, :1344, :2081) — carry authored PersonaIR fields through effective representation; 4) `chorais/runtime/scena_persona_builder.py` persona build integration; 5) admission wiring: invocation of the existing `admission_runtime.py` machinery from the new dispatch path (machinery itself unchanged; `admission_security_gate.py` untouched; frozen `_TOOL_CAPABILITY_IDS`/`capability_for_tool_id` untouched) |
| Original exclusion | CS-B excluded surface "persona/cluster dispatch" (WS-1 readiness D7 exclusion register, `workstreams/WS-1/AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01/READINESS-PACKAGE.md`; CS-B ratified per READINESS-PACKAGE.md:272; WS-1 commission :855 "PRESERVES the ratified CS-B exclusions, subject only to the explicitly enumerated A-2 bridge extension") |
| Proposed permitted modification | The minimum persona-dispatch bridge only: authored-persona carriage and stage-kind dispatch delegation to the existing PersonaExecutor. No inline cognition reimplementation; no registry-mediated reconstruction; no second engine/resolver/governance mechanism; no cluster-surface change; no provider-transport change; no WS-4 join-strategy change |
| Governance implications | Admission remains evaluated before execution (PA-12..PA-14); refused personas cannot publish output (PA-14); unsupported parallel persona rows remain fail-closed (PA-21); pauses #1/#2 disjointness maintained (§5) |
| Required tests | T1..T13 (commission §13); PA-01..PA-22; T1/T4/T5/T7 with actual canonical Chord execution; XM8 lockdown at implementation gates (T10); HITL-3 sentinel (T9) |
| Frozen-API implications | `chorais/runtime/api_freeze_manifest.json` (7 entries) untouched; `locked_surfaces` version values unchanged; frozen provider literals untouched; real transport remains Default OFF (PA-11) |
| Rollback requirements | Single-commit revert of the bridge; pinned-surface restoration from recorded pre-change digests (§7 table); manifest restore from pre-edit copy if a re-freeze has occurred; drift ledger reversal |

This request is returned for the separate Authority act. **No excluded surface is modified before that act** (commission §2/§4; stop condition 1). Pause #6 is not lifted by the commission or by this request.

## 9. Supported cognition-authoring vocabulary (§3 item 10; groundwork for A-D4)

Authoritative grammar (`chord/grammar/Chord.g4`, digest-recorded §10):

- `personaCognitionField` (26 authored fields): description, profile, reasoningModality, cognitivePriorities, weightingPreferences, temperament, signatureHierarchy, composability, weights, inheritanceRules, governanceBoundaries, interactionRights, epistemicOperations, consensusBehaviour, aggregationModes, quantitativeCapabilities, transformationRules, authorityModel, behaviourModes, signals, hooks, memory, metadataRequirements, metadataPropagation, ioSchema, ioMultiplicity.
- `personaConfigField`: profile, useProfile, identity, governance, compatibility, ioMultiplicity, metadataRequirements, metadataPropagation, ioSchema, hooks, signals, memory.
- `personaSection`: COGNITION, CONFIG, INHERITANCE, VISIBILITY, IMPORTS, USES, OVERRIDES, CAPABILITIES.

Contract posture per commission §6: existing-authored vs runtime-consumed vs requires-mapping vs unsupported vs provider-specific classification is the first design deliverable (A-D4); **no unsupported provider or model key is treated as authorable**; where existing syntax cannot express a required value, the smallest language extension is proposed and returned for adjudication — **no grammar or parser change is authorised** (no language extension is anticipated from current evidence; T13 verifies).

## 10. Grammar and parser invariance (§3 item 11; T13)

Current digests recorded as the WS5-A invariance baseline (all parser-chain files additionally XM8-pinned and matching, §7):

```
dfbcfd7358b8f08cb6a79ff49e27e6bca380dde3893c458e9706bfa833bd006f  spec/chord.ebnf
bdd3f55794ba7a32f5930f6e351f4d0b01485b21bd8d7dc2e61f791d2454789f  chord/grammar/Chord.g4
33b2fe43a95f4a262eedbd02e3eb70ee15310566539da2252b822e95993e224b  chord/parser/ast.py
cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25  chord/parser/generated/ChordLexer.py
dbaaa60f3ec61bcce4f8f73f903dd7206a78b15d084cbf8300e8adfb82513419  chord/parser/generated/ChordParser.py
d75fff33c7a6294f0f9a8e63da1e38f3fcbe63bcf3da5f3e127d721d9174d7dc  chord/parser/generated/ChordVisitor.py
```

The assessment (WS5-D4 §4.4) established that persona stage-kind carriage already exists in the language layers; WS5-A anticipates **zero grammar/parser modification**. If implementation discovers a need, commission stop condition 2 applies and the work returns to the Authority.

## 11. Regression and persona-test baselines (§3 item 12)

- Most recent authoritative battery (WS-3 consolidated re-freeze gate record, 2026-12-14/15): unit regression 10,541/12/0; sanity **141/141** (`scripts/chord-sanity-all`); WS3 conformance 238/46; XM8 lockdown post-freeze **0 failed / 3 passed / 404 subtests — fully green**; golden-named population 740/1 (single failure = ledgered RC-WS3C-3 accepted-as-drift test, unchanged); dark-named 755/0. These supersede earlier figures (e.g. the WS-1-era sanity 118/118) as the current reference.
- Persona machinery tests: 33 + 32 passed (read-only execution during the assessment).
- Full-suite reference: 18,523 tests / 39 pre-existing failures (2026-12-14, untracked repo-root log/JSON — not committed by WS5-A; a sanitised baseline record is committed at first WS5-A regression evidence).
- T12 regression criterion: no new unexplained failures vs these baselines.

## 12. Fugue evidence locations (§3 item 13)

- Session log: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` (established; in use).
- Working State: `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (in use).
- Test evidence: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` — designated and currently empty/non-existent; will be created additively at the first WS5-A evidence commit.
- Authority instruments: `.fugue/history/CHORAIS-MVP-ER/programme-history/` (both WS5-A instruments recorded `cbbe3e07`).
- No default `.fugue/work/` population (commission §17; FM-M8).

## 13. Gate WS5-A0 determination

| Commission §3 opening item | Result |
| --- | --- |
| HEAD / working-tree state | VERIFIED (§1) |
| Tranche OPEN | VERIFIED (§2) |
| WS-1/3/4 baselines | VERIFIED (§3) |
| Thirteen pauses reconciled | VERIFIED (§4) |
| Pause #1/#2 disjointness | DEMONSTRATED (§5) |
| Certified surfaces identified | COMPLETE (§8) |
| **Certified-surface Authority act** | **REQUEST PREPARED — ACT AWAITED** |
| XM8 manifest and protected-file digests | VERIFIED GREEN (§7) |
| D-REQ-1 status | VERIFIED — currency-correction recommendation returned (§6) |
| Cognition authoring vocabulary | ESTABLISHED (§9) |
| Grammar/parser invariance | BASELINE RECORDED (§10) |
| Regression/persona baselines | ESTABLISHED (§11) |
| Evidence locations | CONFIRMED (§12) |

**Gate status: WS5-A0 OPENING VERIFICATION COMPLETE — PASS PENDING THE NARROW PERSONA-DISPATCH CERTIFIED-SURFACE AUTHORITY ACT.** Per commission §3 ("If any required Authority decision remains unresolved, Zed SHALL stop the affected implementation activity"), **all behavioural implementation remains STOPPED** until that act is issued. No other Authority decision blocks WS5-A: D-REQ-1 is currency-corrected (§6), the XM8 re-freeze is an implementation-gate act with pre-change digests already recorded (§7), R-17 is phased per the scoping determination, and C-7b reconsideration is routed to WS5-B.

## 14. Stop-condition review (commission §20)

None triggered. In particular: no certified-surface modification attempted without approval (§8 request returned); no grammar/parser change anticipated or made (§10); no second engine/resolver (§8); no cluster implication (§5); governance admission preserved by design (§8); XM8 drift currently zero (§7); D-REQ-1 reconciled (§6); no standing pause prohibits the opening verification performed; the Working-State record location is the C-2-designated surface (§12).

## 15. Next steps

1. Authority issues (or declines/amends) the narrow persona-dispatch certified-surface act of §8.
2. Optionally, Authority records the D-REQ-1 currency correction (§6).
3. Upon the certified-surface act: behavioural implementation proceeds under gates WS5-A1..A11 with the §7 frozen baselines, the §10 invariance baseline and the §11 regression baselines; drift ledger and re-freeze request prepared at implementation gates; completion determination per commission §21 (Executor does not self-certify closure).

**End of WS5-A-OPENING-AND-AUTHORITY-RECONCILIATION-01.**
