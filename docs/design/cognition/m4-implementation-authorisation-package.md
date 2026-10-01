# M.4.3 — Implementation Authorisation Package

**Batch:** HITL-3 / Batch M · **Tranche:** M.4 (Delegation Boundary Design and
Implementation) · **Phase:** M.4.3
**Prepared:** 2026-09-29 · **Prepared by:** Zed (GC) · **For:** Calum
(figurativelycthulhu, tech lead)
**Mode:** DESIGN — M-S7 remains closed for code. This package requests
implementation authority; nothing has been mutated.
**Status:** ACCEPTED (2026-09-29) — DR-1 APPROVED; D-8 FULLY RATIFIED
(counter scope: per scena execution); S7 extraction clarification recorded;
no blockers identified — awaiting the implementation-mode directive.

---

## 0. Purpose

The M.4.2 review rulings (session log §16.9; design-package §18) amended the
M.4.1 stage schedule and issued the directive: *"Proceed to M.4.3
implementation authorisation preparation. Pause under M-S7 pending execution
directive."*

This package is what the directive needs to specify. It contains:

1. the amended stage schedule (§1) — per-stage mutation surface, authority
   requested, validation, rollback;
2. Mode A/B CLI architecture confirmation (§2 — R7/R8);
3. the V2-role confirmation finding (§3 — R1 embedded instruction);
4. decision requests (§4) — items requiring a tech-lead ruling, surfaced not
   decided (Ruling 3 decision-package model);
5. inputs the implementation-mode directive should carry (§5);
6. compliance inventory (§6).

Nothing here re-opens a ruled decision. ADR-0092, Q-M4-1, D-1…D-10 and
R1–R12 are treated as settled.

---

## 1. Amended Stage Schedule

The M.4.1 stage set as amended by the M.4.2 review rulings. The original plan
is preserved in readiness §6 (with a pointer note); the readiness §12
amendment record agrees with this table, which is the authoritative schedule.

| # | Stage | Ruling basis | Mutation type |
|---|---|---|---|
| S1 | Contract family + packaging fix | unchanged (R12 approval) | creation (proved) + fix |
| S2 | NATOS delegation kinds — **V1-only** | R1 | extension (V1) |
| S3 | Chorais seam wiring (persona gate → facade ingress) | D-1, R5 | mutation |
| S4 | D-8 determinism identity lifecycle | D-8 provisional; **gated on DR-1** | extension |
| S5 | Pseudo-envelope retirement (amended sequencing) | D-10 as amended by R9 | retirement |
| S6 | Renderer query wiring | R10 (pulled forward) | repair (small) |
| S7 | Mode B CLI uplift | R6/R7/R8 (new stage) | uplift + wiring |
| S8 | Provider invoker authority retirement | R2 (new stage) | retirement |

### S1 — Contract family + packaging

- **Mutation surface:** `cognition/delegation/contracts.py` +
  `cognition/delegation/__init__.py` (the sole approved creation); packaging
  fix — add missing `cognition/crc/__init__.py` and
  `cognition/replay/__init__.py`; populate `cognition/contracts/__init__.py`
  exports (MP-5).
- **Authority requested:** create — M.4.2 proved by elimination that no
  authoritative owner exists (ownership review WS A/WS F). The D-3 caveat is
  mandatory in the module docstring: physically resident in Cognition,
  conceptually a Boundary Contract, not a Cognition internal type; the single
  sanctioned production Chorais→cognition import direction.
- **Validation:** contract materialise/de-materialise round-trip tests;
  import-direction guard (engine remains chorais-free; the registry-resolution
  layer's existing `chorais.core_identity` / `chord.stdlib.loader` imports are
  the recorded M.4.2 exception, unchanged); packaging import test.
- **Rollback:** additive — stop importing; no deletions required.

### S2 — NATOS delegation kinds (V1-only)

- **Mutation surface:** `chorais/chorais/natos/natos_envelope.py` — extend the
  V1 `NatosEnvelopeType` taxonomy (a `# Delegation` group adjacent to the
  existing `# Call` group, :60-66) and any kind registration the V1 envelope
  carries. **V2 is untouched** (R1); no V3; no second delegation
  representation.
