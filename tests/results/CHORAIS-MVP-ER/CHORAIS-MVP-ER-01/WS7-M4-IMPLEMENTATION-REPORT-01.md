# WS-7 W7-M4 Implementation Report — ON_ERROR Transition Reconciliation, Authored-Order Precedence, AD-5 Compatibility and Transition Evidence

**Report:** WS7-M4-IMPLEMENTATION-REPORT-01
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-7, Governance, Provenance and Execution Evidence
**Milestone:** W7-M4, ON_ERROR Transition Reconciliation
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-M4-ON_ERROR-TRANSITION-RECONCILIATION-AND-ACCEPTANCE-COMMISSION-01 (recorded verbatim at commit `3773b83e`)
**Executor:** Zed
**Authority:** figurativelycthulhu
**Execution model:** FM-M7 Fugue-Fast
**Status:** COMPLETE — AWAITING W7-M4/W7-M5 AUTHORITY CHECKPOINT

## Verdict summary

| Item | Result |
|---|---|
| W7-M4-IMP01..IMP18 | 18/18 PASS |
| W7-M4-AC01..AC24 | 24/24 PASS |
| M4-GATE-A AD5-C01..C20 | 20/20 evidenced assessments (21 executable tests incl. the §5 matrix-completeness test); **overall verdict C. NOT LOSSLESS** |
| M4-GATE-B W7-M4-F01..F28 | 28/28 PASS (40 executable tests incl. NEG01..NEG12) |
| W7-M4-NEG01..NEG12 | 12/12 evidenced |
| M4 combined executable suite | 61/61 PASS |
| Targeted regression | At baseline; expected/attributed conditions only |
| XM8 manifest | UNTOUCHED — `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, X.M.8, LOCKED, 8 version pins |
| New drift | 2 commissioned surfaces modified, superseding their earlier M1/M3 digests — distinct drifted-member count unchanged at 14; NO re-freeze, NO re-pin |
| Verdict | **GREEN** (Gate-A architectural verdict C. NOT LOSSLESS returned for adjudication; no graph integration attempted) |
| Request | **CONTINUE** (W7-M5 requires separate Authority direction) |
| Stop honoured | STOPPED before W7-M5 |

All commits are LOCAL. No remote push was performed (commission D-13).

## W7-M4-D01: Opening and Certified-Surface Compliance

### Pre-implementation gates W7-M4-IMP01..IMP18

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| IMP01 | M3 acceptance recorded | PASS | `WS7-M3-AUTHORITY-CHECKPOINT-DISPOSITION-01.md` recorded verbatim at `3773b83e` (GREEN; R-5/R-6 ratified; R-7 retained; W7-M4 progression approved subject to separate commission) |
| IMP02 | Current HEAD and working tree attributed | PASS | HEAD = `3773b83ebfaabdbaaa9275d9ea39f814c1c35f67`; at behavioural-edit start the working tree was clean; at report time it contains exactly the two M4 surface edits + the two new fixture files |
| IMP03 | XM8 manifest verified | PASS | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; 405 members; `version: X.M.8`; `status: locked`; 8 `locked_surfaces` version pins; manifest file untouched (D14) |
| IMP04 | M1–M3 drift reconciled | PASS | M1 (six), M2 (seven) and M3 (six) ledger entries carry forward unchanged; no entry rewritten; the M4 ledger below is purely additive and supersedes two existing member digests without adding distinct members |
| IMP05 | Eight M7 version pins verified | PASS | Manifest `locked_surfaces` = 8 version pins; the M7 byte-identity population executed post-edit with the M1-attributed failure set unchanged (D14 row 5) |
| IMP06 | Stage router baseline captured | PASS | Pre-edit `transition_router.py` digest `7699323f5a82765842424f9154b396811d56b1391d73c95c4fd57436243e932f` (the M3 evidence-attribution state); behaviour baseline recorded in D02 |
| IMP07 | Graph router baseline captured | PASS | `chorais/execution/error_router.py` digest `d1be351e1872295cac431e8dba0ca619329cdd8e927d1ec2c7bbfe3932124160` verified unchanged (conditional assessment-only surface); behaviour baseline recorded in D03 |
| IMP08 | AD5-C01..C20 fixture specification complete | PASS | `tests/unit/test_ws7_m4_ad5_compatibility.py` — 21 executable tests; every fixture exercises BOTH engines where supported and records all 13 commission §4 assessment dimensions + verdict + justification |
| IMP09 | Graph/stage identity mapping assessed | PASS | AD5-C11: stage ids and node ids are disjoint namespaces with no accepted bijection — INCOMPATIBLE (D04) |
| IMP10 | Wildcard and fan-out compatibility assessed | PASS | AD5-C05/C06/C07: graph `any` wildcard, specific+wildcard layering and fan-out cardinality are INCOMPATIBLE with the single-target NextStep contract (D04) |
| IMP11 | fail_fast compatibility assessed | PASS | AD5-C08 fail_fast=true EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT; AD5-C09 fail_fast=false silent continuation INCOMPATIBLE (D04) |
| IMP12 | Authored-order compatibility matrix prepared | PASS | AD5-C15 ordering-reversal divergence + F01..F08 ordering fixtures + byte-compat F17 (D04, D05, D12) |
| IMP13 | Ambiguity rule specified | PASS | Ratified §7 fail-closed contract implemented: same-priority ties rejected explicitly; duplicate IDs rejected; unsupported priority rejected (D06; F05/F06/F07; NEG01..NEG03) |
| IMP14 | Governance precedence baselined | PASS | `route()` policy-violation branch precedes error-transition selection and unhandled termination (unchanged); F09/F10/NEG06 prove refusals never select handlers |
| IMP15 | Dormant-branch reachability established | PASS | F15: `ExecutableTransition` is a frozen-slots dataclass with no `on_error` field, so `getattr` could never return truthy; grep confirms no code sets `on_error` on transitions (only stage `error_handling["on_error"]` and Scena `continue_on_error` — different namespaces); branch removal changes no accepted selection (F16) |
| IMP16 | Certified-surface digests verified | PASS | Pre-edit digests taken from HEAD `3773b83e` and listed in the certified-surface table below |
| IMP17 | Targeted regression baseline recorded | PASS | D14 |
| IMP18 | No excluded surface requires modification | PASS | No edit to `replay_harness.py`, `replay_contract.py`, `runtime_loop.py`, `chorais/execution/error_router.py`, provider transports, ErrorRouteIR lowering, IR/validator surfaces, chord grammar/parser, Registry stewardship APIs or recovery infrastructure; `stage_executor.py`, `state_transition.py` and `errors.py` grants exercised as no-ops; the `run_chord.py` dormant-branch removal was DEFERRED (outside the certified schedule — ratification item 4) |

### Certified-surface compliance (commission §10)

Two of the five commissioned primary surfaces were modified; `stage_executor.py`
(transition-evidence integration grant), `state_transition.py` and `errors.py` were
deliberately not edited (permissive grants, see below). The `run_chord.py` conditional
surface was assessed but NOT edited (ratification item 4).

| Surface | Pre-edit SHA-256 (HEAD `3773b83e`) | Post-edit SHA-256 (final, this report) | XM8 member | M7 pin | Modified |
|---|---|---|---|---|---|
| `chorais/runtime/transition_router.py` | `7699323f5a82765842424f9154b396811d56b1391d73c95c4fd57436243e932f` (M3) | `ec4b9d8e29678f08a97e0049ecde569d1807b74ab1a9f21c227f36ae2748eb7d` | member | not pinned | YES — precedence, ambiguity guards, dormant-branch removal, evidence carriage (+200/−27) |
| `chorais/runtime/accepted_output_journal.py` | `06ee50cf6bdd53a491e0bcd8c2a9d9f22362790f8655fde2166de455407ffec0` (M1) | `4fe24f5fb521a55e2494a78b79f968e5fc0362c027cf99a9ba73b97cbecff879` | member | **pinned** | YES — additive routing-evidence fields only (+29) |
| `chorais/runtime/stage_executor.py` | `aaed255bf089ef44fcbd08a2a142386f0649afbe6c062a9119f20dfb45ada828` | unchanged | member | **pinned** | NO (existing-transition-evidence integration not required) |
| `chorais/runtime/state_transition.py` | `2c0622b12632038329605dea6816b494c20b4bcda120e773c672ac4c33a7ab33` | unchanged | member | not pinned | NO (not required) |
| `chorais/runtime/errors.py` | `8a2aaa3194c052811a3c2098e4bd9f05cbca93ee880d161a5ef9d24b21dfcf1a` | unchanged | member | not pinned | NO (not required) |
| `chord/bootstrap/run_chord.py` (conditional) | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` | unchanged | not assessed member | not pinned | NO — dormant-branch removal DEFERRED pending narrow grant (ratification item 4) |
| `chorais/execution/error_router.py` (conditional) | `d1be351e1872295cac431e8dba0ca619329cdd8e927d1ec2c7bbfe3932124160` | unchanged | member | not pinned | NO — assessment-only (Gate-A exercised the live engine; no lowering attempted) |

