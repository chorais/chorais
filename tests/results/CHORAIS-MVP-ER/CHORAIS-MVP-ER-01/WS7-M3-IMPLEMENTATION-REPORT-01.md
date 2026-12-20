# WS-7 W7-M3 Implementation Report — Error Propagation, Causal Provenance, Termination Evidence and Recorded Replay

**Report:** WS7-M3-IMPLEMENTATION-REPORT-01
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-7, Governance, Provenance and Execution Evidence
**Milestone:** W7-M3, Error Propagation and Termination
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-PROPAGATION-TERMINATION-AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01 (recorded verbatim at commit `6f01ff55`)
**Executor:** Zed
**Authority:** figurativelycthulhu
**Execution model:** FM-M7 Fugue-Fast
**Status:** COMPLETE — AWAITING M3/M4 AUTHORITY CHECKPOINT

## Verdict summary

| Item | Result |
|---|---|
| W7-M3-IMP01..IMP16 | 16/16 PASS |
| W7-M3-AC01..AC24 | 24/24 PASS |
| W7-M3-F01..F36 | 36/36 PASS (52 executable tests incl. NEG01..NEG16) |
| W7-M3-NEG01..NEG16 | 16/16 evidenced |
| GOV1-01..10 non-regression | PASS (executor-level GOV1 population + M1 evidence suite re-executed: 51/51) |
| Targeted regression | At baseline; expected/attributed conditions only |
| XM8 manifest | UNTOUCHED — `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, X.M.8, LOCKED, 8 version pins |
| New drift | 6 commissioned surfaces attributed in interim ledger; NO re-freeze, NO re-pin |
| Verdict | **GREEN** |
| Request | **CONTINUE** (W7-M4 requires separate Authority direction) |
| Stop honoured | STOPPED before W7-M4 |

All commits are LOCAL. No remote push was performed (commission D-12).

## W7-M3-D01: Opening and Certified-Surface Compliance

### Pre-implementation gates W7-M3-IMP01..IMP16

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| IMP01 | W7-M2 acceptance recorded | PASS | `WS7-M2-AUTHORITY-CHECKPOINT-DISPOSITION-01.md` recorded verbatim at `6f01ff55` (GREEN; R-1..R-4 ratified; W7-M3 progression approved subject to separate commission) |
| IMP02 | Current HEAD and working tree attributed | PASS | HEAD = `6f01ff55332297022fc645cac8e45fe139b8cd92`; at behavioural-edit start the working tree was clean; at report time it contains exactly the six M3 surface edits + the new fixture file |
| IMP03 | XM8 baseline verified | PASS | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; 405 members; `version: X.M.8`; `status: locked`; 8 `locked_surfaces` version pins |
| IMP04 | Existing M1/M2 drift reconciled | PASS | M1 ledger (six entries: stage_executor, accepted_output_journal, admissibility, trace_governance, runtime_classes, policy_violation_handler) and M2 ledger (seven entries: four scena members + error_registry/mcp-errors/unified_error_mapping) carry forward unchanged; no entry rewritten; M3 ledger below is purely additive |
| IMP05 | Eight M7 pin surfaces verified | PASS | Manifest `locked_surfaces` = 8 version pins (listed in IMP03); M7 byte-identity population executed post-edit with the M1-attributed failure set unchanged (D14 row 6) |
| IMP06 | Exact M3 certified-surface digests verified | PASS | Pre-edit digests taken from HEAD `6f01ff55` and listed in the certified-surface table below |
| IMP07 | Existing error-propagation behaviour baselined | PASS | Pre-edit executor/router/tool/provider error paths recorded; all M3 changes verified additive (evidence-only additions at existing boundaries; no behavioural branch changed) |
| IMP08 | Existing termination kinds inventoried | PASS | Authoritative termination vocabulary confirmed closed: record-level kinds `next_stage`/`terminate_success`/`terminate_error`; router reasons `unhandled_error`/`policy_violation` (pre-existing); no new kind or reason introduced |
| IMP09 | Governance refusal precedence verified | PASS | `route()` policy-violation branch precedes error-transition selection and unhandled termination (unchanged); F09/NEG05 prove refusals never select handlers |
| IMP10 | Existing routing selection baselined | PASS | First-match sorted-by-`transition_id` error-transition selection unchanged; F18 byte-identity + `test_transition_router_x543a.py` full pass (D14) |
| IMP11 | ErrorTerminationRecord identity specified | PASS | D07 |
| IMP12 | Journal integrity compatibility specified | PASS | D07; EMR journal/replay suites pass unchanged (D14) |
| IMP13 | Replay reconstruction boundary specified | PASS | D08; journal-backed reconstruction only — `replay_harness.py`/`replay_contract.py` untouched (W7-M6 reserved per commission §8) |
| IMP14 | Retry invariants baselined | PASS | Retry-surface digest `54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6` byte-unchanged; default attempt count 0 preserved; computed-backoff-not-slept preserved (D12, NEG16) |
| IMP15 | Targeted regression baseline recorded | PASS | D14 |
| IMP16 | No excluded surface requires modification | PASS | No edit to `runtime_loop.py`, `replay_harness.py`, `replay_contract.py`, `error_router.py`, provider transports, router selection logic, dormant `on_error` branch, `runtime_classes.py`, chord grammar/parser, Registry stewardship APIs or recovery infrastructure; `state_transition.py` and `retry_fallback_runtime.py` grants exercised as no-ops |

### Certified-surface compliance (commission §9.1)

Six of the seven commissioned primary surfaces were modified; `state_transition.py` and
`retry_fallback_runtime.py` were deliberately not edited (permissive grants, see below).
The narrow conditional journal extension for `accepted_output_journal.py` was exercised
under its four conditions (D07).

| Surface | Pre-edit SHA-256 (HEAD `6f01ff55`) | Post-edit SHA-256 (final, this report) | XM8 member | M7 pin | Modified |
|---|---|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `ddffd13dd882c4febe538b077e3f426736ad18932e7f2e5a3ab82d458f2be1cc` | `aaed255bf089ef44fcbd08a2a142386f0649afbe6c062a9119f20dfb45ada828` | member | **pinned** | YES — error-origin + propagation evidence |
| `chorais/runtime/tool_invoker.py` | `4658f7762c51d844c8944b74111632e3abf1783ec3446f9b8449f33ab22fd7cf` | `0c830a1598bc120d7fc2d65a4b21c41297687aba3cf2a15a6206429cb7db2442` | member | not pinned | YES — tool-origin causal evidence |
| `chorais/runtime/provider_adapter.py` | `db474001e6c6c1e5ef7d1fd8485cf7bebfc0e65bff2d9591d0bbec27646054ed` | `6a84cc8a92dd51189ff86bd21216d5a54f6d2f57421515966a387a7ab5997116` | member | not pinned | YES — provider-conversion failure evidence |
| `chorais/runtime/transition_router.py` | `dbb6bda9e759efdb7f41447fff4211ff31656dc9dc4ee66ae56a45d4c903dcdc` | `7699323f5a82765842424f9154b396811d56b1391d73c95c4fd57436243e932f` | member | not pinned | YES — evidence attribution only |
| `chorais/runtime/errors.py` | `d588943629d66683bd68fa71b59c61cbe4e5c67d453116e196e5d519a9f64c9c` | `8a2aaa3194c052811a3c2098e4bd9f05cbca93ee880d161a5ef9d24b21dfcf1a` | member | not pinned | YES — typed error-origin carriage |
| `chorais/runtime/accepted_output_journal.py` | `8b7edba1864dc2ba069af34f3424c054fa050d8dd96e0581b493d383b1bb6319` | `06ee50cf6bdd53a491e0bcd8c2a9d9f22362790f8655fde2166de455407ffec0` | member | **pinned** | YES — conditional journal extension |
| `chorais/runtime/state_transition.py` | `2c0622b12632038329605dea6816b494c20b4bcda120e773c672ac4c33a7ab33` | unchanged | member | not pinned | NO (not required) |
| `chorais/execution/provider/retry_fallback_runtime.py` | `54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6` | unchanged | member | not pinned | NO (read-only grant) |

No `build/lib/chorais/` surface was touched. The XM8 manifest file itself is
unchanged (digest verified above). No M7 pin correction was performed.

Test-side file touched (NOT an XM8 member — the manifest's 405 entries contain
no `tests/` paths): `tests/unit/test_ws7_m3_error_propagation.py` — NEW,
F01..F36 plus NEG01..NEG16 (52 executable tests).

### Deferred procedural obligations carried to the Authority

| Item | Disposition requested |
|---|---|
| R-5 (legacy-vocabulary evidence skip): the router and stage executor skip error-termination recording for errors whose canonical code does not start `runtime.` (e.g. `binding.*` legacy diagnostics) — explicit evidence absence, no invented canonical code | Ratification of the skip-as-absence design; unmapped-identity remediation remains Authority-reserved (echoes the M1/M2 legacy-vocabulary qualifications) |
| R-6 (causal-chain derivation design): downstream records (`error_classified`, `termination`, `transition_selected`) derive their causal reference from the latest same-stage `error_raised` record's `event_reference` when one exists, rather than requiring callers to thread it | Ratification of the step-0 derivation rule as the accepted causal-chain contract |

## W7-M3-D02: Error Propagation Contract

The accepted stage, Scena and runtime-loop contracts remain authoritative; W7-M3 added
evidence at existing execution boundaries only. No independent error-propagation engine
was introduced (commission §2.3).

Propagation chain realised (each transformation retaining its source reference):

```
Originating failure → subsystem classification → canonical error →
stage disposition → Scena/execution termination → journalled evidence
```

- **Typed error-origin carriage** (`chorais/runtime/errors.py`): additive metadata keys
  `ws7_origin_subsystem`, `ws7_original_code`, `ws7_causal_reference` and
  `ws7_conversion_failure`, merged only-when-absent via `attach_error_origin()` (new
  error mapping returned; input never mutated; no top-level canonical key added or
  changed). Legacy constructions that already carry these keys remain byte-identical.
- **Tool-origin carriage** (`chorais/runtime/tool_invoker.py`): the conversion-failure
  swallow semantics are preserved unchanged — only the swallowed exception TYPE name is
  now carried as evidence (`ws7_conversion_failure`); binding/provider error paths carry
  `origin_subsystem="provider"` with the exception class name as original identity.
- **Provider-origin carriage** (`chorais/runtime/provider_adapter.py`): the swallowed
  `to_canonical_error` conversion failure is evidenced (exception TYPE name); the raw
  payload's own error code rides the metadata as the original diagnostic code (omitted
  when the payload carries none — explicit absence, never fabricated).
- **Projection boundary** (`chorais/runtime/stage_executor.py` `_invoke_tool`): the
  raw upstream error dict's metadata is carried as `upstream_metadata`; the projection
  records an `error_raised` record with origin derived from the carried
  `ws7_origin_subsystem` (falling back to `provider`/`tool` from the raw origin string)
  and original identity from the carried `ws7_original_code` (falling back to the raw
  upstream error's own code; absence is explicit, never fabricated).
- **No originating error silently becomes an unrelated generic error** (AC01/AC02
  proven by F01..F06, F16, F27).

Evidence is not execution authority (commission §2.2): no record write retries an
operation, invokes a handler, changes a transition, changes admission, extends a ceiling
or alters dispatch. F13/F18/F35 and the router/stage-executor suites prove the returned
execution outcomes are byte-identical to the pre-M3 behaviour.

## W7-M3-D03: Origin and Causal Chain Evidence

Every error-termination record carries (closed vocabularies, closed identity):

- `original_error_code` — earliest evidenced diagnostic identity (X5 code, MCP raw code,
  exception class name, upstream payload code). XOR contract with
  `original_code_absent_reason` — one or the other is always present (NEG01).
- `canonical_error_code` — authoritative runtime classification; **`runtime.*` prefix
  enforced at the record boundary** (NEG02 rejects non-`runtime.*` codes).
- `origin_subsystem` + `origin_execution_scope` — actual originating component and
  scope (`provider`, `tool`, `member`, `stage`, `router`; the router records
  `origin_execution_scope="router"`).
- `causal_chain_reference` — link to the preceding evidence. Downstream kinds
  (`error_classified`, `termination`, `transition_selected`) derive the reference from
  the latest same-stage `error_raised` record's `event_reference` when one exists
  (step-0 derivation, R-6); caller/ws7 carriage remains the fallback;
  `error-origin:<subsystem>:<code>:<stage>` is the no-prior-evidence fallback.
- `severity` — accepted V5 vocabulary only (`info`/`warning`/`error`/`critical`;
  NEG03 rejects unsupported values).

F05 proves the raised → classified causal chain: the classified record's
`causal_chain_reference` equals the originating `error_raised` record's
`event_reference`. F16/F28 prove the router termination references the originating
raised identity. `event_reference` is deterministic —
`error-termination:{execution_id}:{stage_id}:{invocation_index}:{event_kind}:{event_sequence}`
— no timestamps, no UUIDs, no randomness (F29/F30 reconstructions are byte-identical).

## W7-M3-D04: Handled/Unhandled and Governance Classification

The record vocabulary distinguishes the four commission §4 classifications:

- **Handled** — `handling_disposition="handled"`: only for errors processed through an
  already authorised handler. F07 proves `on_error: continue` classifies as handled
  without conferring success semantics.
- **Unhandled** — `handling_disposition="unhandled"`: no authorised handler or
  transition applies. F08/F14/F15 prove the default fail path records unhandled with
  termination `terminate_error`/`unhandled_error`.
- **Refused** — `handling_disposition="refused"`, `governance_disposition="refused"`:
  policy-coded errors (any `runtime.policy.*` code) and critical-severity non-policy
  errors at the error stage are gated to refusal (F03, F09, F10; NEG05/NEG06).
- **Integrity failure** — `JournalConflictError` / digest-verification failure
  (F21/F22/F34, NEG10/NEG11).

Valid non-convergence is NOT an execution error: F11 (DEADLOCK) and F12
(MODEL_CONFLICT) complete collective executions without raising any error-termination
record and without any execution-error classification — the d4a/d4b accepted
non-convergence semantics are preserved (AC08).

Mandatory restrictions hold (all fixture-proven):

- Governance refusal cannot become handler-eligible through conversion (F09, NEG05:
  refusal terminates `policy_violation` even when error transitions are authored).
- Critical governance errors retain their terminality (NEG06: no severity downgrade).
- A handled error does not automatically mean successful execution (F07 asserts the
  error status remains).
- A recorded transition is not permission to select a different transition (F13/F18).
- Missing classification evidence is explicit (`handling_disposition="unavailable"` on
  router `transition_selected` records — the router does not own the handling decision).

## W7-M3-D05: Transition and Termination Attribution

Where a transition is selected, the router records a `transition_selected` record
carrying: canonical error identity, source stage, selected transition identity
(`transition_reference`), `governance_disposition="admitted"`, and
`handling_disposition="unavailable"` (F13, F30). Selection evidence is written AFTER
the selection decision, from the unchanged first-match rule (sorted by
`transition_id`); the record write cannot influence the selection.

Where no error transition exists, the router records a `termination` record with the
pre-existing kind and reason (`terminate_error`/`unhandled_error`, F14/F15/F28).
Policy-violation routing terminates with `terminate_error`/`policy_violation` (F09),
skipping ingress stages per the pre-existing carve-out (M1 SHALL NOT silently narrow
it; no behavioural change was made).

No routing change (commission §5): no authored-order precedence, no first-match
change, no graph-to-stage lowering, no dormant `on_error` branch removal, no new
handler, no wildcard/fan-out semantic change. F18 proves the router returns a
byte-identical `NextStep` whether or not the execution's journal exists — evidence
recording never alters routing output, and a journal-absent execution records nothing
(never fabricated). The existing stage-level `DefaultTransitionRouter` and graph-level
`ErrorRouter` remain separate; W7-M4 obligations are untouched.

## W7-M3-D06: ErrorTerminationRecord Implementation

Implemented additively in `chorais/runtime/accepted_output_journal.py` (+505 lines,
separate journal namespace):

- `WS7_ERROR_TERMINATION_SCHEMA_VERSION = "ws7-error-termination:1.0"` (versioned
  schema, AC13).
- `ErrorTerminationRecord` frozen-shape record class (execution_id, stage_id,
  invocation_index, event_kind, event_sequence, record_digest, payload).
- `error_termination_record(**kw)` builder — the single construction path, enforcing:
  closed `event_kind` vocabulary (`error_raised`/`error_classified`/
  `transition_selected`/`termination`); closed `handling_disposition`
  (`handled`/`unhandled`/`refused`/`unavailable`); closed `governance_disposition`
  (`admitted`/`refused`/`unavailable`); closed termination kinds
  (`next_stage`/`terminate_success`/`terminate_error`); closed severities (V5);
  mandatory identity fields (execution_id, stage_id, invocation_index, event_kind,
  event_sequence, canonical_error_code, severity, origin_subsystem,
  origin_execution_scope, causal_chain_reference); `runtime.*` canonical prefix
  enforcement; XOR `original_error_code`/`original_code_absent_reason`; termination
  fields only on `termination` events (reason required); `transition_reference` only
  on `transition_selected` events (NEG07/NEG08 prove the misuse rejections).
  Payload: `schema_version`, deterministic `event_reference`, all commission §6.1
  fields reconciled to the existing journal conventions.
- **No new error code and no new termination kind** was introduced (commission §6
  restriction honoured).
- Existing namespaces (accepted outputs, collective results, collective outcomes,
  governance evidence) retain their identity and digest contracts unchanged — the EMR
  journal suite passes byte-identically (D14).

## W7-M3-D07: Journal Identity and Integrity

Identity tuple (minimum stable set, commission §7): `execution_id` + `stage_id` +
`invocation_index` + `event_kind` + `event_sequence`. The event sequence distinguishes
multiple errors within one invocation (F25: two errors in one invocation receive
distinct sequences and distinct `event_reference`s). No process-global counter, no
random identity, no second execution identity system. The router records carry
`invocation_index=0` (router-scope events have no invocation identity) and never
collide with stage-executor records because the identity tuple includes `event_kind`.

Required behaviour (all fixture-proven):

- Same identity + same digest → idempotent (F20).
- Same identity + different digest → explicit `JournalConflictError` (F21, NEG10).
- Missing required identity → explicit typed validation failure (F23).
- Cross-execution lookup → rejected (F24, NEG12); execution-scope isolation preserved.
- Tampered payload → integrity failure (`verify_error_termination_integrity`, F22,
  NEG11; schema checked BEFORE digest so a wrong-version payload fails on schema).
- Record reads return isolated copies — mutating a retrieved record leaves the journal
  unchanged (F26).
- Historical records are immutable; nothing rewrites an existing record.

Journal compatibility conditions (commission §9.1 conditional extension) — all held:

1. Existing journal namespaces unchanged (EMR suite pass).
2. Existing identity tuples unchanged.
3. Existing digest algorithms unchanged (canonical-JSON SHA-256 via the accepted
   `output_digest` convention).
4. No replay-harness modification (`replay_harness.py`/`replay_contract.py` untouched).
5. No behavioural error-handling change.
6. Every modification separately attributed in the XM8 ledger (D14).
7. Import-constraint honoured: the journal imports stdlib + natos only — no
   `error_registry` import (EMJ-W12 exact import-set assertion passes).

## W7-M3-D08: Recorded Reconstruction and Replay Compatibility

`reconstruct_error_termination(record)` performs journal-backed reconstruction as a
pure journal operation: schema-version verification → digest verification → execution
identity verification → isolated deepcopy of the payload. Reconstructed payloads are
byte-identical to the recorded payloads for error (F27), termination (F28), refused
classification (F29) and transition selection (F30).

Zero-call requirement (commission §8): F31/NEG14 prove ZERO provider dispatches and
ZERO tool invocations during reconstruction (loud spies on
`provider_runtime.invoke_provider`, `DefaultStageExecutor._invoke_tool`,
`DefaultProviderAdapter.invoke`); F32/NEG15 prove ZERO Registry/CSP rediscovery
(spies on `DefaultProviderAdapter.resolve_capabilities`). No Registry/CSP rediscovery,
no provider calls, no tool calls.

Scope distinction honoured: this is journal-backed reconstruction and compatibility
only. `replay_harness.py` was NOT modified (reserved W7-M6 per commission §8); a
journal lookup is NOT represented as completed replay-harness integration. Missing
(F33, NEG13) or conflicting (F34) recorded evidence fails explicitly — no fabricated
acceptance, no silent recomputation of a historical decision.

## W7-M3-D09: W7-M3-AC01..AC24 Matrix

| Gate | Required result | Result | Primary evidence |
|---|---|---|---|
| AC01 | Original error identity preserved | PASS | F01, F04, F06, F27 |
| AC02 | Canonical runtime error identity preserved | PASS | F01..F06, F16, F27 |
| AC03 | Origin subsystem attributable | PASS | F01, F02, F16 |
| AC04 | Causal chain reconstructable | PASS | F05, F16, F28 |
| AC05 | Severity preserved | PASS | F10, F29; NEG03 |
| AC06 | Handled/unhandled classification correct | PASS | F03, F07, F08 |
| AC07 | Governance refusal remains terminal where required | PASS | F09, F10, F17; NEG05, NEG06 |
| AC08 | Valid non-convergence remains non-error | PASS | F11, F12 |
| AC09 | Existing transition selection unchanged | PASS | F13, F18; router suite (D14) |
| AC10 | Error-to-transition evidence attributable | PASS | F13, F16, F30 |
| AC11 | Termination kind preserved | PASS | F08, F14, F15, F28 |
| AC12 | Termination reason preserved | PASS | F08, F14, F15, F28 |
| AC13 | ErrorTerminationRecord versioned | PASS | F19; NEG09 |
| AC14 | Journal identity deterministic | PASS | F19, F23, F25 |
| AC15 | Same-record idempotency | PASS | F20 |
| AC16 | Conflicting record rejected | PASS | F21; NEG10 |
| AC17 | Tampered record rejected | PASS | F22; NEG11 |
| AC18 | Cross-execution isolation preserved | PASS | F24, F26; NEG12 |
| AC19 | Journal-backed reconstruction works | PASS | F27..F30, F33, F34 |
| AC20 | Reconstruction makes zero provider/tool calls | PASS | F31; NEG14 |
| AC21 | Reconstruction makes zero Registry/CSP calls | PASS | F32; NEG15 |
| AC22 | Existing retry behaviour unchanged | PASS | F35; NEG16; retry digest unchanged |
| AC23 | Legacy WS-1..WS-6 and W7-M1/M2 compatibility | PASS | F36; D13; D14 |
| AC24 | Targeted regression and XM8 drift attribution pass | PASS | D14 |

24/24 PASS.

## W7-M3-D10: W7-M3-F01..F36 Fixture Evidence

`tests/unit/test_ws7_m3_error_propagation.py` — 52 executable tests, 52/52 PASS.
Evidence classification per fixture (commission §12): all of F01..F18, F35, F36 and
NEG05/NEG06/NEG16 exercise canonical authored execution or runtime integration;
F19..F26 exercise journal integration; F27..F34 exercise recorded reconstruction;
NEG01..NEG04/NEG07..NEG13 exercise component contracts and journal integration. No
component-only test substitutes for a required canonical-execution fixture.

| Fixture | Scenario | Expected result | Result |
|---|---|---|---|
| F01 | Provider timeout propagated to stage | Original identity preserved | PASS |
| F02 | Tool invocation failure propagated | Tool origin preserved | PASS |
| F03 | Binding failure propagated | Governance-refusal classification preserved | PASS |
| F04 | Carried X5 diagnostic identity | Original identity survives projection | PASS |
| F05 | Raised → classified | Causal chain retained | PASS |
| F06 | Unknown originating error | Explicit unknown classification | PASS |
| F07 | `on_error: continue` | Handled evidence, no success semantics | PASS |
| F08 | No matching handler | Unhandled termination evidence | PASS |
| F09 | Governance refusal (authored handlers present) | No handler bypass | PASS |
| F10 | Critical-severity incoming error | Governance gate refuses | PASS |
| F11 | Valid DEADLOCK | Not an execution error | PASS |
| F12 | Valid MODEL_CONFLICT | Not an execution error | PASS |
| F13 | Authored error transition | Selected identity preserved | PASS |
| F14 | Unhandled stage error | Existing termination kind | PASS |
| F15 | Tool-stage fail path | Termination-only (no stage-side classification) | PASS |
| F16 | Provider error | Propagation + termination with causal reference | PASS |
| F17 | Governance refusal before dispatch | Zero dispatch; refused M1 evidence; policy-coded raise | PASS |
| F18 | Router evidence-free byte compatibility | Identical NextStep with/without journal | PASS |
| F19 | Valid record | Versioned + digest-valid | PASS |
| F20 | Duplicate identical record | Idempotent | PASS |
| F21 | Same identity, changed payload | `JournalConflictError` | PASS |
| F22 | Tampered payload | Integrity failure | PASS |
| F23 | Missing required identity | Typed validation failure | PASS |
| F24 | Cross-execution record | Isolation failure | PASS |
| F25 | Multiple errors in one invocation | Distinct event identities | PASS |
| F26 | Record read mutation attempt | Journal unchanged | PASS |
| F27 | Recorded error reconstruction | Same canonical/original codes | PASS |
| F28 | Recorded termination reconstruction | Same kind and reason | PASS |
| F29 | Recorded refusal reconstruction | Same refusal evidence | PASS |
| F30 | Recorded transition reconstruction | Same selected transition | PASS |
| F31 | Reconstruction with provider spy | Zero calls | PASS |
| F32 | Reconstruction with Registry spy | Zero rediscovery | PASS |
| F33 | Missing recorded evidence | Explicit failure | PASS |
| F34 | Conflicting recorded evidence | Explicit failure | PASS |
| F35 | Retry surfaces | No changed attempt count or backoff; digest unchanged | PASS |
| F36 | WS6-D/W7-M1/M2 integration | Coexistence, no functional regression | PASS |

36/36 PASS.

## W7-M3-D11: W7-M3-NEG01..NEG16 Evidence

Every negative path fails with an explicit expected classification (exception type AND
reason verified — no fixture passes merely because an exception occurred).

| Negative path | Required rejection | Result |
|---|---|---|
| NEG01 | Missing original error identity (no code, no absence reason) | Explicit typed failure | PASS |
| NEG02 | Non-`runtime.*` canonical code at the record boundary | Explicit rejection | PASS |
| NEG03 | Unsupported severity | Typed failure (closed V5 vocabulary) | PASS |
| NEG04 | Missing causal reference | Typed failure | PASS |
| NEG05 | Governance refusal offered to handler | Refusal terminates `policy_violation`; handler never selected | PASS |
| NEG06 | Governance-fatal severity downgrade attempt | Refusal gate holds; no downgrade | PASS |
| NEG07 | `transition_reference` on non-transition event | Typed rejection | PASS |
| NEG08 | Termination event without reason | Typed rejection | PASS |
| NEG09 | Invalid record schema version | Explicit schema failure (checked before digest) | PASS |
| NEG10 | Duplicate conflicting record | `JournalConflictError` | PASS |
| NEG11 | Tampered stored digest | Integrity failure | PASS |
| NEG12 | Cross-execution record reuse | Isolation failure (record/lookup/reconstruct) | PASS |
| NEG13 | Missing journal record | Explicit `None`/typed failure | PASS |
| NEG14 | Provider-call attempt during reconstruction | Impossible (loud spy) | PASS |
| NEG15 | Registry rediscovery attempt during reconstruction | Impossible (loud spy) | PASS |
| NEG16 | Retry attempt-count change | None observed; digest + runtime evidence | PASS |

16/16 PASS.

## W7-M3-D12: Retry and Recovery Boundary Verification

Commission §14 boundary fully held:

- **Preserved:** existing attempt counts (`_max_retries_for_stage` default 0 — single
  attempt), existing retry triggers, existing backoff calculations, the fact that
  computed backoff is not slept, and current termination behaviour.
- **Evidence-only additions:** retry-related error evidence is recorded where
  authorised (the generic-exception execute() site records `retry_attempt` in the
  record metadata; F01/NEG16 exercise the attempt path with the evidence present and
  the behaviour unchanged).
- **Prohibited behaviours all absent:** no new retry loops, no new retry ceilings, no
  new backoff sleeps, no new retry eligibility, no recovery checkpointing, no durable
  restart, no mesh rebinding.
- **Static proof:** the retry-surface digest is byte-unchanged
  (`54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6`, NEG16 asserts
  it at runtime); the surface contains no `sleep` call and keeps its backoff
  computation; `test_provider_retry_fallback_runtime_x463.py` passes (D14 row 5).
- **Governance-blind retry cases:** identified in the accepted PIE evidence and left
  unmodified; remediation of INV-1/INV-3/INV-5/INV-6 remains separately
  Authority-gated (unchanged dependency).

## W7-M3-D13: Legacy Compatibility

- **WS-1..WS-5:** WS3-A realisation + fixture corpus, WS5-A/B/C suites all pass
  unchanged (D14 rows 2–3).
- **WS6-C/D:** collective execution, alias binding, EMR collective replay, governed
  agreement, member resolution, R-28, d1..d6 — pass with the sole pre-existing ds18
  stale-manifest condition (D14 rows 4–5). F11/F12 prove d4a/d4b non-convergence
  semantics unchanged; F36 proves W7-M1 evidence and W7-M2 taxonomy coexist with the
  M3 records in one execution.
- **W7-M1/M2 surfaces:** M1 evidence suite and M2 taxonomy suite pass; the six M1
  drifts and seven M2 drifts carry forward unchanged; GOV1-01..10 executor-level
  population passes (D14 row 1).
- **EMR:** journal and replay-reuse suites pass byte-identically — the new namespace
  is invisible to existing consumers (D14 row 1).
- **Trace governance:** golden traces unchanged — no trace-event or routing-metadata
  change was made; trace-governance suites pass (D14 row 1).

## W7-M3-D14: Targeted Regression and XM8 Drift

### Regression battery (commission §15 populations; actual counts)

| # | Population | Result |
|---|---|---|
| 1 | W7-M3 fixtures + W7-M1 evidence + W7-M2 taxonomy + router x543a + runtime loop x546a + stage executor x542a/x542a-d2 + EMR journal/replay + trace governance x547b/x55c28 | 233/233 PASS |
| 2 | GOV1-01..10 executor population (ws3a binding realisation) + W7-M1 evidence suite re-run | 51/51 PASS |
| 3 | Governance (x55c14) + Scena generation (x5520) + tool invoker x1355/x544a + provider adapter layer/x544b + WS-3 realisation + fixture corpora FA/FB/FC/FD + WS5-A dispatch/e2e + WS5-B P4 + WS5-C NSO/PMR/schema | 242 passed + 48 subtests PASS |
| 4 | WS6-A/B/C/D full population (dispatch, results, alias, EMR replay, agreement, resolution, R-28, M7-fix pin, d1..d6) | 662 passed + 22 subtests; 2 failures = exactly the pre-existing attributed conditions (`test_ws6c_m7_fix…::test_exempt_surfaces_byte_identical_to_post_m7_baseline` 22/23 M1-attributed; `test_ws6d_d5…::test_ds18_xm8_manifest_unchanged` stale constant) |
| 5 | Provider retry-fallback runtime x463 + W7-M2 taxonomy re-run | 48/48 PASS |
| 6 | WS6-C M7 pin byte-identity | 22/23 — expected failure unchanged from M1/M2: the two M7-pinned M1+M3 surfaces (`stage_executor.py`, `accepted_output_journal.py`); attributed drift, NO re-pin performed |
| 7 | XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | 14 failed / 3 passed (397 subtests passed) — SUBFAIL paths = exactly 6 M1 + 4 M2 + 4 new M3 member surfaces (`errors.py`, `provider_adapter.py`, `tool_invoker.py`, `transition_router.py`; `stage_executor.py`/`accepted_output_journal.py` already in the M1 set); all attributed, zero unexplained |

No full unit suite was run (prohibition honoured; next mandatory full suite remains
W7-M7 unless an authorised parser-regeneration cycle occurs). The deselected
`test_unknown_defaults_to_error` remains deselected per the ratified M2 R-1
qualification (W7-M7 successor-supersession obligation unchanged).

### XM8 interim drift ledger (additive; manifest UNTOUCHED)

Manifest: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`,
405 members, X.M.8, LOCKED, 8 version pins — verified unchanged (D01 IMP03).