- **Authority requested:** extend the V1 taxonomy.
- **Validation:** NATOS kind conformance tests (schema validation; versioning
  round-trip).
- **Rollback:** additive — stop materialising kinds; no schema deletions.

### S3 — Chorais seam wiring

- **Mutation surface:** `chorais/chorais/runtime/persona_executor.py` (X.9
  gate region :326-405 — the D-1 persona-gated seam); `cognition/engine/runtime.py`
  facade ingress extension (:36-96); runtime-hub resolution **activation**
  (R5 — the `cognition/registry/resolve.py` runtime-hub preference :159-181 is
  activated by Chorais-side wiring, not replaced; no parallel resolution
  path; the bridge consults `DelegationProfile`
  (`chorais/chorais/runtime/orchestration/identity_governance.py:597-607`)
  rather than re-creating policy, per R4).
- **Authority requested:** mutate/extend the named existing surfaces; no new
  bridge-mechanism files.
- **Validation:** seam round-trip through persona + cluster execution; X.9
  gate still blocks on refusal (`PersonaProviderError` path preserved);
  first-success arbitration unchanged; runtime loop states unchanged.
- **Rollback:** the only behavioural runtime change — revert call-sites to
  the direct gate path; pre-delegation behaviour is preserved behind the seam
  call, so rollback restores today's semantics exactly.

### S4 — D-8 determinism identity lifecycle (GATED on DR-1)

- **Mutation surface:** extension of `chorais/chorais/natos/execution_identity.py`
  (delegation identity inputs per readiness §9).
- **Authority requested:** extend the identity chain; execute only after DR-1
  ratification — D-8 is PROVISIONALLY APPROVED and the delegation-counter
  scope is an open point (§4 DR-1).
- **Validation:** fresh-hub regression guard — two fresh hubs, identical
  logical inputs ⇒ identical delegation identity (extends the approved
  Q-M2.1-4 guard pattern); the x8133 guard remains green.
- **Rollback:** revert identity-chain changes; identity is computed, not
  stored canonically, so no persisted-format backout exists or is needed.

### S5 — Pseudo-envelope retirement (amended sequencing per R9)

- **Mutation surface:** retirement of the cognition pseudo-envelope stage
  (D-10 — replaced by the delegation response contract). Includes
  `cognition/execution_integration.py` (valid retirement target subject to
  implementation review).
- **Precondition (R9):** Stage 7 (Mode B CLI uplift) must complete first;
  `chorais/cli/cognition_commands.py` and `cognition_integration.py` undergo
  CLI integration review — useful ownership, command semantics and CLI
  alignment are extracted or explicitly rejected BEFORE retirement. The CLI
  files themselves are NOT retired (R6).
- **Authority requested:** retire stale implementation after the extraction
  review; XM8 pin discipline applies to the retirement.
- **Validation:** no pseudo-envelope path remains; the response-contract path
  is exercised end-to-end; the phase8b9 residual failures remain recorded
  pre-existing/out-of-scope (§3.2 disposition, M.2 closure).
- **Rollback:** restore the path; kept revertable until verified.

### S6 — Renderer query wiring (R10)

- **Mutation surface:** `cognition/provider/render.py` query-key repair
  (:29-30 region) — `DelegationRequest.query` reaches rendering.
- **Authority requested:** small isolated repair, classified
  bridge-completion repair, scope M.4 (R10).
- **Validation:** renderer USER-section test — the delegation query flows
  through to rendered output.
- **Rollback:** single-key repair, trivially revertable.

### S7 — Mode B CLI uplift (new stage per R6/R7/R8)

- **Mutation surface:** `chorais/cli/cognition_commands.py` +
  `chorais/cli/cognition_integration.py` uplift; wiring into the cognition
  engine; registration into the standard CLI setup (`chorais/cli/main.py`).
  The uplift's contents are bounded by R7/R8 and §2 below.
- **Authority requested:** mutate the two CLI files (implementation under
  review per R6 — ownership retained, command-surface concept retained);
  extend `chorais/cli/main.py` registration.
- **Validation:** Mode B smoke path through the ADR-0092 bridge (thin
  runtime-backed cognition command — not a workflow runner); no duplicated
  cognition execution logic (R8 — shared core with Mode A asserted by
  construction and asserted by test).