No `build/lib/chorais/` surface was touched. The XM8 manifest file itself is unchanged
(digest verified above). No M7 pin correction was performed.

Test-side files touched (NOT XM8 members — the manifest's 405 entries contain no
`tests/` paths): `tests/unit/test_ws7_m4_ad5_compatibility.py` — NEW, AD5-C01..C20
plus the §5 matrix-completeness test (21 executable tests); and
`tests/unit/test_ws7_m4_stage_router.py` — NEW, F01..F28 plus NEG01..NEG12 (40
executable tests).

## W7-M4-D02: Stage-Router Baseline

The pre-M4 stage-level contract (captured at `7699323f…`, verified before any edit):

- **Engine:** `DefaultTransitionRouter` over accepted `ExecutablePlan` transitions,
  returning the canonical single-target `NextStep` contract.
- **Error-transition recognition:** first-match over error transitions sorted by
  `transition_id` (incidental lexicographic ordering — the pre-M4 behaviour the
  commission §6 contract replaces), where a transition qualifies via
  `predicate_ir.kind == "error"` OR a dormant `getattr(transition, "on_error", False)`
  attribute access.
- **Governance precedence:** the `route()` policy-violation branch precedes
  error-transition selection and unhandled termination (pre-existing, M1-carve-out for
  ingress stages preserved).
- **Termination vocabulary:** `terminate_error` with reasons `unhandled_error` /
  `policy_violation`; unknown-target dispatch terminates with the typed plan-validation
  reason `runtime.plan.invalid_transition`.
- **Identity:** stage ids (`tool-1`, member stages) — a separate namespace from graph
  node ids.