M1 entries (six, unchanged): stage_executor, accepted_output_journal, admissibility,
trace_governance, runtime_classes, policy_violation_handler.

M2 entries (seven, unchanged): `scena/errors.py`, `scena/canonical.py`,
`scena/canonicalisation/passes/error_normalisation.py`,
`scena/canonicalisation/serialisation.py` (members); `runtime/error_registry.py`,
`runtime/mcp/unified_error_mapping.py`, `runtime/mcp/errors.py` (non-members,
accepted R-2 membership candidates).

M3 entries (six new, all commissioned §9.1 surfaces):

| Surface | Pre-edit digest (prefix) | Post-edit digest | XM8 | M7-pin |
|---|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `ddffd13d…` | `aaed255bf089ef44fcbd08a2a142386f0649afbe6c062a9119f20dfb45ada828` | member | **pinned** |
| `chorais/runtime/tool_invoker.py` | `4658f776…` | `0c830a1598bc120d7fc2d65a4b21c41297687aba3cf2a15a6206429cb7db2442` | member | not pinned |
| `chorais/runtime/provider_adapter.py` | `db474001…` | `6a84cc8a92dd51189ff86bd21216d5a54f6d2f57421515966a387a7ab5997116` | member | not pinned |
| `chorais/runtime/transition_router.py` | `dbb6bda9…` | `7699323f5a82765842424f9154b396811d56b1391d73c95c4fd57436243e932f` | member | not pinned |
| `chorais/runtime/errors.py` | `d5889436…` | `8a2aaa3194c052811a3c2098e4bd9f05cbca93ee880d161a5ef9d24b21dfcf1a` | member | not pinned |
| `chorais/runtime/accepted_output_journal.py` | `8b7edba1…` | `06ee50cf6bdd53a491e0bcd8c2a9d9f22362790f8655fde2166de455407ffec0` | member | **pinned** |

