# WS7-M1-IMPLEMENTATION-REPORT-01

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-7, Governance, Provenance and Execution Evidence
**Milestone:** W7-M1, Canonical Governance and Execution Evidence
**Executor:** Zed
**Authority:** figurativelycthulhu
**Governing commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01 (recorded verbatim at commit `486da516`)
**Repository:** `/Users/calum.shaw-mackay/dev/chorais`, branch `main`, HEAD `486da516` (all commits local; NO remote push performed)
**Classification:** Bounded behavioural implementation milestone report (State C, M1 only)

---

## Verdict summary

| Population | Result |
|---|---|
| W7-M1-IMP01..IMP16 (pre-implementation gates) | 16/16 PASS |
| W7-M1-AC01..AC16 (acceptance gates) | 16/16 PASS |
| W7-M1-F01..F24 (executable fixtures) | 24/24 PASS (`tests/unit/test_ws7_m1_governance_evidence.py`) |
| GOV1-01..10 non-regression | PASS (zero weakened assertions, zero governance bypass) |
| Targeted regression | Back to baseline; expected/attributed conditions only |
| XM8 drift | 6 commissioned surfaces, all attributed in interim drift ledger |
| Unexplained drift | Zero |
| Milestone disposition | **GREEN** |
| Checkpoint request | **CONTINUE** (to W7-M2 under separate Authority direction) |

Behavioural scope: governance evidence only. Governance admission and refusal
semantics are unchanged; every change is additive evidence carriage (commission
§1, §2.2). No excluded surface was modified. XM8 manifest untouched.

---

## W7-M1-D01: Opening and Certified-Surface Compliance

### Opening baseline (IMP01..IMP09)