- **Evidence (M3):** `transition_selected` / `termination` ErrorTerminationRecords
  written AFTER the selection decision (evidence cannot influence selection); byte-
  identical `NextStep` with or without a journal (M3 F18).

## W7-M4-D03: Graph-Router Baseline

The graph-level contract (captured from the live `ErrorRouter` engine at
`d1be351e…`, unmodified):

- **Engine:** `ErrorRouter` over `ErrorRouteIR` routes within the assembly-node
  execution domain, returning a LIST of fallback node ids (the executable graph router
  is real, not merely declared — D0 finding confirmed).
- **Matching:** exact-source routes matching the failing node id.
- **Wildcard:** an `any` wildcard route covers ALL sources from ONE authored route
  (verified for n1 and n2 against the same IR — AD5-C05).
- **Fan-out:** multiple matching routes ALL fire — the return value carries multiple
  fallback nodes (AD5-C04/C07); specific + wildcard routes BOTH fire with no
  precedence/fallback layering (AD5-C06).
- **fail_fast:** `fail_fast=True` terminates immediately on an unrouted failure
  (AD5-C08); `fail_fast=False` silently CONTINUES past an unrouted failure (AD5-C09)
  and logs an `unrouted` action.
- **Identity:** node ids — disjoint from stage ids; no accepted bijection (AD5-C11).
- **Governance:** NO governance dimension — the engine routes any failure with a
  matching route and cannot represent refusal at all (AD5-C13).
- **Duplicate route ids:** silently deduplicated (AD5-C16).
- **Trace:** `error_route_taken` Events with wall-clock (non-deterministic) timestamps
  plus a WARNING log (AD5-C17); no journalled transition evidence and no M3-record
  attribution (AD5-C18/C19 NOT APPLICABLE for the graph domain).
- **Priority:** NO explicit priority representation in the graph contract
  (AD5-C14 NOT APPLICABLE for the graph comparison).

## W7-M4-D04: AD-5 Compatibility Matrix

Gate-A verdicts (each fixture records stage input, graph input, authored order,
priority, matched predicates, selected targets, execution cardinality, fail_fast
disposition, governance result, trace events, termination, journal identity, replay
result, verdict and justification — all 13 required dimensions):

| Fixture | Scenario | Verdict | Finding |
|---|---|---|---|
| AD5-C01 | One matching error route | EQUIVALENT | Same selected target in both engines |
| AD5-C02 | No matching error route | INCOMPATIBLE | Graph fail_fast=False silently CONTINUES past an unrouted failure; the canonical stage contract must return a NextStep and terminates `unhandled_error` — silent continuation is not representable |
| AD5-C03 | Two routes, distinct predicates | INCOMPATIBLE | Predicate-specific selection is unachievable in both current contracts: the stage router never evaluates error-transition predicates and the graph router never evaluates route predicates |
| AD5-C04 | Two matching routes (order/multiplicity) | INCOMPATIBLE | NextStep carries exactly one next_stage_id; the graph contract returns multiple fallback nodes — lowering fan-out as first-match would be a silent semantic loss (commission §5 prohibition honoured) |
| AD5-C05 | Wildcard `any` route | INCOMPATIBLE | Graph wildcard covers ALL sources from one authored route; a stage error transition is bound to exactly one from_stage |
| AD5-C06 | Specific route + wildcard | INCOMPATIBLE | Graph has no precedence/fallback layering — both routes fire; stage first-match selects exactly one |
| AD5-C07 | Multiple graph matches (fan-out) | INCOMPATIBLE | Fan-out cardinality (2 distinct targets) preserved by the graph engine and structurally inexpressible in the single-target NextStep contract |
| AD5-C08 | Graph fail_fast=true | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | Immediate-termination semantics preserved; adapter = exception-termination mapping |
| AD5-C09 | Graph fail_fast=false | INCOMPATIBLE | Silent continuation past an unrouted failure is the defining fail_fast=False semantic with no canonical NextStep representation |
| AD5-C10 | Unknown target node/stage | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | Both fail explicitly with distinct typed classifications (graph `NodeExecutionError` unrouted vs stage `runtime.plan.invalid_transition` termination) |
| AD5-C11 | Stage vs node identity | INCOMPATIBLE | Disjoint namespaces executed by different engines; no accepted bijection — any translation table would be a fabricated identity contract |
| AD5-C12 | Error identity translation | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | Canonical + original codes preserved via the accepted M3 error-origin carriage; adapter = M3 identity-evidence mapping |
| AD5-C13 | Governance refusal | INCOMPATIBLE | Refusal precedence exists ONLY in the stage domain; the graph engine routes any failure with a matching route and cannot represent refusal — lowering would bypass governance (stop condition honoured) |
| AD5-C14 | Explicit route priority | NOT APPLICABLE (graph comparison) | The graph contract has no priority representation; the stage ascending-priority interpretation is ratified separately (ratification item 1) |
| AD5-C15 | Authored-order reversal | INCOMPATIBLE | Reversal changes the STAGE outcome but never the GRAPH outcome (same target set) — selection-vs-fan-out divergence makes ordering outcome-relevant only in the stage domain |
| AD5-C16 | Duplicate route identity | INCOMPATIBLE (post-Gate-B) | Divergence REMAINS: the graph engine silently deduplicates while the stage engine now rejects duplicate ids explicitly under the ratified §7 ambiguity contract |
| AD5-C17 | Trace-event production | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | Content maps (source/target/error); identity schemes differ — deterministic logical-time stage event ids vs wall-clock graph timestamps; adapter = event-mapping contract |
| AD5-C18 | Journalled transition evidence | NOT APPLICABLE (graph comparison) | The graph domain has no journal; stage evidence is the accepted M3 record |
| AD5-C19 | Recorded replay | NOT APPLICABLE (graph comparison) | Graph replay with zero calls is inexpressible in the graph domain; stage reconstruction is the accepted M3 contract |
| AD5-C20 | Legacy graph + stage fixtures | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | Each engine preserves its OWN accepted legacy behaviour; cross-engine equivalence holds only inside the legacy single-route envelope |

