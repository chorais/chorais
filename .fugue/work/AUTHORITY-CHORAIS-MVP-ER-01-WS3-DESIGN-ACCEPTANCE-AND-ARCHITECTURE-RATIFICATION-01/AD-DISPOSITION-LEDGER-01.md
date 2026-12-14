# AD-DISPOSITION-LEDGER-01

AD-1..AD-17 determinations from AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01.md`).

Date: 2026-12-14. Executor: Zed. Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.

Purpose: single reference table recording each architectural determination exactly as determined, its instrument locus, its source design deliverable, and its standing interim behaviour until separately authorised. **No implementation authority arises from any entry.** WS3-A implementation requires a separate commission satisfying §16.

> **Identifier clarification (additive, 2026-12-14):** all references to **GOV-1** in this ledger and in the preserved WS-3 design package SHALL be read as **MVP-GOV1-01** (Binding-Level Governance and Admission; owning programme CHORAIS-MVP-ER-01 — see `MVP-GOV1-01-IDENTIFIER-MAPPING-RECORD-01.md`). Determination rows quoting instrument wording verbatim are intentionally not rewritten.
>
> **Adjudication outcome (additive, 2026-12-14):** the §10.3 GOV-1 (MVP-GOV1-01) enforcement-point finding below was **ADJUDICATED: APPROVE WITH CONDITIONS** — the canonical resolution locus may host binding-source eligibility enforcement consuming `_effective_governance_metadata`, subject to binding conditions GC1–GC8 and acceptance tests GOV1-01..10 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01.md`; incorporated into the issued WS3-A commission `AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01.md`). The Executor did not self-authorise; the identification was accepted by the Authority with conditions. The original finding text below is preserved as recorded.

## Overall disposition

| Item | Determination |
|---|---|
| Design package D1–D14 | **ACCEPTED WITH CONDITIONS** |
| Architecture | **OPTION C: HYBRID, PHASED REALISATION** — qualified reference resolution → join/participant-result binding → interpolator consumption → memory/persistence; declared-binding ergonomics reserved for a future phase |
| Accepted design finding | Chorais already contains substantial binding, result-handling and memory-consumption machinery; WS-3 SHALL connect existing consumers through one canonical binding contract, not create competing data-flow mechanisms |

## Determination ledger