- **Rollback:** the uplift is isolated to CLI surfaces; reverting restores
  the current (unregistered) pre-uplift state.
- **Clarification (2026-09-29, binding):** the uplift EXTRACTS command
  ownership, CLI semantics and CLI alignment patterns; it does NOT preserve
  fabricated handlers, fabricated traces, fabricated registry output, or
  fabricated replay paths. Fabricated implementations encountered during
  extraction are discarded, not migrated.

### S8 — Provider invoker authority retirement (new stage per R2)

- **Mutation surface:** `cognition/invocation/provider_invoker.py` —
  provider-execution authority shall NOT be reused for ADR-0092 delegation
  (R2). The deterministic discipline of CEIT-1.8/CEIT-1.9 may be reused
  ("preserve discipline; retire authority").
- **Authority requested:** retire the authority surface (subject to
  implementation review; XM8 pin discipline; the surface is dormant/test-only
  per M.4.2 evidence).
- **Validation:** no production path references `provider_invoker` as the
  provider-execution authority post-S3; the `invoke_provider` name-collision
  duplicate-intent flag (HIGH RISK, duplicate-intent-matrix) is resolved by
  this retirement.
- **Rollback:** dormant surface — restoration carries no production risk.

### Sequencing proposal

S1 → S2 → S3 → S6 → S4 (on DR-1) → S7 → S5 → S8, each stage gated on its
validation being green before the next advances (readiness §8 rollback
discipline: no partial-stage advancement), closing with the C-Q7 user-run
full suite.

DECOR — sequencing recommendation:

- **Decision:** run S6 immediately after S3 (bridge demonstrability — R10);
  run S7 before S5 (R9 extraction-before-retirement); run S4 after the bridge
  exists so the guard exercises the real delegation path; run S8 last (its
  precondition is S3 proving provider authority flows through Chorais).
- **Evidence:** R10's stated reason ("the bridge is not fully demonstrable
  unless DelegationRequest.query successfully reaches rendering"); R9's
  sequencing condition; readiness §9's guard requiring identity fields;
  R2/R3 authority location.