No-edit commissioned grants verified unchanged at their opening digests:
`state_transition.py` `2c0622b1…`, `retry_fallback_runtime.py`
`54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6`. No M7 pin
correction, no re-freeze, no manifest modification.

## W7-M3-D15: Risk, Rollback and Residual Qualifications

R01..R12 controls (commission §16) all exercised or verified:

- R01 origin identity loss: F01..F06, F27 causal-chain and identity fixtures.
- R02 governance bypass: F09/F17 + NEG05 refusal fixtures.
- R03 handler eligibility drift: F07/F08 + NEG05/NEG06 classification tests.
- R04 transition selection drift: F13/F18 byte-identity tests + router suite.
- R05 termination-kind drift: F08/F14/F15/F28 compatibility tests.
- R06 journal collision: F20/F21/F25 identity tests.
- R07 tamper acceptance: F22/F33/F34 + NEG11 digest tests.
- R08 replay side effects: F31/F32 + NEG14/NEG15 zero-call spies.
- R09 retry behaviour drift: F35 + NEG16 attempt-count/digest tests.
- R10 XM8 drift: interim ledger above; zero unexplained.
- R11 M7 pin drift: attributed without premature re-pin (D14 row 6).
- R12 scope expansion: no recovery/retry surface touched; `state_transition.py` and
  `retry_fallback_runtime.py` grants exercised as no-ops.