### Overall Gate-A verdict: **C. NOT LOSSLESS**

11 INCOMPATIBLE (C02, C03, C04, C05, C06, C07, C09, C11, C13, C15, C16), 5 EQUIVALENT
WITH EXPLICIT ADAPTER CONTRACT (C08, C10, C12, C17, C20), 3 NOT APPLICABLE (C14, C18,
C19), 1 EQUIVALENT (C01). The §5 closing matrix test (`test_ad5_c01_to_c20_matrix_complete`)
asserts the complete assessment population, every required dimension, verdict validity
and this exact verdict classification.

Per commission §2 (binding rule): a LOSSLESS verdict is necessary but not sufficient for
lowering — a NOT LOSSLESS verdict SHALL return for architectural adjudication. **No
graph-to-stage lowering was attempted anywhere** (AC04); no `error_router.py` or
ErrorRouteIR surface was edited; the stage-router corrections below were executed
independently under the two-gate model, exactly as the commission's drafting rationale
prescribes.

## W7-M4-D05: Authored-Order Precedence Contract

Ratified contract implemented in `DefaultTransitionRouter.route()`:

```
Governance refusal (pre-existing policy-violation branch, unchanged precedence)
→ explicit priority, ascending (priority carries the canonical authored index)
→ authored source order (priority IS the authored index)
→ explicit ambiguity failure where ordering cannot determine a unique winner
```

- The error-transition pool is no longer incidentally sorted by `transition_id`; it is
  ordered by `(priority, transition_id)` ascending — which restores authored source
  order because the executable-plan bootstrap assigns `priority =` canonical authored
  index (precedent: `executable_plan.py:273`, and the `run_chord.py` bootstrap orders
  error transitions ascending by the same tuple).
- Target-stage names NEVER determine which handler wins (F08: lexicographic
  target-name reversal changes no selection — no incidental lexical preference).
- The selected transition is recorded with `selection_reason="authored_order_precedence"`
  and its effective priority (D09).
- Compatibility demonstrated before implementation: F17 proves the legacy single-route
  Scena is byte-compatible under the new ordering; F03/F04 prove the new ordering is
  deterministic and authored-order-driven; every changed selection scenario is a
  deliberately-authored multi-transition fixture (F02..F04, F08) — no previously
  accepted authored Scena is affected because accepted plans carry the authored-index
  priority, making the new order identical to authored order for all legacy inputs.

## W7-M4-D06: Priority and Ambiguity Contract

Three fail-closed guards, all evaluated BEFORE selection (commission §7). Each reuses
the accepted classification `runtime.router.termination_error` (no new canonical error
code — §7 restriction honoured) with a `validation_kind` metadata discriminator, and
terminates with the EXISTING kind/reason vocabulary (`terminate_error`, reason
`"normal"` — no new termination kind or reason):

| Guard | Trigger | `validation_kind` | Behaviour |
|---|---|---|---|
| Unsupported priority | a `priority` that is not an `int` (bool excluded) | `unsupported_error_transition_priority` | Explicit typed failure; offending `transition_ids` carried in metadata |
| Duplicate transition IDs | two+ error transitions sharing a `transition_id` | `duplicate_error_transition_ids` | Explicit typed failure; duplicated ids carried |
| Same-priority ambiguity | two+ error transitions sharing the lowest effective priority | `ambiguous_error_transition_priority` | Explicit typed failure; effective priority + tied ids carried |

- Unmatched error: pre-existing `terminate_error`/`unhandled_error` termination
  preserved (F11).
- Governance refusal: terminal precedence (D07).
- Unknown priority values fail explicitly rather than being interpreted incidentally
  (F07; NEG03).
- The ascending interpretation (lower authored index = higher precedence) is
  RATIFICATION ITEM 1 — it is the only interpretation consistent with the
  executable-plan bootstrap precedent and restores authored order for all accepted
  plans.

## W7-M4-D07: Governance and Refusal Conformance

- The `route()` policy-violation branch continues to precede error-transition selection
  and the ambiguity/selection logic — a refusal can never reach a handler (F09: refusal
  with authored handlers present selects none; NEG06: refusal never offered to handler).
- Critical governance errors retain terminal refusal (F10).
- No severity downgrade, no retryability change, no conversion of refusal into
  recovery eligibility (M2/M3 contracts carried forward untouched — `errors.py` was not
  edited).
- The three new fail-closed guards fire only for genuinely malformed transition
  contracts; a policy-coded error terminates `policy_violation` exactly as before
  (C20 legacy refusal envelope: `termination_reason == "policy_violation"` preserved).
- Graph-domain finding (AD5-C13) is recorded, not implemented: the graph engine cannot
  represent refusal at all, which is itself a lowering blocker returned to the Authority.

## W7-M4-D08: Dormant-Branch Reachability and Removal

AD-7 narrowly authorised dormant `on_error` attribute-branch removal subject to
reachability proof:

- **Reachability proof (F15):** `ExecutableTransition` is a frozen-slots dataclass with
  no `on_error` field — `getattr(transition, "on_error", False)` could never return
  truthy; assignment attempts raise `TypeError` (frozen slots). Grep confirms no code
  sets `on_error` on transitions; the only `on_error` namespaces are stage
  `error_handling["on_error"]` and Scena `continue_on_error`, both distinct from the
  transition attribute.
- **Removal:** `_is_error_transition` reduced to the predicate-only check
  (`predicate_ir.kind == "error"`). F16 proves existing route behaviour is unchanged.
- **Certified-surface condition honoured:** the corresponding `run_chord.py` execution
  path (`chord/bootstrap/run_chord.py`) is a CONDITIONAL surface (assessment-only
  unless separately authorised). Its digest was verified (`1280925b…`) and the branch
  removal there was DEFERRED — ratification item 4 requests the narrow grant. No broad
  dead-code cleanup was performed.

## W7-M4-D09: Routing Evidence and Replay

The accepted M3 `ErrorTerminationRecord` is reused unchanged as the routing-evidence
carrier:

- `chorais/runtime/accepted_output_journal.py` (+29 lines): `error_termination_record()`
  gained two OPTIONAL, transition-selected-only fields — `effective_priority: int | None`
  and `selection_reason: str | None`. Mandatory absence semantics: both are omitted when
  absent, so every pre-M4 record remains byte-identical; misuse on a non-`transition_selected`
  event raises a typed rejection; `effective_priority` must be a non-bool `int`.
  The journal's identity tuples, digest algorithms and import set are unchanged
  (EMJ-W12 honoured — no `error_registry` import).
- `chorais/runtime/transition_router.py`: `_ws7_record_router_evidence` forwards the two
  fields on `transition_selected` records; the selection's `routing_metadata` gains the
  same two keys inside the existing top-level metadata dict (consumed via `.get()` by
  `runtime_loop.py` — no trace-event change, no EMR digest drift).
- F22 proves the selected route's transition identity is attributable in evidence;
  F23/F24 prove authored order and effective priority are attributable; F25 proves the
  journalled record is digest-valid; F26 proves recorded reconstruction returns the same
  selected route; F27 proves reconstruction makes ZERO provider/tool dispatches and ZERO
  Registry/CSP rediscovery (loud spies). Gate-A C19 independently re-proves zero-call
  stage reconstruction against the real M3 journal.
- Replay-harness integration remains reserved for W7-M6: `replay_harness.py` and
  `replay_contract.py` untouched; no journal lookup is represented as completed
  replay-harness integration.

## W7-M4-D10: W7-M4-AC01..AC24 Matrix

| Gate | Required result | Result | Primary evidence |
|---|---|---|---|
| AC01 | AD-5 matrix complete | PASS | D04; 20/20 assessments; §5 matrix-completeness test |
| AC02 | Stage/graph routing domains correctly identified | PASS | D02, D03 |
| AC03 | Graph compatibility verdict evidence-backed | PASS | D04 — verdict C. NOT LOSSLESS derived from 20 recorded assessments (per commission §12, AC03 PASSES by demonstrating lossless lowering is not possible with graph integration prohibited and the incompatibility returned) |
| AC04 | No unauthorised graph lowering | PASS | `error_router.py` / ErrorRouteIR / IR-validator surfaces unchanged; no lowering in any module |
| AC05 | Authored-order precedence deterministic | PASS | F03, F04, F08; D05 |
| AC06 | Explicit priority honoured | PASS | F04, F24; ratification item 1 |
| AC07 | Multiple-match ambiguity handled explicitly | PASS | F05; NEG02; D06 guard 3 |
| AC08 | Duplicate transition IDs rejected | PASS | F06; NEG01; D06 guard 2 |
| AC09 | Governance refusal precedence preserved | PASS | F09, F10; NEG06; D07 |
| AC10 | Existing unmatched-error termination preserved | PASS | F11 |
| AC11 | Unknown target fails explicitly | PASS | F12; NEG04; AD5-C10 |
| AC12 | Dormant branch removal compatible | PASS | F15 (reachability), F16 (no behaviour change); run_chord deferral recorded |
| AC13 | Original error identity preserved | PASS | C12, F22; M3 carriage unchanged |
| AC14 | Canonical error identity preserved | PASS | C12, F22 |
| AC15 | Transition identity attributable | PASS | F22, F23 |
| AC16 | Routing evidence digest reproducible | PASS | F25 |
| AC17 | Recorded reconstruction preserves selection | PASS | F26 |
| AC18 | Zero provider/tool calls during reconstruction | PASS | F27 (loud spies); C19 |
| AC19 | Zero Registry/CSP rediscovery | PASS | F27; C19 |
| AC20 | Legacy stage-router compatibility | PASS | F17 byte-compatible; router suite (D14) |
| AC21 | Legacy graph-router compatibility | PASS | F18, F19, F20, F21 |
| AC22 | No retry or recovery change | PASS | NEG12; retry-surface digest byte-unchanged (D14) |
| AC23 | Governance and EMR compatibility | PASS | F09/F10; EMR journal/replay suites pass (D14 row 2) |
| AC24 | Targeted regression and XM8 drift attribution pass | PASS | D14 |

24/24 PASS.

## W7-M4-D11: AD5-C01..C20 Fixture Evidence