| Gate | Evidence |
|---|---|
| IMP01 commission recorded verbatim | Commit `486da516` carries the full commission text; also archived at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01.md` |
| IMP02 HEAD and working tree attributed | HEAD `486da516` on `main`; working tree contained only the six commissioned surfaces plus the fixture file and two reconciled test files at edit start |
| IMP03 XM8 verified | Manifest SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, version X.M.8, status locked — re-verified post-edit (unchanged) |
| IMP04 M7 pins verified | 8 locked surfaces in manifest; byte-identity enforced by `tests/unit/test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline` |
| IMP05 six certified digests verified | Pre-edit digests matched commission §9.1 exactly: stage_executor `a283bce4…`, accepted_output_journal `0269b66b…`, admissibility `ed242a13…`, trace_governance `1538c455…`, runtime_classes `a18713de…`, policy_violation_handler `96d216a8…` |
| IMP06 WS-6 closure baseline preserved | WS6-C (57/57), WS6-D targeted population, EMR suites re-run post-edit — see D12 |
| IMP07 admission order baselined | Existing governance admission/refusal suites (x883 authoritative governance, x548b policy violation handler, WS3A realisation) executed pre- and post-edit with identical outcomes (D12) |
| IMP08 refusal classifications baselined | Same suites; refusal codes (`runtime.policy.*`, `binding.reference.*` governance outcomes) unchanged |
| IMP09 GOV1 population identified and baselined | GOV1-01..10 live in `tests/unit/test_ws3a_binding_realisation.py` (GOV1-01/02 via the C8A matrix); pre-edit `-k gov1` population 8/8, full class 27/27 (D11) |

### Certified-surface compliance (commission §9)

Exactly six product surfaces were modified, all members of the commissioned
§9.1 population and all XM8 members:

| Surface | Pre-edit SHA-256 (from commission §9.1) | Post-edit SHA-256 (final, this report) | XM8 | M7-pin |
|---|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` | `ddffd13dd882c4febe538b077e3f426736ad18932e7f2e5a3ab82d458f2be1cc` | member | **pinned — drift attributed, NO re-pin performed** |
| `chorais/runtime/accepted_output_journal.py` | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` | `8b7edba1864dc2ba069af34f3424c054fa050d8dd96e0581b493d383b1bb6319` | member | **pinned — drift attributed, NO re-pin performed** |
| `chorais/runtime/admissibility.py` | `ed242a1325051dbeed22d37a2dbd4aa446726814d6b644e8dc3f3145dde17aee` | `b8d145fddc52df75e5365ec99f8796b1376127d79d5f3d66db0428894e9699e4` | member | not pinned |
| `chorais/runtime/trace_governance.py` | `1538c455c65fc45d85b28a20117381610ff8adc068d1715b8268da110bf1d80c` | `7dc3013aa5aaf9672d560659487bd2793c5c3cb8bdb2ebc59eee4c8c1559a9f2` | member | not pinned |
| `chorais/runtime/runtime_classes.py` | `a18713dec7e1ed623dabfe6fd31e0b3d8b0e0007dce656d958d2e6f663f2ec63` | `4b1be93bacc2b8a1146eb72af3f8ad7143e082b101d12e96bbf4e14ea24b8d0b` | member | not pinned |
| `chorais/runtime/policy_violation_handler.py` | `96d216a85aab84ad53b294922772f1116a4816a2d549c3ba923105ca72bc614f` | `6f8cba7aa1079b09634442f870e0bfbab0a5946d3a7a124a1718d48cca823328` | member | not pinned |

No other product surface was touched. No `build/lib/chorais/` surface was
touched. The XM8 manifest file itself is unchanged (digest verified above).
No M7 pin correction was performed (commission §9 prohibition honoured).

Test-side files touched (NOT XM8 members — manifest contains only product
surfaces; verified against `tests/fixtures/mvp/lockdown_manifest.json`, whose
405 entries contain no `tests/` paths):

- `tests/unit/test_ws7_m1_governance_evidence.py` — NEW, F01..F24.
- `tests/unit/test_ws6c_governed_agreement.py` — one EMJ-W11 conflict
  reconciliation (see D12 ratification item R1).
- `tests/unit/test_emr_accepted_output_journal.py` — one EMJ-W11 conflict
  reconciliation + one `__all__` contract alignment (see D12 items R1, R2).

### Implementation population (per commission §9.1 permitted purposes)

1. `runtime_classes.py` — additive typed evidence representation:
   `GovernanceEnforcementPoint` (4-value Literal + tuple),
   `GovernanceDecisionValue` (3-value Literal + tuple:
   `admitted`/`refused`/`excluded`), `GOVERNANCE_EVIDENCE_SCHEMA_VERSION =
   "ws7-governance-evidence:1.0"`, `GovernancePolicyAttribution` and
   `GovernanceEvidenceRecord` TypedDicts, keyword-only builders
   `governance_policy_attribution(...)` and `governance_evidence_record(...)`
   (ValueError on unknown enforcement point or decision; absent optional
   fields are omitted, never fabricated).
2. `accepted_output_journal.py` — additive governance-evidence namespace:
   frozen `GovernanceEvidenceRecord` dataclass (journal-side, aliased in
   stage_executor as `JournalledGovernanceEvidence` to avoid the TypedDict
   name collision), separate `_governance_evidence` dict namespace,
   `record_governance_evidence` (execution-scope guard → ValueError;
   write-time digest verification; identical same-key duplicate is
   idempotent; same-key different-digest raises `JournalConflictError`),
   `lookup_governance_evidence`, `governance_evidence_records()` (isolated
   copies), `verify_governance_evidence_integrity`,
   `collective_results()`/`collective_outcomes()` accessors. Existing
   accepted-output journal identity keys and digest contracts unchanged.
3. `stage_executor.py` — governance attribution at existing dispatch
   boundaries via helper `_ws7_record_governance_evidence(...)` wired at four
   existing decision points (DP-2, DP-3, DP-5, DP-6 — see D04/D05). No
   admission ordering, refusal eligibility, retry, routing, provider
   dispatch or ceiling behaviour changed.
4. `admissibility.py` — admission evidence carriage: `evaluate_admissibility`
   gains defaulted kwarg `enforcement_point="runtime_admission"` (default
   preserves existing callers) and builds an evidence record + digest on
   `last_governance_evidence` / `last_governance_evidence_digest` attributes.
   RAE has no journal; the record is returned on the engine, not journalled.
5. `trace_governance.py` — additive report-only consistency check
   `check_governance_evidence_trace_consistency(events) -> TraceGovernanceReport`
   (vocabulary, policy presence/absence classification, forbidden
   timestamp/sensitive metadata key families). Report-only; no runtime
   wiring; legacy traces without markers produce no violations.
6. `policy_violation_handler.py` — refusal attribution without changing
   enforcement: `handle(...)` (and Protocol) gains defaulted kwarg
   `enforcement_point="authoring_validation"` validated against the
   vocabulary; evidence record built only when `context.trace_id` is
   non-empty (behaviour-preservation guard for wrapper use); additive
   diagnostics keys (`enforcement_point`, `governance_attribution`,
   `governance_evidence`, `governance_evidence_digest`) and additive trace
   metadata keys. Event-id format and action resolution unchanged (15/15
   handler tests pass).

### IMP10..IMP16 completion

| Gate | Evidence |
|---|---|
| IMP10 governance identity contract specified | D02 |
| IMP11 enforcement-point mapping specified | D04 |
| IMP12 policy metadata absence semantics specified | D03 |
| IMP13 journal identity/integrity compatibility verified | D06; EMR suites 64/64 post-edit |
| IMP14 replay governance boundary verified | D07; F19..F22 |
| IMP15 targeted regression baseline recorded | D12 |
| IMP16 no excluded surface requires modification | D01 (six surfaces only); git status shows exactly the commissioned population |

---

## W7-M1-D02: Governance Decision Identity Contract

### Identity tuple

Journal-side record key (frozen dataclass, immutable once written):

```
(execution_id, stage_id, invocation_id, subject_id, enforcement_point, decision_sequence)
```

Absent dimensions are stored as `""`. This tuple is disjoint from the
existing accepted-output journal identity namespaces (accepted outputs,
collective results/outcomes); no existing journal identity key was changed,
re-keyed or re-used (commission §5.1 restrictions).

### decision_id format

```
governance:{execution_id}:{stage_id}:{invocation_id}:{enforcement_point}:{decision_sequence}
```

- **Deterministic within the execution:** all components derive from the
  execution context and journal state; no process-global mutable counter and
  no random generation (commission §5.1).
- **Distinct across independent decisions:** the per-execution
  `decision_sequence` distinguishes multiple decisions under one policy
  (F06). The sequence is `len(journal.governance_evidence_records())` —
  derived from journalled state, not instance state, so it is replay-stable.
- **Stable across recorded replay:** a replay of the same recorded decisions
  re-derives the same sequence ordering from its own journal namespace.
- **Execution-scope bound:** the journal is keyed per execution id; cross-
  execution identity isolation is demonstrated by F14.

### Minimum accepted identity dimensions

The commission asked Zed to determine the minimum accepted tuple. The
determined minimum is the six-dimension journal key above plus the
`decision_id` string. Rationale: `enforcement_point` and
`decision_sequence` are required to make two decisions under one policy
distinct (F06); `stage_id`/`invocation_id`/`subject_id` bind the decision to
its governed subject and execution scope (AC05/AC06); `execution_id` scopes
the journal namespace itself. Any dimension omitted would permit identity
collision in the fixtures that exercise it.

### Builder validation (typed, fail-explicit)

`governance_evidence_record(...)` raises `ValueError` for an unknown
enforcement point (F15) or unknown decision value (F16). Absent optional
fields (`stage_id`, `invocation_id`, `subject_id`, `resource_id`,
`evidence_digest`) are omitted from the payload entirely — the WS-3
omission/discriminator approach (commission §3 mandatory absence semantics).

### Record schema (logical)

`schema_version = "ws7-governance-evidence:1.0"` with fields: `decision_id`,
`execution_id`, `enforcement_point`, `decision`, `execution_disposition`,
`policy` (attribution sub-record), and optional `stage_id`, `invocation_id`,
`subject_id`, `resource_id`, `evidence_digest`. The commission §3 example
was reconciled against existing accepted journal/trace contracts as directed;
this representation is the M1 evidence contract and is additive to — not
frozen over — existing public schemas.

---

## W7-M1-D03: Policy Identity and Version Evidence

`GovernancePolicyAttribution` carries: `identity_present`, `identity`,
`version_present`, `version`, `absence_reason`, `evidence_source`.

### Attribution precedence (mirrors the X.9 envelope precedence)

Two attribution sources exist, matched to their enforcement context:

1. **Canonical execution path (stage_executor DP-2/DP-3/DP-5/DP-6):**
   identity = `initial_payload.metadata.governance.governanceId` →
   `context.governance_profile_id`; version =
   `initial_payload.metadata.governance.governance_schema_version` →
   `context.default_governance_schema_version`. `evidence_source` =
   `authored_governance_map` when either value came from the authored map,
   else `runtime_context_default`.
2. **Runtime admission engine (admissibility.py):** identity =
   `"runtime_governance_envelope"` (the governing object itself), version =
   `rge.runtime_version` (blank → absence reason
   `no_runtime_version_available`), `evidence_source` =
   `runtime_audit:{policy_source}`.
3. **Authoring validation (policy_violation_handler):** identity from
   `governanceMetadata['governanceId']` → `governance_profile_id`; version
   from `governanceMetadata['governance_schema_version']` →
   `default_governance_schema_version`; `evidence_source` =
   `runtime_governance_metadata` / `runtime_context_default`.

### Absence semantics (commission §6)

| Condition | absence_reason | Behaviour |
|---|---|---|
| No governance metadata at all | `no_governance_metadata_available` | decision preserved, evidence records explicit absence |
| No policy identity derivable | `no_policy_identity_available` | decision preserved |
| No policy version derivable | `no_policy_version_available` | decision preserved |
| Blank runtime version in RAE | `no_runtime_version_available` | decision preserved |

No default policy version is ever fabricated; a missing version is never
silently classified as an invalid decision (commission §6). F03/F04
demonstrate the positive and contract-level negative paths.

**Documented limitation (honest boundary):** on the canonical execution path,
`PersonaRuntimeContext.governance_profile_id` is required non-empty, so a
policy-identity absence is not producible through the canonical fixture path.
F04 therefore evidences identity absence at the contract level (builder +
journal acceptance of the `no_policy_identity_available` classification) and
is documented as contract-level evidence in D10. This is a property of the
existing required context field, not of the M1 contract.

Policy identity is distinct from policy decision identity: one policy
produces multiple independently attributable decisions (F06: two decisions
under `gov-m1-full` carry distinct decision ids differing in
`decision_sequence`).

---

## W7-M1-D04: Enforcement-Point Attribution

The commissioned four-value vocabulary is implemented as
`GOVERNANCE_ENFORCEMENT_POINTS` and validated at every evidence-construction
site (ValueError on unknown values — F15):

| Value | Meaning (commission §4) | Wiring |
|---|---|---|
| `authoring_validation` | Authored contract or IR validation | policy_violation_handler default (F07) |
| `runtime_admission` | Governance admission before execution | DP-2 admitted marker resolution; DP-3 binding refusals routed through `_ws3a_emit_refusal` when the refusal code starts `runtime.policy.`; admissibility engine default (F08) |
| `dispatch_validation` | Final governed validation before invocation | DP-5 X.9 provider-admission refusal; DP-6 tool-policy refusal (F09) |
| `replay_revalidation` | Current governance decision before recorded reuse | admissibility engine explicit kwarg (F10) |

Binding rules honoured:

- Each recorded enforcement point reflects the actual enforcement operation
  (DP-2/DP-3 record at marker resolution / binding-refusal emission — the
  runtime-admission gate; DP-5/DP-6 record at the final pre-invocation
  validation; F10 records an explicit replay revalidation).
- One decision = one record; multiple evidence consumers do not duplicate
  decisions. The same refusal is never recorded twice under different
  enforcement points (DP-5 and DP-6 are distinct enforcement operations by
  construction).
- The vocabulary did not change existing admission ordering: DP-2 records
  evidence *after* the governance outcome is determined, before the marker
  resolves; no gate was added, moved or reordered. Admission/refusal
  behaviour is regression-verified unchanged (D11, D12).
- Legacy records remain compatible: the trace metadata additions are
  additive keys; legacy events without markers produce no
  trace-governance violations (legacy tolerance in
  `check_governance_evidence_trace_consistency`).

### Ingress qualification (commission §7)

The existing ingress-stage policy-event carve-out was assessed and tested but
NOT narrowed (separate Authority determination required for any behavioural
change). The conflict is recorded as a continuing milestone-gated dependency;
`check_governance_evidence_trace_consistency` exposes the trace-consistency
signal that a future narrowing decision will consume. No carve-out code was
modified.

---

## W7-M1-D05: Governed Subject and Execution Correlation

Every record carries, where available and never fabricated:

| Field | Source |
|---|---|
| `execution_id` | `context.trace_id` (RAE: its execution identity) |
| `stage_id` | enforced stage |
| `invocation_id` | invocation index within the stage |
| `subject_id` | `context.persona_id` (RAE: `initiator_identity` → `effective_execution_identity`) |
| `resource_id` | DP-2/DP-3: the binding reference; DP-5: `{provider_name}:{model_name}` or provider; DP-6: `request.tool_id`; RAE: `rge:{rge_hash}` |
| `decision` | `admitted` / `refused` / `excluded` |
| `execution_disposition` | `reference_resolved`, `dispatch_permitted`, `not_dispatched`, `run_terminated`, `violation_warned` |

AC05/AC06 are evidenced by F01..F06, F08..F10 (subject/resource/correlation
assertions on real records) and F15/F16 (typed validation of the record
contract itself).

---

## W7-M1-D06: Governance Evidence Integrity

Digest conventions (commission §8.1): canonical-JSON SHA-256 via the public
`output_digest` (identical implementation to the accepted-output journal's
digest — never the private `_digest`). Evidence payloads are JSON-safe
(strings/ints/bools) and pass through `canonical_payload` when carried in
trace metadata.

Demonstrated properties (fixtures F11..F16):

- **Deterministic serialisation / stable digests:** F11 (repeated recording
  of identical evidence → idempotent, same digest).
- **Write-time verification:** `record_governance_evidence` verifies the
  supplied digest against the recomputed digest of the evidence payload at
  write time; mismatch is fail-explicit.
- **Same-identity/same-digest idempotency:** F11.
- **Same-identity/different-digest conflict:** F12 — `JournalConflictError`.
- **Tamper rejection:** F13 — post-write mutation of the frozen record
  detected by `verify_governance_evidence_integrity` (digest mismatch).
- **Execution-scope isolation:** F14 — evidence recorded under one execution
  id is not visible under another; copy isolation of returned records.
- **Typed validation:** F15 (enforcement point), F16 (decision vocabulary).

**Existing journal contracts unchanged:** accepted-output journal identity
keys, digest contracts and namespaces were not modified. The
governance-evidence namespace is additive and separate. F23/F24 and the EMR
suites (64/64) demonstrate no legacy journal regression.

---

## W7-M1-D07: Replay Governance Separation

Commission §8.2 requirements and their evidence:

- **Historical governance evidence preserved:** journalled records are
  immutable (frozen dataclass; digest-verified on read). F19: a historical
  `admitted` decision is unchanged when a current revalidation refuses.
- **Current replay-admission decisions recorded separately:** current
  revalidation produces a NEW decision at the next sequence position; the
  historical record is never rewritten (F19, F20).
- **Both events distinguished:** the `replay_revalidation` enforcement point
  distinguishes current decisions from historical `runtime_admission` records
  (F10, F19, F20).
- **Zero provider calls for recorded reuse:** F17 (refused member → zero
  provider calls) and F21/F22 (reconstruction from recorded evidence only,
  no execution started, no provider call).
- **No Registry/CSP rediscovery in evidence reconstruction:** the
  reconstruction contract consumes journalled evidence records only (F21's
  `_reconstruct` helper); F14/F22 demonstrate tampered/mismatched evidence
  rejection.
- **No historical decision silently recalculated and substituted:** F19/F20
  (historical refusal + current permissive policy → no fabricated historical
  admission; historical admission + current refusal → historical record
  unchanged).

**Out-of-scope boundary (recorded honestly):** the full replay harness
(`replay_harness.py`, `replay_contract.py`, `runtime_loop.py`) is outside the
six-surface certified grant and was NOT modified. Replay-side *consumption*
of governance evidence by the existing replay machinery is therefore
demonstrated at the contract and journal level (F10, F19–F22, the
admissibility engine's `replay_revalidation` point) rather than by wiring the
existing replay harness to the new evidence namespace. Wiring replay-harness
consumption requires surfaces outside the M1 grant and is recorded as a
follow-on item for the appropriate later milestone (W7-M6, Evidence Integrity
and Replay) under its own certified-surface schedule. No replay promise was
weakened: all existing EMR replay suites pass (D12).

---

## W7-M1-D08: Refusal and Exclusion Conformance

Mandatory invariants (commission §7) — all demonstrated:

- **Refused operations do not execute:** F09 (tool dispatch refused,
  `not_dispatched`), F17 (refused member, zero provider calls).
- **Refusal does not become agreement dissent:** F18 — collective evaluation
  with all members refused: excluded from the agreement population
  (`participants: 0`, `eligible_participants: []`), zero dissent entries;
  every governance-evidence record for the execution is a
  `dispatch_validation` refusal with `not_dispatched`.
- **Refusal does not confer retry eligibility:** no retry machinery was
  touched; refusals carry no retry affordance; the four retry surfaces are
  unchanged.
- **Refusal does not become handler-eligible through evidence conversion:**
  evidence records are not errors and carry no handler eligibility; no
  error-code conversion was introduced in M1.
- **Refusal does not silently become a generic successful outcome:** F09/F17/
  F18 all assert explicit error/exclusion outcomes.

Refusal vocabulary and enforcement behaviour preserved: existing
`runtime.policy.*` refusal codes, admission ordering and governance refusal
precedence unchanged (D11/D12 regression evidence).

---

## W7-M1-D09: W7-M1-AC01..AC16 Matrix

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| AC01 | Governance decision identity deterministic | PASS | F05, F06; D02 identity derivation |
| AC02 | Policy identity and version attributable where available | PASS | F01, F02, F08, F09, F10 |
| AC03 | Missing policy metadata represented explicitly | PASS | F03, F04 (+ RAE blank-version absence path) |
| AC04 | Enforcement point correctly classified | PASS | F07..F10, F15 |
| AC05 | Governed subject/resource identity preserved | PASS | F01, F02, F08, F09, F10 |
| AC06 | Execution/stage/invocation correlation correct | PASS | F01, F02, F06, F09, F10 |
| AC07 | Admission/refusal semantics unchanged | PASS | D11/D12 regression; DP-2 records after outcome determination; no gate moved |
| AC08 | Governance evidence digest reproducible | PASS | F01, F08, F10, F11 (digest = `output_digest(dict(evidence))`) |
| AC09 | Duplicate identical evidence idempotent | PASS | F11 |
| AC10 | Conflicting same-identity evidence rejected | PASS | F12 (`JournalConflictError`) |
| AC11 | Tampered governance evidence rejected | PASS | F13, F22 |
| AC12 | Historical and current replay governance distinct | PASS | F19, F20 (+ F10 `replay_revalidation`) |
| AC13 | Replay makes zero provider/Registry rediscovery calls | PASS | F17, F21, F22 |
| AC14 | GOV1-01..10 non-regression passes | PASS | F23 + D11 |
| AC15 | Legacy WS-1..WS-6 compatibility passes | PASS | F24 + D12 full targeted table |
| AC16 | XM8/M7 drift fully attributed | PASS | D12 interim drift ledger; zero unexplained drift |

**16/16 PASS.**

---

## W7-M1-D10: W7-M1-F01..F24 Fixture Evidence

Executable evidence: `tests/unit/test_ws7_m1_governance_evidence.py` —
`24 passed` (final run in this session). Every fixture records authored or
constructed input, expected typed result, actual result, decision identity,
enforcement point, policy attribution, digest where applicable, and
provider-call counts where the scenario involves dispatch. Component-only
evidence does not substitute for canonical execution fixtures: Groups A–D
use the canonical `DefaultStageExecutor` pathway (F04 and F15/F16 are typed
contract validations by design, documented as such; F04's canonical-path
impossibility is explained in D03).

| Fixture | Scenario | Expected result | Actual |
|---|---|---|---|
| F01 | Governance admission, complete policy metadata | Attributable decision (`runtime_admission`, `admitted`, policy `gov-m1-full`/`1.0`) | PASS |
| F02 | Governance refusal, complete policy metadata | Attributable refusal | PASS |
| F03 | Missing policy version | Explicit absence (`no_policy_version_available`), no fabrication | PASS |
| F04 | Missing policy identity | Explicit absence classification | PASS (contract-level; see D03 limitation note) |
| F05 | Repeated deterministic execution | Stable evidence identity | PASS |
| F06 | Two decisions under one policy | Distinct decision IDs (sequence component) | PASS |
| F07 | Authored validation refusal | `authoring_validation`; action resolution unchanged (terminate, `policy_violation_fatal`); additive trace attribution | PASS |
| F08 | Runtime admission refusal | `runtime_admission` | PASS |
| F09 | Dispatch-time refusal | `dispatch_validation`, `not_dispatched`, resource `echo` | PASS |
| F10 | Replay governance (RAE, explicit + default) | `replay_revalidation` / default `runtime_admission`; RAE subject `user.alex`, `rge:` resource, policy `runtime_governance_envelope`/`X.5.8.8` | PASS |
| F11 | Same identity, same digest | Idempotent | PASS |
| F12 | Same identity, different digest | Explicit conflict (`JournalConflictError`) | PASS |
| F13 | Tampered evidence payload | Integrity failure | PASS |
| F14 | Execution identity mismatch / cross-scope | Isolation failure | PASS |
| F15 | Invalid enforcement point | Typed validation failure (builder + handler) | PASS |
| F16 | Invalid governance decision vocabulary | Typed validation failure | PASS |
| F17 | Refused member before dispatch | Zero provider calls | PASS |
| F18 | Governance refusal in collective evaluation | Excluded, not dissent; all records `dispatch_validation`/`not_dispatched` | PASS |
| F19 | Historical admission + current replay refusal | Historical decision unchanged; new decision at next sequence | PASS |
| F20 | Historical refusal + current permissive policy | No fabricated historical admission | PASS |
| F21 | Replay reconstruction, valid evidence | Correct reconstruction, zero provider calls | PASS |
| F22 | Replay with tampered evidence | Explicit failure | PASS |
| F23 | GOV1-01..10 population | All pass unchanged (full WS3A class ≥27) | PASS |
| F24 | Legacy WS6-C collective execution | Behaviour unchanged (all 10 WS6-C classes, ≥57) | PASS |

**24/24 PASS.** During fixture bring-up the following defects in the fixture
harness itself were found and corrected (test-side only, no product impact):
governed payloads dropped ordinary input data (binding resolution), two
`RuntimeState()` constructions missing the required `current_stage_id`, a
dead-code line in F18, an incorrect WS6-C class name, and an incomplete WS6-C
class enumeration (7 of 10 classes) — the final F24 enumerates all ten
WS6-C TestCase classes (57 tests).

---

## W7-M1-D11: GOV1-01..10 Non-Regression

- GOV1-01..10 live in `tests/unit/test_ws3a_binding_realisation.py`
  (GOV1-01/02 via the C8A matrix), identified at IMP09.
- Pre-edit baseline: `-k gov1` population 8/8; full class 27/27.
- Post-edit (final): `-k gov1` 8/8; full class 27/27; F23 in-process
  execution of the full class: zero failures, ≥27 tests.
- Every original assertion preserved (test file untouched for this suite —
  `test_ws3a_binding_realisation.py` is NOT in the modified file set).
- No governance bypass: admission/refusal semantics regression-verified
  (AC07); DP-2/DP-3 evidence recording happens strictly after the governance
  outcome is determined and can neither admit a refused invocation nor
  refuse an admitted one.
- Existing binding and admission contracts preserved: WS-3 full suite 27/27;
  WS5-A persona dispatch 56 passed + 4 subtests; WS6-D targeted population
  174/175 (sole failure is the pre-existing, out-of-scope stale-pin
  condition — see D12); WS6-C 57/57; EMR 64/64; trace 33/33.

**No GOV1 regression. M1 acceptance not blocked.**

---

## W7-M1-D12: Targeted Regression and XM8 Drift

### Targeted regression (final post-edit state)

| # | Suite | Result | Notes |
|---|---|---|---|
| 1 | x883 governance authoritative + x548b policy violation handler + WS3A realisation + x5520 default scena generation | 53/53 | superset of the pre-edit suite-1 composition; all pass |
| 2 | WS3A `-k gov1` | 8/8 | GOV1 population |
| 3 | WS6-D d1/d4a/d4b/d5/d6 | 174/175 (12 subtests) | sole failure = pre-existing `test_ds18_xm8_manifest_unchanged` (stale `_XM8_MANIFEST_SHA256` test constant vs actual `43060214…`); **pre-existing, NOT M1-caused, NOT fixable under M1** |
| 4 | WS6-C (governed_agreement + emr_collective_replay) | 57/57 | after EMJ-W11 reconciliations (R1) |
| 5 | WS5-A (dispatch + e2e + sf3b CLI) | 56 passed + 4 subtests | all pass (compacted handoff recorded 53+4; current full three-file run is 56+4, zero failures — recorded as actual) |
| 6 | WS-3 full realisation | 27/27 | |
| 7 | EMR (accepted_output_journal + replay_reuse + ws6c_emr_collective_replay) | 64/64 | after R1/R2 |
| 8 | Trace governance (x547b + x55c28) | 33/33 | |
| 9a | WS6-C M7 pin byte-identity | 22/23 | 1 expected failure: M7 byte-identity for the two pinned surfaces (`stage_executor.py`, `accepted_output_journal.py`) — attributed M1 drift, NO re-pin performed |
| 9b | XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | 6 failed / 3 passed (405 subtests) | the 6 SUBFAILED paths = exactly the six commissioned surfaces — attributed M1 drift |
| — | W7-M1 fixtures | 24/24 | this milestone |
| — | Runtime governance golden (x587 + x588) | 7 passed + 17 subtests | additional assurance |

Per the commission §14 regression policy, the complete unit suite was **not**
run at M1; the next mandatory full suite remains W7-M7 unless an authorised
parser-regeneration cycle occurs. No parser regeneration occurred.

### XM8 interim drift ledger

Manifest: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`
— **UNCHANGED**, 405 members, X.M.8, locked. No manifest edit, no re-freeze,
no M7 pin correction.