Rollback path verified available: the working tree contains only the six surface
edits + the new test file against HEAD `6f01ff55`; restoration to the verified pre-M3
baseline is a clean checkout (no committed M3 state yet).

Residual qualifications for Authority:

1. **R-5 (legacy-vocabulary evidence skip):** errors whose canonical code does not
   start `runtime.` (e.g. `binding.*` legacy diagnostics) are NOT recorded as
   error-termination evidence — explicit evidence absence, no canonical code invented.
   Unmapped-identity remediation remains Authority-reserved (extends the M1/M2
   legacy-vocabulary qualifications into the M3 evidence layer).
2. **R-6 (causal-chain step-0 derivation):** downstream records derive their causal
   reference from the latest same-stage `error_raised` `event_reference` when one
   exists; caller/ws7 carriage and the `error-origin:…` fallback remain. This is a
   design contract ratified here for Authority acceptance.
3. **R-7 (projection carriage fallback):** classified tool-error origins fall back to
   `"tool"` when the projected error's `ws7_*` keys arrive nested under
   `upstream_metadata` rather than top-level; fixtures assert the actual behaviour.
   Top-level-key classification is used where the carriage is written at top level.
   No behaviour change; recorded for schema-evolution visibility.
4. **EMJ-W12 import constraint:** the journal's exact import-set assertion (stdlib +
   natos only) prohibits importing `error_registry` into
   `accepted_output_journal.py`; the closed vocabularies are therefore declared
   locally in the journal. Recorded as a standing structural constraint for future
   journal-surface work.