| AD | Subject | Authority determination (instrument locus) | Source deliverable | Standing interim until separately authorised |
|---|---|---|---|---|
| AD-1 | Canonical binding vocabulary | Five qualified author-facing roots RATIFIED: `inputs.` / `stages.` / `joins.` / `memory.` / `error.`; binding rules R1–R8 binding (§3). These roots are the WS-3 binding namespace, not a new registry, memory namespace or execution identity system. R2: qualified references only, no implicit unqualified lookup. R4: stage-local scratch values SHALL NOT automatically become author-facing bindings. R6: unavailable references fail explicitly by default. The Authority prohibits a second resolution mechanism | D2, D3, D4 | Current resolver remains the only resolution contract; no author-facing roots exist yet; any future roots beyond the five are prohibited without Authority act |
| AD-2 | Reference resolution; EBC-1A re-disposition | C-8a contract RATIFIED (§4). An interpolation-marker string is a reference requiring resolution; a reference SHALL NOT silently become a literal because its target is unavailable; loud diagnostics for unknown root/path, unavailable value, prohibited access, invalid conversion, failed interpolation — before the dependent tool or memory operation executes. **The previous WS-1 accepted behaviour permitting unresolved references to serialise as literal `${...}` text is SUPERSEDED for WS-3 invocation-binding consumption** — a narrowly scoped EBC-1A evolution that does not retrospectively invalidate WS-1 acceptance. Both silent-serialisation surfaces `chorais/scena/ast.py` and `chorais/runtime/hydration.py` SHALL be treated consistently; no alternative silent fallback permitted | D4 | Current silent serialisation remains in the baseline until the WS3-A commission modifies it (both surfaces are in the WS3-A implementation scope) |
| AD-3 | Literal-marker escape syntax | **DEFER NEW ESCAPE SYNTAX** (§4.4). Until separately authorised, unsupported literal-marker intent SHALL receive an explicit diagnostic rather than silently changing reference semantics | D4 | No escape syntax; literal-marker intent gets an explicit diagnostic |
| AD-4 | Optional-absence semantics | **DEFER OPTIONAL-ABSENCE SYNTAX** (§4.5). Missing references remain loud by default; no implicit null, empty string or fallback value may be introduced | D4 | Loud-by-default absence; no optional-absence marker |
| AD-5 | Participant identity and join-result carriage | C-8b contract RATIFIED (§5). Author-facing qualified identities (e.g. `joins.<join_id>.winner` / `.selected` / `.participants.<participant_id>` — accepted design references whose operational validity must be established by implementation tests); the contract SHALL conceal internal storage-key dialects; `joins.` exposes ONLY results eligible under the completed join decision, with failed/refused/abandoned/late/join-excluded participants attributable but unavailable as successful result values; **eligibility SHALL be derived from the authoritative join evidence, never inferred by scanning accumulated runtime outputs**; internal identities preserved in provenance/diagnostics; no silent identity aliasing | D5 | Parallel_coordinator join machinery unchanged; no author-facing `joins.` root yet |
| AD-6 | Aggregate-to-tool execution boundary | **ALTERNATIVE 2 RATIFIED** (§6): canonical data-flow pattern = Parallel participants → Join/Aggregate → Result binding → Subsequent tool stage. The aggregate stage remains responsible for coordination; the subsequent tool stage consumes results through the canonical binding contract; no special aggregate-body invocation mechanism is authorised; preserves Level-I/Level-S consistency | D5, D13 | Aggregate-body execution limitation stands (R-9 / WS-3 §9 design question resolved by this ratification) |
| AD-7 | Interpolator consumption; evaluation order | Runtime evaluation of interpolator chains at the point of reference resolution RATIFIED (§7.1): resolve reference → validate availability/access → apply declared filters left-to-right → preserve type per accepted contract → pass to consuming invocation → record binding and transformation provenance. A failed reference SHALL NOT fall through to a literal-value filter | D6 | Assembly-scoped compile-time interpolation behaviour remains unchanged (§7.2); compile-time vs runtime consumption surfaces SHALL be distinguished |
| AD-8 | Filter vocabulary | **NO NEW FILTERS OR FILTER-CHAIN SYNTAX** (§7.3). WS-3 consumes existing accepted interpolator semantics; any new filter requires separate Authority approval | D6 | Existing filter vocabulary only |
| AD-9 | Memory and persistence architecture | Binding-form memory-operation approach RATIFIED (§8). Execution memory preserves the existing governed scope model — **"Execution memory contains scopes, not namespaces"** is ratified wording; no new execution-memory namespace hierarchy. Read/Search/Write/Delete consumed through the canonical binding contract. The `: memory` invocation form remains explicitly refused where no accepted operational contract exists — no synthetic implementation or silent success. MemoryBoundary remains the sole authoritative execution→durable boundary; durable writes pass applicable admission/governance; no direct bypass. `memory_deltas` remains internal-only; no author-facing journal binding. The `memory {}` block carriage is already realised in the baseline — WS-3 SHALL NOT duplicate that work | D7 | Existing memory contracts and refusals unchanged |
| AD-10 | SP-X2 Value Inspector | **APPROVE FOR SEPARATE BOUNDED COMMISSIONING** (§9.1). Purpose: report what the independent subprocess actually receives; it SHALL NOT claim to establish Python-object identity across a serialised process boundary. Implementation requires a separately scoped amendment or commission defining inputs/outputs, type representation, validation, governance, provenance, negative-path tests and versioning implications. **No operation added now** (standing pause: no System Probe extension) | D8 | Four existing probe operations only |
| AD-11 | SP-X3 Writer/Reader; MEM-03 | **DEFER FROM MANDATORY WS-3 ACCEPTANCE** (§9.2). Until separately commissioned, **MEM-03 REMAINS CONDITIONAL**; execution-local memory evidence SHALL NOT be used to claim durable cross-execution persistence. SP-X1 remains deferred; SP-X4 remains unapproved | D8 | MEM-03 conditional |
| AD-12 | Binding-level governance | Binding resolution SHALL preserve existing governance boundaries (§10). Eligibility requires valid source, scope access, applicable governance permission, and eligibility under the relevant execution/join decision. WS-3 SHALL reuse existing context-carried policy/admission/refusal/provenance mechanisms and SHALL NOT introduce an independent binding-governance authority. **§10.3 gate: before WS3-A implementation, the exact existing governance enforcement point for binding eligibility SHALL be identified; if no suitable point exists, stop for a narrow Authority decision.** GOV-1 is an explicit implementation gate, not a permission to bypass governance — see GOV-1 finding below | D11 | Existing governance unchanged; GOV-1 gate open until recorded as satisfied in the WS3-A commission |
| AD-13 | args_schema | **Retain existing carriage; defer additional consumption pending a separate contract decision** (§11) | D4, D11 | Existing carriage only |
| AD-14 | Predicate carriage | **Defer to a separate language/runtime commission; no WS-3 grammar expansion** (§11) | D11 | No predicate grammar changes |
| AD-15 | `with` semantics | **No repurposing; existing persona-scoping intent preserved** (§11) | D11 | `with` unchanged |
| AD-16 | Hosted inputs | **The existing hosted-input channel is AUTHORISED as the source for `inputs.` bindings, subject to explicit source and scope validation** (§11). Verified carriage chain: `chord/bootstrap/run_chord.py` `_to_persona_runtime_context` (`:473–518`) builds `initial_payload = dict(runtime_context.scena_metadata)` with governance merged from the canonical schema `context.initial_payload["metadata"]["governance"]` (`_resolve_unified_bootstrap_governance` `:138–148`); the resolver consumes it at `stage_executor.py:1096–1097` (`source == "initial_payload"`) | D4 | Hosted-input carriage feeds `initial_payload`; `inputs.` root awaits WS3-A |
| AD-17 | Declared bindings | **Reserved for a separate Phase-2 language commission** (§11) | D3 | Option C phase 2 not opened |