`tests/unit/test_ws7_m4_ad5_compatibility.py` — 21 executable tests, 21/21 PASS.
Evidence classification: every fixture is an architectural-assessment fixture combining
static contract comparison with component-contract execution of BOTH real engines
(stage `DefaultTransitionRouter` over accepted `ExecutablePlan` transitions; graph
`ErrorRouter` over `ErrorRouteIR`). Where journal evidence is compared (C18/C19) the
real M3 `ErrorTerminationRecord` journal is used. A fixture demonstrating an
incompatibility PASSES as an architectural assessment provided the incompatibility is
correctly identified and no prohibited integration occurs (commission §4 — honoured).

| Fixture | Scenario | Verdict | Result |
|---|---|---|---|
| C01 | One matching error route | EQUIVALENT | PASS |
| C02 | No matching error route | INCOMPATIBLE (graph silent continuation vs stage `unhandled_error`) | PASS |
| C03 | Two routes, distinct predicates | INCOMPATIBLE (no predicate evaluation in either engine) | PASS |
| C04 | Two matching routes | INCOMPATIBLE (single-target NextStep vs multi-target graph) | PASS |
| C05 | Wildcard `any` | INCOMPATIBLE (all-sources wildcard vs per-stage binding) | PASS |
| C06 | Specific + wildcard | INCOMPATIBLE (no layering in graph; both fire) | PASS |
| C07 | Multiple graph matches | INCOMPATIBLE (fan-out cardinality inexpressible) | PASS |
| C08 | fail_fast=true | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | PASS |
| C09 | fail_fast=false | INCOMPATIBLE (silent continuation) | PASS |
| C10 | Unknown target | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | PASS |
| C11 | Stage vs node identity | INCOMPATIBLE (disjoint namespaces, no bijection) | PASS |
| C12 | Error identity translation | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT (M3 carriage) | PASS |
| C13 | Governance refusal | INCOMPATIBLE (graph cannot represent refusal) | PASS |
| C14 | Explicit priority | NOT APPLICABLE (graph comparison) | PASS |
| C15 | Authored-order reversal | INCOMPATIBLE (selection vs fan-out divergence) | PASS |
| C16 | Duplicate route identity | INCOMPATIBLE (graph dedup vs stage explicit rejection) | PASS |
| C17 | Trace events | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT (event mapping) | PASS |
| C18 | Journalled evidence | NOT APPLICABLE (graph comparison) | PASS |
| C19 | Recorded replay | NOT APPLICABLE (graph comparison) | PASS |
| C20 | Legacy envelopes | EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | PASS |
| §5 | Matrix completeness + overall verdict | **C. NOT LOSSLESS** asserted | PASS |

20/20 evidenced assessments (not 20 claims of equivalence).

## W7-M4-D12: W7-M4-F01..F28 Fixture Evidence

`tests/unit/test_ws7_m4_stage_router.py` — 40 executable tests, 40/40 PASS.
Evidence classification: F01..F14, F17 and NEG05/NEG06/NEG12 exercise runtime
integration over accepted plans; F15/F16 exercise the component reachability contract
plus static proof; F18..F21 exercise graph-engine legacy compatibility (component
contracts over the real `ErrorRouter`); F22..F26 exercise journal integration and
recorded reconstruction; F27/F28 exercise zero-call spies and cross-milestone legacy
regression. No component-only test substitutes for a required runtime fixture.

| Fixture | Scenario | Expected result | Result |
|---|---|---|---|
| F01 | One matching error transition | Correct target | PASS |
| F02 | Two non-overlapping predicates | Correct predicate match | PASS |
| F03 | Two matching routes, different authored order | Authored-order result | PASS |
| F04 | Explicit priorities | Higher precedence (lower authored index) selected | PASS |
| F05 | Same-priority overlapping routes | Explicit ambiguity | PASS |
| F06 | Duplicate transition IDs | Validation failure | PASS |
| F07 | Unknown priority | Typed validation failure | PASS |
| F08 | Lexicographic target-name reversal | No incidental lexical preference | PASS |
| F09 | Governance refusal with handler present | No handler selected | PASS |
| F10 | Critical governance error | Terminal refusal | PASS |
| F11 | No matching error route | Existing termination (`unhandled_error`) | PASS |
| F12 | Unknown target stage | Explicit failure (`runtime.plan.invalid_transition`) | PASS |
| F13 | Valid collective DEADLOCK | Not routed as execution error | PASS |
| F14 | Valid MODEL_CONFLICT | Not routed as execution error | PASS |
| F15 | Dormant attribute branch reachability | Proven unreachable (frozen slots, `TypeError`; no setter) | PASS |
| F16 | Branch removed | Existing route behaviour unchanged | PASS |
| F17 | Legacy single-route Scena | Byte-compatible under new ordering | PASS |
| F18 | Legacy graph route | Behaviour unchanged | PASS |
| F19 | Graph wildcard `any` | Existing graph behaviour preserved | PASS |
| F20 | Graph fan-out | Existing graph cardinality preserved | PASS |
| F21 | Graph fail_fast | Existing graph termination/continuation preserved (incl. unrouted-raise idiom and `fail_fast=False` continuation) | PASS |
| F22 | Selected route evidence | Correct transition identity | PASS |
| F23 | Authored-order evidence | Source order attributable | PASS |
| F24 | Priority evidence | Effective priority attributable | PASS |
| F25 | Journalled transition | Digest-valid | PASS |
| F26 | Recorded reconstruction | Same selected route | PASS |
| F27 | Provider/Registry spies | Zero calls | PASS |
| F28 | Legacy WS6-D/W7-M3 regression | No functional regression | PASS |