Drifted members (all six are the commissioned M1 surfaces; start digests
verified at IMP05 against commission §9.1):

| Member | From (commission) | To (final) | Attribution |
|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `a283bce4…` | `ddffd13d…` | M1 DP-2/3/5/6 evidence wiring (commission-authorised) |
| `chorais/runtime/accepted_output_journal.py` | `0269b66b…` | `8b7edba1…` | M1 governance-evidence namespace (commission-authorised) |
| `chorais/runtime/admissibility.py` | `ed242a13…` | `b8d145fd…` | M1 admission evidence carriage (commission-authorised) |
| `chorais/runtime/trace_governance.py` | `1538c455…` | `7dc3013a…` | M1 report-only consistency check (commission-authorised) |
| `chorais/runtime/runtime_classes.py` | `a18713de…` | `4b1be93b…` | M1 typed evidence representation (commission-authorised) |
| `chorais/runtime/policy_violation_handler.py` | `96d216a8…` | `6f8cba7a…` | M1 refusal attribution (commission-authorised) |

M7-pin status: `stage_executor.py` and `accepted_output_journal.py` are
additionally M7-pinned; both byte-identity checks fail as expected and are
attributed above. **Reconciliation and re-pin remain reserved for the W7-M7
final preservation acceptance.**

New XM8 membership candidates: the new test file
`tests/unit/test_ws7_m1_governance_evidence.py` is NOT an XM8 member (no
`tests/` paths in the manifest). No new membership admission was performed;
per-milestone candidate assessment remains a continuing gate (G5).