## AD-12 GOV-1 enforcement-point finding (§10.3 Authority decision input — not self-authorised)

All facts verified read-only in this session's §16-precondition inspection (file:line citations):

1. **Memory root: an existing enforcement point at the resolution locus exists.** `_memory_operation` → `_governance_preflight` (`chorais/runtime/stage_executor.py:1244–1270`) → `memory_governance.validate_request(operation, scope, payload, context, state, stage_id)` (module `chorais/runtime/memory_governance.py`); a refusal returns `{"__binding_error__": error}` **before adapter execution**.
2. **Tool root: existing post-resolution content-level governance.** `DefaultToolInvoker.invoke` → `governance_enforcer.validate_request(...)` at `chorais/runtime/tool_invoker.py:164–170` (enforcer field `:58–68`); allow/deny lists sourced from `context.governanceMetadata` (`chorais/runtime/tool_governance.py:72–115`); capability-profile check `tool_invoker.py:475–481`; refusal → `runtime.policy.*` error before subprocess (P4-11 precedent). Context-carried policy carriage via `_effective_governance_metadata` (`stage_executor.py:1718–1726`, `default_governanceMetadata` fallback).
3. **Root/path-level binding-source eligibility: NO dedicated existing enforcer.** `_resolve_binding` (`stage_executor.py:1081–1114`) consults ten sources with no governance consultation for non-memory sources; an unknown source returns the binding verbatim (`:1114`).
4. **Identified candidate host (proposed action, for Authority adjudication in the WS3-A commission):** the resolution locus consuming `_effective_governance_metadata`, consistent with the memory-preflight precedent and AD-12 §10.2's no-competing-governance rule. **The Executor does NOT self-authorise the resolver as the enforcement point** — §10.3 requires the Authority to accept or redirect this identification through the WS3-A commission.

## B-G-1 reserved-key gate (§11.1 precondition before `stages.` activation)

Verified read-only:

- `_policy_state` written/read at `stage_executor.py:1772–1780` / `:1743`.
- `__last_error__` written at `stage_executor.py:154`.
- Reserved-key protection scope = binding-source read admission in `_resolve_binding` / `_lookup_path` (`stage_executor.py:1895–1906`); binding-error protocol `_extract_binding_error` at `:1906–1910` (`__binding_error__` marker).

Authority determination carried: internal keys such as `_policy_state` and `__last_error__` SHALL NOT become accessible through general author-facing stage bindings; the correction must preserve internal runtime and governance functionality. **B-G-1 correction is explicitly scoped inside the WS3-A implementation commission** (per §16 precondition d).

## Deferral register (entries that must not be silently absorbed into WS3-A)

| Deferred item | Standing interim | Reopener |
|---|---|---|
| AD-3 escape syntax | Explicit diagnostic for unsupported literal-marker intent | Separate language commission |
| AD-4 optional absence | Loud-by-default; no fallback values | Separate language commission |
| AD-11 SP-X3 | MEM-03 CONDITIONAL; no cross-execution persistence claims from execution-local evidence | Separate SP-X3 commission |
| AD-13 args_schema consumption | Existing carriage retained | Separate contract decision |
| AD-14 predicate carriage | No grammar expansion | Separate language/runtime commission |
| AD-17 declared bindings | Option C phase 2 not opened | Phase-2 language commission |
| SP-X1 / SP-X4 | Deferred / unapproved | Separate Authority approval |

## Future-concern ownership preserved (instrument §15)

C-8a owned by WS3-A until accepted; C-8b owned by WS3-B until accepted; GOV-1 mandatory gate; B-G-1 precondition for `stages.`; predicate carriage, declared bindings, `with`, memory namespace evolution, Lattice integration and WS-5 all unchanged. No Future Concern closed by the ratification. Existing Fugue routing remains authoritative.