- **Consequences:** retirement items land late in the tranche — intentional:
  replacements must exist and be validated first (D-10: "replace, do not
  preserve").
- **Options considered:** the original M.4.1 order (rejected — it places S5
  before the Mode B extraction review, violating R9, and leaves S6 late
  despite R10); a single consolidated implementation stage (rejected —
  violates stage-isolation rollback).
- **Risks:** S7 touches the two stale CLI files — bounded by the R6 review
  requirement and by rollback isolation to CLI surfaces.

---

## 2. Mode A / Mode B Architecture Confirmation (R7/R8)

Binding shape, restated for the directive:

- **One cognition implementation. One cognition runtime. One delegation
  bridge.** Mode A (`cognition/cli/main.py`, Developer Harness Mode) and
  Mode B (`chorais/cli`, Chorais Cognition Mode) share the same cognition
  execution core. The distinction is execution context, not cognition
  implementation: Mode A builds a direct cognition context; Mode B builds a
  runtime-backed context and delegates through ADR-0092.
- **Mode A** remains the clean-room harness: build cognition input envelope →
  initialise provider → execute cognition runtime → emit raw cognition
  output; no dependency upon scena, assembly, memory, abyss, workflow
  execution, or runtime orchestration. Per R2/R3, the harness's own provider
  invocation remains harness tooling — it is not the provider-execution
  authority for ADR-0092 delegation (that authority is the Chorais runtime
  per R3). Recorded here explicitly to avoid misreading it as an authority
  conflict.
- **Mode B** is a thin runtime-backed cognition command: memory access, abyss
  access, governance access, runtime registry access, context assembly, and
  delegation boundary execution. It is NOT a full workflow runner.
- **Uplift mechanics (Stage 7):** `cognition_commands.py` keeps its command
  surface but its stale Phase 8B.9 pseudo-envelope stage is replaced by the
  delegation bridge call (D-10); `cognition_integration.py` handlers are
  reviewed first (R9) for useful ownership, semantics and CLI alignment
  before any retirement of `execution_integration.py`; both files register
  into the standard CLI setup.

---

## 3. V2-Role Confirmation Finding (R1 embedded instruction)

Ruling 1 instructed: *"Confirm that V2 in design and test structures is
primarily there to ensure a versioning detection and verification capability
for future amendments rather than V2 existing as a substantial extension or
uplift to V1."*

**Verdict: CONFIRMED — with two honest nuances (§3.3).**

### 3.1 Versioning capability is V2's organising principle

- `natos_envelope_v2.py` header: "Phase 8B.10 Final Implementation" — the
  versioning-capability tranche; fragment-version tracking
  `{scena: 2, ir: 2, effective_ir: 2, runtime: 2, governance: 1}`
  (:162-168; docstring :1-11).
- `natos/versioning_enforcement.py`: `VersionEnforcementMode.RELAXED` =
  "v1 default, v2 optional" (:28-32); global singleton
  `VersionEnforcer(RELAXED)` (:235-239); `negotiate_envelope_version`
  (:210-215) — version detection, negotiation, deprecation/drift enforcement,
  live across CLI/execution/distributed versioning consumers.
- The CLI treats envelope version as a negotiation and display dimension:
  `cli/argparse_utils.py` validates `envelope_version ∈ {1, 2}` and defaults
  to 1 (:146-152, :248-252); the Phase 8B.10 colourised V2 formatter
  (`cli/envelope_formatter.py`); V2 construction consumers are CLI display
  paths (`cli/abyss_commands.py:246-272`, `cli/cognition_commands.py:252-278`,
  `cli/governance_commands.py`).

### 3.2 V2 is not the deterministic boundary-identity carrier

- `NatosEnvelopeV2.__post_init__` wall-clock-stamps `created_at` (:183-185)
  and bakes `SystemMetadata.from_current_environment()` — os, os_version,
  python_version, hostname, ip_address (:84-100) — into metadata (:193-201):
  environment-derived, non-deterministic by construction.
- V2 **does** have `to_canonical_hash()` (:291-296) — a correction to the
  initially-recorded evidence — but it hashes content including the
  wall-clock timestamp and environment metadata, so V2 identity is not
  replay-stable by construction (the same defect class repaired at the
  runtime layer in x8133, Q-M2.1-4 Option 1).
- V1 is the deterministic carrier: `id` documented "Deterministic,
  reproducible envelope ID" and `trace_hash` "Deterministic execution trace
  hash" (:160-184); `to_canonical_hash()` documented "verify that envelopes
  are stable under replay" (:228-236); SDK hydration is V1-native
  (`sdk/hydration.py:76-93` reconstructs `NatosEnvelope`, natos_version
  default "1.0.0"; `ENVELOPE_TYPE_MAP` keyed on the V1 `NatosEnvelopeType`
  taxonomy, :32-45).

### 3.3 Nuances (recorded to avoid overstating)

- **N1:** V2 is not an empty shell — it carries genuine schema additions
  (`engine_id`, `llm_providers`, the governance
  compliance/drift/slo/deprecation block, `abyss_refs` array,
  `runtime_result`, `source_file`). However these are
  versioning/diagnostics-oriented, and the wall-clock/environment elements
  make V2 unsuitable as the deterministic boundary representation. This
  supports, rather than contradicts, R1.
- **N2:** V1's replay-stability rests on construction discipline: `created_at`
  is a V1 field too; the deterministic story is carried by the documented
  id/trace_hash/canonical-hash discipline at construction sites. The D-8
  Stage 4 lifecycle (readiness §9) governs delegation identity inputs
  regardless of envelope family.

### 3.4 Conclusion

Extending V1 for delegation kinds (R1) is the correct disposition. V2 is the
versioning detection and verification capability and is not a substantial
uplift of V1; it remains untouched. No V3 taxonomy is created.

---

## 4. Decision Requests (surfaced, not decided — Ruling 3 model)

### DR-1 — D-8 final ratification + delegation-counter scope (blocking for S4)

D-8 is PROVISIONALLY APPROVED. The concrete identity lifecycle is presented
in readiness §9 (stable fields only; wall-clock excluded from the hash
representation per the `_stable_meta` x8133 precedent; metadata remains
operationally present; identity computed, not stored canonically; fresh-hub
guard; loud failure semantics — no silent fallback). One open point requires
a ruling:

| Option | Counter scope | Assessment |
|---|---|---|
| (i) **per scena execution** (recommended) | counter resets per `run_id`; matches the run_id-scoped persistence precedent (`scena_executor.py:823-885`) and the per-scena seal (X.8.1.N, `execution_envelope.py:127-137`) | replay lineage stays per-execution; no cross-execution coupling; aligns with D-7 artefact referencing |
| (ii) per hub lifetime | counter monotonic across the hub lifetime | gives global ordering but couples unrelated executions and complicates single-scena replay |

**Recommendation: Option (i) — per scena execution.**

> **RESOLVED (2026-09-29): DR-1 APPROVED. D-8 FULLY RATIFIED. Counter
> scope: per scena execution (Option (i)).** S4's ratification gate is
> lifted.

### DR-2 — Governance artefact expectations for M.4 implementation

The seam (S3) and the NATOS kinds (S2) change behaviour-visible surfaces.
Expected artefacts: XM8 re-pin of mutated surfaces and golden census where
behaviour-visible surfaces change, with any golden digest drift treated as a
governed refresh under R-C lineage / M-S9 discipline. Requesting
acknowledgement so the refresh is processed as a governed downstream
artefact, not a regression.

### DR-3 — Validation result destination (directive input)

C-Q7 closure gate: user-run full suite with result destination per the
implementation-mode directive (M.2 precedent:
`tests/results/HITL-3/Batch-M/testsuite-M2.json`). Proposed for M.4:
`tests/results/HITL-3/Batch-M/testsuite-M4.json`.

---

## 5. Inputs the Implementation-Mode Directive Should Carry

Per design-package §13.1 and the readiness §11 awaiting list:

- **Scope:** stages S1–S8 (§1), sequencing as proposed (or as amended by the
  directive).
- **Mutation authority:** per-stage authority as requested in §1; R12
  binding (mutation > extension > creation; sole approved creation
  `cognition/delegation/contracts.py`).
- **Success criteria:** the bridge is demonstrable — Chorais passes
  parameters (such as an input query) to the cognition engine; the cognition
  engine receives and can access those parameters; runs the cognition
  process; and returns output to the Chorais execution point (M.4
  directive). Mode A behaviour unchanged; Mode B registered and functional.
- **Rollback criteria:** per-stage isolation (readiness §8); no partial-stage
  advancement.
- **Validation requirements:** per-stage validation table (§1); targeted
  suites per stage; golden census where behaviour-visible surfaces change
  (DR-2); the fresh-hub guard (S4); C-Q7 user-run full suite as the closure
  gate.
- **Result destination:** DR-3.
- **Gates:** S4 blocked until DR-1 is ruled; S5 blocked until the S7
  extraction review completes (R9); retirement executions subject to
  implementation review with XM8 pin discipline.

---

## 6. Compliance Inventory

- **ADR-0092 ownership model unchanged:** Chorais orchestrates; Cognition
  executes cognition; Chorais does not perform cognition; Cognition does not
  own workflow execution.
- **M-S8:** no renames; EE-1.0 untouched; retirement targets keep XM8 pin
  discipline.
- **M-S9:** no silent semantic degradation — the X.9 gate refusal path is
  preserved (S3); the governance-contract overwrite latent concern remains
  deferred (Batch O, separate ruling).
- **M-S10:** extension beats creation — the sole creation is proved by
  elimination.
- **C-Q1/AF-6:** no new IR families; the delegation contracts are boundary
  contracts.
- **C-Q6:** round-trip authority withheld.
- **Q-M4-1 / D-rulings:** NATOS at the boundary, native internals; D-7 replay
  never re-delegates; D-4 values-in-context; D-5 narrow/annotate/recommend,
  never widen; D-9 audit-first escalation.
- **End state (R1–R12):** one bridge, one contract family, one ingress path,
  one response path, one replay path, one provider authority, one delegation
  policy owner, one registry resolution path, one cognition runtime;
  developer harness retained; Chorais cognition command added; no duplicated
  cognition execution logic.
- **Ownership authority (2026-09-29, binding):** the M.4.2 ownership review
  is authoritative; the implementation phase may not reopen ownership
  decisions; friction ⇒ extend the authoritative owner; any new ownership
  surface requires a fresh tech-lead ruling (friction candidates
  pre-dispositioned in §7).

---

## 7. Known Friction Candidates — Pre-Disposition under the Ownership-Authority Rule

Carried from the M.4.2 duplicate-intent matrix and ownership review. Per the
standing rule (2026-09-29): friction is resolved by extending the
authoritative owner; new ownership surfaces require a fresh ruling. Each
candidate below is pre-dispositioned; if a candidate materialises as a real
blocker during implementation, it is raised to the tech lead at the point of
friction (M-S7 pause discipline) rather than resolved by creation.

| # | Friction candidate | Surfaces | Pre-disposition | If friction materialises |
|---|---|---|---|---|
| F1 | `invoke_provider` name collision (HIGH RISK) | `chorais/chorais/runtime/provider_runtime.py:239` vs `cognition/invocation/provider_invoker.py:10` | RESOLVED by R2/S8 — `provider_invoker` authority retired; Chorais runtime is the sole provider-execution authority | None expected; a sequencing conflict ⇒ raise |
| F2 | `ExecutionContext` name collision (HIGH RISK) | Chorais runtime context vs `cognition/engine/contracts.py:76-91` | Neither existing context is extended for delegation — the contract family carries its own conceptual fields (ADR-0092 §4); no third context is created | If the response contract ever needs runtime execution context, EXTEND the authoritative runtime owner; insufficiency ⇒ fresh ruling |
| F3 | Engine facade vs stub duality (HIGH RISK) | `cognition/engine/runtime.py` facade (authoritative ingress) vs `cognition/engine/__init__.py:455-513` stub | Stub consolidation is M.5 (R11); S3 extends the facade only and does not delete the stub | If the import trap blocks S3 wiring ⇒ raise for an interim disambiguation ruling |
| F4 | TAB indentation in the facade file | `cognition/engine/runtime.py` | Style friction, not ownership; extensions follow file-local style | No ruling required (cosmetic) |
| F5 | Fabricated CLI surfaces | `chorais/cli/cognition_commands.py`, `cognition_integration.py` | RESOLVED by the S7 clarification — extract ownership/semantics/alignment; discard fabricated handlers, traces, registry output, replay paths | None expected |
| F6 | NATOS V1/V2 divergence risk | `chorais/chorais/natos/` | RESOLVED by R1 — V1-only extension; V2 untouched | If a needed kind exists only in V2's narrower enum, extend V1; V2 changes ⇒ fresh ruling |

---

## 8. Awaiting

1. Tech-lead review of this package.
2. **DR-1 ruling** (D-8 final ratification + counter scope) — may be issued
   together with the directive.
3. Implementation-mode directive (scope, mutation authority, success
   criteria, rollback criteria, validation requirements).
4. The executor remains **PAUSED under M-S7** pending the directive.

> **Update (2026-09-29):** item 1 RESOLVED (package ACCEPTED); item 2
> RESOLVED (DR-1 APPROVED — D-8 FULLY RATIFIED, counter scope per scena
> execution). Remaining: item 3 (the implementation-mode directive — to
> carry the DR-2 governance expectations and the DR-3 result destination);
> item 4 stands.

---

## References

`docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md` ·
`docs/design/cognition/delegation-boundary-design.md` (§18 M.4.2 ruling
record) · `docs/design/cognition/delegation-implementation-readiness.md`
(§6 original plan; §12 amendment record; §9 D-8 lifecycle) ·
`docs/design/cognition/implementation-surface-ownership-review.md` ·
`docs/design/cognition/duplicate-intent-matrix.md` ·
`docs/design/cognition/cognition-entrypoint-analysis.md` ·
`docs/design/cognition/m4-vs-m5-boundary-analysis.md` · session log §16.5–
§16.10 (`conversation_history/HITL-3/Batch-M/session-log.md`) · x8133
precedent (Q-M2.1-4 Option 1, Batch M M.2 closure record).

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — M.4.3 Implementation Authorisation Preparation (DESIGN MODE — M-S7 pause)