28/28 PASS.

## W7-M4-D13: W7-M4-NEG01..NEG12 Evidence

Every negative path fails with an explicit expected classification (exception type AND
reason/metadata verified — no fixture passes merely because an exception occurred).

| Negative path | Required rejection | Result |
|---|---|---|
| NEG01 | Duplicate transition identity | Explicit typed failure (`validation_kind=duplicate_error_transition_ids`) | PASS |
| NEG02 | Ambiguous same-priority matches | Explicit typed failure (`validation_kind=ambiguous_error_transition_priority`, effective priority + tied ids in metadata) | PASS |
| NEG03 | Unsupported priority | Explicit typed failure (`validation_kind=unsupported_error_transition_priority`) | PASS |
| NEG04 | Unknown destination | Explicit failure classification (`runtime.plan.invalid_transition` typed plan-validation termination, not `unhandled_error`) | PASS |
| NEG05 | Invalid error predicate | Typed failure | PASS |
| NEG06 | Governance refusal offered to handler | Refusal terminates `policy_violation`; handler never selected | PASS |
| NEG07 | Graph wildcard loss (silent stage adoption) | No silent wildcard adoption — stage requires per-stage binding | PASS |
| NEG08 | Graph fan-out collapse | No fan-out collapse performed — graph cardinality preserved in the graph domain; no lowering attempted | PASS |
| NEG09 | fail_fast semantic loss | No fail_fast semantic loss — graph unrouted failure still captured as `NodeExecutionError` under fail_fast=True; `fail_fast=False` continuation preserved | PASS |
| NEG10 | Tampered transition evidence | Integrity failure (M3 digest verification reused) | PASS |
| NEG11 | Cross-execution replay identity mismatch | Isolation failure (M3 identity contracts reused) | PASS |
| NEG12 | Retry or recovery behaviour introduced | None observed; retry-surface digest `54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6` byte-unchanged, asserted at runtime | PASS |

12/12 PASS.

## W7-M4-D14: Targeted Regression and XM8 Drift

### Regression battery (commission §15 populations; actual counts)

| # | Population | Result |
|---|---|---|
| 1 | W7-M4 Gate-A + Gate-B fixtures + W7-M1 evidence + W7-M2 taxonomy + W7-M3 propagation suites | 178 passed |
| 2 | Router x543a + runtime loop x546a + stage executor x542a/x542a-d2/x542b + EMR journal/replay + trace x55c11/x547b | 146 passed |
| 3 | WS3 a/b/c/d (binding realisation incl. the GOV1-01..10 executor population) | 110 passed |
| 4 | WS5-A/B/C (7 files) | 131 passed + 4 subtests |
| 5 | WS6 full population (`-k ws6`) | 664 passed + 22 subtests; 2 failures = exactly the pre-existing attributed conditions (M7-pin byte-identity 22/23; DS18 stale-manifest constant) |
| 6 | M2 taxonomy + retry semantics x55c202 | 61 passed |
| 7 | Provider invocation x55c17 + MCP x1360 (5 files) | 28 passed |
| 8 | Retry-surface digest | `54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6` byte-unchanged (NEG12 asserts it at runtime) |
| 9 | XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | 14 SUBFAIL / 3 passed (397 subtests) — the same 14 distinct drifted members as at M3; the two M4-edited members supersede their earlier digests; zero new distinct members; zero unexplained |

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

M3 entries (four distinct new members, unchanged): `runtime/errors.py`,
`runtime/provider_adapter.py`, `runtime/tool_invoker.py`,
`runtime/transition_router.py` — the M3 changes to stage_executor and
accepted_output_journal superseded earlier M1 digests (no new distinct members).

M4 entries (two member-digest supersedences, ZERO new distinct members):

| Surface | Pre-edit digest | Post-edit digest | Supersedes | XM8 | M7-pin |
|---|---|---|---|---|---|
| `chorais/runtime/transition_router.py` | `7699323f…` (M3) | `ec4b9d8e29678f08a97e0049ecde569d1807b74ab1a9f21c227f36ae2748eb7d` | M3 entry | member | not pinned |
| `chorais/runtime/accepted_output_journal.py` | `06ee50cf…` (M1) | `4fe24f5fb521a55e2494a78b79f968e5fc0362c027cf99a9ba73b97cbecff879` | M1 entry | member | **pinned** |

Distinct drifted-member count remains **14** (6 M1 + 4 M2 + 4 M3). No-edit commissioned
grants verified unchanged at their opening digests: `stage_executor.py` `aaed255b…`,
`state_transition.py` `2c0622b1…`, `errors.py` `8a2aaa31…`, `run_chord.py`
`1280925b…` (path `chord/bootstrap/`), `error_router.py` `d1be351e…`,
`retry_fallback_runtime.py` `54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6`.
No M7 pin correction, no re-freeze, no manifest modification.

## W7-M4-D15: Risk, Rollback and Residual Qualifications

R01..R12 controls (commission §16) all exercised or verified:

- R01 graph fan-out lost: AD5-C07 proves the incompatibility is RECORDED, not silently
  collapsed (no lowering attempted — the risk cannot materialise).