### Items requiring Authority ratification at the M1 checkpoint

**R1 — Two EMJ-W11 test reconciliations (test-side only; promises preserved
verbatim).** Pre-M1, `tests/unit/test_ws6c_governed_agreement.py::test_refused_members_cannot_reach_agreement`
and `tests/unit/test_emr_accepted_output_journal.py::test_emj_w11_e2e_i4_governance_refusal_excluded`
asserted `journals_for_execution_id(...) == []` — journal *non-existence* for
all-refused executions. The commissioned DP-5 refusal evidence necessarily
creates a journal object for the execution (with EMPTY accepted-output
namespaces: `records() == []`, `collective_results() == []`,
`collective_outcomes() == []`). The commissioned evidence contract and the
literal non-existence assertion are inherently in conflict (the conflict is a
property of the commissioned scope, not a defect). Both assertions were
amended minimally to assert the empty accepted-output namespaces instead of
journal non-existence, with comments citing the commission; the EMJ-W11
promise (no accepted outputs, no collective results/outcomes for refused
executions) is preserved verbatim. Both suites returned to baseline (57/57
WS6-C, 46/46 journal-file subset within the 64/64 EMR run). **Zed requests
Authority ratification of these two test-side reconciliations.**

**R2 — `GovernanceEvidenceRecord` removed from the journal module's
`__all__`.** The journal-side dataclass name collides with the
runtime_classes TypedDict of the same name (both required by the commissioned
design). The dataclass was removed from `accepted_output_journal.__all__`
(frozen EMJ-W12 `__all__` contract) while remaining directly importable;
consumers alias it (`as JournalledGovernanceEvidence`). The EMR `__all__`
contract test passes. **Zed requests Authority ratification of this
contract-surface alignment** (name remains importable; only the explicit
`__all__` advertisement changed).