5. **F17 refusal output shape:** a dispatch-refused invocation leaves the executor's
   pre-existing empty placeholder output (`outputs[tool_id] == {}`); this is accepted
   pre-M3 behaviour, asserted as-is, not modified.

## W7-M3-D16: Final Milestone Recommendation

**Verdict: GREEN.** All 16 IMP gates, all 24 AC gates, all 36 fixtures and all 16
negative paths PASS; targeted regression is at baseline with only
pre-existing/attributed conditions; XM8 manifest untouched; all thirteen standing
pauses remain binding; FCQR statuses unchanged (R-17 OPEN, R-27 OPEN, R-28 CLOSED,
R-29 OPEN, R-30 OPEN); WS-LE remains unified, post-WS-7 and unopened; no remote push.

**Request: CONTINUE** — W7-M4 (ON_ERROR reconciliation) commencement requires
separate Authority direction. STOPPED before W7-M4.

Continuing gates unchanged: RQ-5 assessment before W7-M6; Pause #6 provider-path
authority before affected W7-M5 edits; AD-5 lossless routing compatibility proof
before W7-M4 graph-route modification; AD-7 dormant-branch removal only under W7-M4
authority; routing-ambiguity finalisation at W7-M4; retry INV-1/3/5/6 remediation
under separate Authority; XM8 membership (three accepted candidates) and re-freeze
under separate preservation authority.

Recommendation to the Authority: ratify R-5 (evidence-skip for legacy vocabularies)
and R-6 (causal-chain derivation contract) at the M3/M4 checkpoint; W7-M4 can proceed
on the now-complete error-evidence foundation without further design work in M1–M3
scope.

## Recording appendix

- Commission recorded verbatim at `6f01ff55` (prior commit).
- Implementation commit: this milestone's behavioural + fixture changes (six
  certified surfaces + new test file).
- Records commit: this report + additive session-log/Working State appends.
- Scratch/probe files deleted before records commit (no new `.fugue/work/`
  population remains).
- No FCQR mutation. No standing-pause exception requested or used. No
  `.fugue/work/` population created. All commits LOCAL.