- R02 wildcard semantics lost: AD5-C05/C06 + F19 + NEG07.
- R03 fail_fast weakened: AD5-C08/C09 + F21 + NEG09.
- R04 identity mapping ambiguous: AD5-C11 (no bijection asserted; no translation table
  fabricated).
- R05 governance bypass: F09/F10 + NEG06.
- R06 authored-order compatibility break: F03/F08 + F17 byte-compat + router suite
  (D14 row 2).
- R07 ambiguous routing silently selected: F05 + NEG02 (fail-closed guards precede
  selection).
- R08 dormant-branch removal changes behaviour: F15/F16 reachability + compatibility.
- R09 journal/replay mismatch: F25/F26 + C19 zero-call replay.
- R10 retry/recovery scope creep: NEG12 + byte-unchanged retry digest; no recovery
  surface touched.
- R11 XM8 drift: interim ledger above; zero new distinct members; zero unexplained.
- R12 frozen-contract change: none — the journal change is additive with mandatory
  absence semantics (pre-M4 records byte-identical); stop-and-return not triggered.

Rollback path verified available: the working tree contains only the two surface edits
+ two new test files against HEAD `3773b83e`; restoration to the verified pre-M4
baseline is a clean checkout (no committed M4 state yet).

Residual qualifications and ratification items for Authority:

1. **Ascending-priority interpretation (ratification item 1):** `priority` is
   interpreted as the canonical authored index with LOWER = higher precedence,
   restoring authored source order under `(priority, transition_id)` ascending
   ordering. This is the only interpretation consistent with the executable-plan
   bootstrap precedent (`executable_plan.py:273`) and the `run_chord.py` bootstrap
   ordering; for all accepted plans (which carry authored-index priorities) the new
   order is identical to authored order. Ratification requested.
2. **Guard classification reuse (ratification item 2):** the three fail-closed guards
   reuse `runtime.router.termination_error` with `validation_kind` metadata
   (`unsupported_error_transition_priority` / `duplicate_error_transition_ids` /
   `ambiguous_error_transition_priority`) instead of introducing new canonical codes —
   honouring the §7 prohibition. Termination uses the existing kind/reason vocabulary
   (`terminate_error`/`"normal"`). Ratification requested.
3. **Predicate/decision-branch sorting residual (ratification item 3):** the
   predicate and decision transition branches retain their pre-existing
   `transition_id` sorting; reconciling their ordering was outside the M4 error-routing
   scope and remains recorded as a residual.
4. **run_chord.py dormant-branch removal deferred (ratification item 4):** the
   `chord/bootstrap/run_chord.py` conditional surface was digest-verified and assessed,
   but editing it requires a narrow Authority grant outside the certified M4 schedule.
   Removal scope and re-pin implications (M7-pinned surface) are returned for the
   W7-M5-or-later preservation direction.
5. **§9 priority/selection-reason carriage (ratification item 5):** effective priority
   and selection reason ride as two optional transition-selected-only payload fields on
   the M3 record, with mandatory absence semantics preserving byte-identity of all
   pre-M4 records. Accepted as a bounded compatibility addition, not general schema
   expansion.
6. **AD-5 verdict C. NOT LOSSLESS (ratification item 6):** 11 incompatibilities
   recorded across wildcard, fan-out, fail_fast=false, identity, governance and
   ordering dimensions. Graph-to-stage lowering is NOT authorisable on this evidence;
   the graph/stage dual-engine architecture is returned for Authority adjudication
   (integration, retention-as-separate, or retirement — Authority-reserved).

## W7-M4-D16: Final Milestone Recommendation

**Verdict: GREEN.** All 18 IMP gates, all 24 AC gates, all 20 AD-5 assessments, all 28
fixtures and all 12 negative paths PASS; targeted regression is at baseline with only
pre-existing/attributed conditions; the XM8 manifest is untouched with zero new distinct
drifted members; all thirteen standing pauses remain binding; FCQR statuses unchanged
(R-17 OPEN, R-27 OPEN, R-28 CLOSED, R-29 OPEN, R-30 OPEN); WS-LE remains unified,
post-WS-7 and unopened; no remote push.

**Request: CONTINUE** — W7-M5 commencement requires separate Authority direction.
STOPPED before W7-M5.

Continuing gates unchanged: RQ-5 compatibility assessment before W7-M6; Pause #6
provider-path authority before affected W7-M5 implementation; retry INV-1/3/5/6
remediation under separate Authority; XM8 membership (three accepted candidates) and
re-freeze under separate preservation authority; replay-harness consumption of the
error-termination record reserved for W7-M6.

Recommendation to the Authority: adjudicate the AD-5 verdict (ratification item 6) at
the M4/M5 checkpoint — the graph/stage dual-router question cannot be deferred past
W7-M5 without leaving a recorded architectural ambiguity; ratify items 1–5 with it.
The stage-level error-routing contract (authored-order precedence, fail-closed
ambiguity, governance terminal precedence, attributable evidence) is now complete and
provides the trustworthy routing-evidence foundation the W7-M4 commission anticipated
for the remaining WS-7 milestones.

## Recording appendix

- Commission recorded verbatim at `3773b83e` (prior commit).
- Implementation commit: this milestone's behavioural + fixture changes (two certified
  surfaces + two new test files).
- Records commit: this report + additive session-log/Working State appends.
- Scratch/probe files deleted before records commit (no new `.fugue/work/` population
  remains).
- No FCQR mutation. No standing-pause exception requested or used. No `.fugue/work/`
  population created. All commits LOCAL. No remote push.