**R3 — Suite composition drift vs compacted handoff:** suite 1 recorded as a
documented superset (53/53) and suite 5 recorded at its actual current value
(56+4). No failure is concealed; both deltas are composition/counting only.

---

## W7-M1-D13: Risk and Rollback Assessment

| Risk | Control | Outcome |
|---|---|---|
| R01 governance decision changes | Pre/post admission/refusal outcome comparison across all governance suites | No outcome change |
| R02 fabricated policy metadata | Explicit presence/absence classification; F03/F04 negative paths | No fabrication |
| R03 decision identity collision | Sequence component + journal-key uniqueness; F05/F06 | No collision |
| R04 journal incompatibility | Legacy record fixtures; EMR 64/64; accepted-output namespaces untouched | Compatible |
| R05 trace schema drift | Additive metadata keys only; no new event kinds; trace suites 33/33; deterministic event-id format unchanged (x548b 15/15) | No frozen-compatibility break |
| R06 governance bypass | Refusal negative paths F09/F17/F18; AC07 | No bypass |
| R07 replay identity mismatch | Isolation tests F14; separation F19/F20; tamper rejection F13/F22 | Isolated |
| R08 XM8 drift | Interim drift ledger above; manifest digest re-verified | Fully attributed |
| R09 M7 pin mismatch | Attributed; no premature re-pin (reserved to W7-M7) | Controlled |
| R10 scope expansion | Six-surface grant enforced; git status shows exactly the commissioned population + test files | No expansion |

**Rollback posture:** the pre-M1 anchor (HEAD `486da516`) is verified; only
authorised M1 changes exist in the working tree. If remediation were required,
rollback would restore only the six commissioned surfaces to their §9.1
digests, preserve additive governance records, recompute protected digests and
re-run legacy governance regression. No destructive reset was needed; none was
performed.

---

## W7-M1-D14: Final Milestone Recommendation

**Disposition: GREEN.**

W7-M1 is complete within its commissioned boundary: governance-decision
identity, policy identity/version attribution, four-value enforcement-point
classification, governed subject/resource correlation, canonical-JSON SHA-256
evidence integrity, idempotency/conflict/tamper semantics, and
historical/current replay governance separation — all delivered with 16/16
acceptance gates, 24/24 executable fixtures and GOV1-01..10 non-regression.
Governance admission and refusal behaviour is unchanged. XM8 drift is fully
attributed with the manifest untouched.

Three items are submitted for Authority ratification with this report (D12
R1, R2, R3). No milestone dependency was silently discharged: RQ-5 (pre-M6),
pause #6 (pre-M5), AD-5 (pre-M4), retry INV-1/3/5/6 (separate authority), XM8
candidates (per-milestone), AD-7 (M4) and routing ambiguity (M4) all retain
their gates.

**Request: CONTINUE — release W7-M2 (canonical error taxonomy) under a
separate Authority commission. Zed STOPS before W7-M2.**

---

## Recording appendix

- Session log and Working State appends follow this report (additive only).
- No new `.fugue/work/` population was created (pre-existing WS6-D scratch
  files remain as inherited debris).
- FCQR statuses unchanged: R-17 OPEN, R-27 OPEN, R-28 CLOSED, R-29 OPEN
  (designated WS-7 destination), R-30 OPEN.
- All thirteen standing pauses remain binding; none lifted; no pause
  exception requested at M1.
- WS-LE remains unified, post-WS-7 and unopened.
- No remote push or publication was performed.

**End of WS7-M1-IMPLEMENTATION-REPORT-01.**
