# ⭐ **Release v1.0 Path B Semantic Integrity & Determinism Audit Suite (SIDAS‑B)**  
**File:** `docs/audit/release-v1.0-path-b-sidas.md`  
**Version:** 1.0  
**Status:** Active  
**Effective Date:** 2026‑06‑01  
**Scope:** scena, IR, EffectiveIR, evaluator, runtime, compiler  
**Purpose:** Ensure correctness, determinism, persona enforcement, and contract compliance across all Path B semantic changes.

---

## **1. Audit Intent**

SIDAS‑B is the **canonical audit contract** for all semantic changes in Path B.  
It ensures that modifications to runtime/compiler behaviour:

- are correct  
- are deterministic  
- respect persona enforcement  
- respect capability/provider routing rules  
- respect scena semantics  
- respect IR/EffectiveIR invariants  
- respect evaluator semantics  
- respect runtime‑contract‑suite invariants  
- do not violate Path A governance  
- do not introduce non‑deterministic dependencies  
- do not break replay/debug semantics  

SIDAS‑B is **mandatory** for every Path B tranche.

---

## **2. Audit Surfaces**

SIDAS‑B covers **nine baseline** semantic surfaces and tranche-specific extensions.

Baseline surfaces:

1. **Scena Semantics**  
2. **Scena → IR Lowering**  
3. **IR Semantics & Invariants**  
4. **EffectiveIR Semantics & Invariants**  
5. **Evaluator Semantics**  
6. **Runtime Loop Semantics**  
7. **Persona Enforcement Semantics**  
8. **Capability/Provider Invocation Semantics**  
9. **Error Propagation & Replay/Debug Semantics**

Each surface has structural, semantic, determinism, and governance checks.

For B1.1 Runtime Loop v2, additional tranche-specific audit surfaces are mandatory and are defined in Section 8.

---

## **3. Audit Structure**

Each audit run must produce:

- Structural Report  
- Semantic Report  
- Determinism Report  
- Contract Compliance Report  
- Persona Enforcement Report  
- Routing Report  
- Error Propagation Report  
- Replay/Debug Report  
- Summary Verdict  
- Severity‑classified Findings  
- Remediation Guidance  

Severity taxonomy:

- **CRITICAL** — semantic break, determinism break, contract violation  
- **MAJOR** — incorrect behaviour, missing invariants  
- **MINOR** — incomplete implementation, missing metadata  
- **INFO** — non‑blocking improvement  

---

## **4. Audit Surface Definitions**

### **4.1 Scena Semantics Audit**
- scena syntax validity  
- scena metadata completeness  
- scena determinism markers  
- scena semantics match scena v2 spec  
- scena → IR lowering correctness  
- scena evaluation determinism  
- scena ordering stability  
- no Path A violations  
- no ecosystem integrations  

---

### **4.2 Scena → IR Lowering Audit**
- IR node well‑formedness  
- metadata completeness  
- persona/capability/provider reference validity  
- lowering rules correctness  
- lowering determinism  
- IR ordering stability  
- no runtime‑side leakage  
- no external dependencies  

---

### **4.3 IR Semantics & Invariants Audit**
- IR schema compliance  
- IR invariants  
- IR semantics correctness  
- IR transformation determinism  
- IR metadata stability  
- runtime‑contract‑suite compliance  

---

### **4.4 EffectiveIR Semantics & Invariants Audit**
- EffectiveIR schema compliance  
- EffectiveIR invariants  
- canonicalisation correctness  
- persona/capability/provider safety  
- determinism  
- ordering stability  
- runtime‑contract‑suite compliance  

---

### **4.5 Evaluator Semantics Audit**
- evaluator metadata completeness  
- routing table validity  
- evaluator → runtime contract compliance  
- persona enforcement correctness  
- evaluator determinism  
- routing stability  
- no external dependencies  

---

### **4.6 Runtime Loop Semantics Audit**
- runtime metadata completeness  
- runtime loop correctness  
- persona enforcement correctness  
- capability/provider routing correctness  
- determinism enforcement correctness  
- runtime determinism  
- ordering stability  
- no Path A violations  
- no ecosystem integrations  

---

### **4.7 Persona Enforcement Audit**
- persona metadata completeness  
- persona routing validity  
- persona enforcement correctness  
- persona isolation  
- persona determinism  
- no capability/provider leakage  
- no scena/IR/EffectiveIR bypass  

---

### **4.8 Capability/Provider Invocation Audit**
- invocation metadata completeness  
- invocation schema compliance  
- routing correctness  
- fallback correctness  
- invocation determinism  
- metadata stability  
- no external dependencies  
- no ecosystem integrations  

---

### **4.9 Error Propagation & Replay/Debug Audit**
- error metadata completeness  
- replay/debug metadata completeness  
- error propagation correctness  
- fallback correctness  
- replay correctness  
- debug correctness  
- deterministic replay  
- deterministic error propagation  
- no non‑deterministic error sources  

---

## **5. Audit Execution Rules**

### **5.1 Mandatory for Every Path B Tranche**
Every Path B tranche must:

- run SIDAS‑B  
- include audit results in the tranche report  
- remediate all CRITICAL/MAJOR findings  

### **5.2 Deterministic Output**
Audit output must be:

- stable  
- reproducible  
- lexically discoverable  
- schema‑consistent  

### **5.3 No External Dependencies**
Audit must not:

- call external services  
- depend on network  
- depend on cloud SDKs  

### **5.4 Contract Enforcement**
Audit must validate:

- scena‑evaluator contract  
- evaluator‑runtime contract  
- runtime‑provider contract  
- runtime‑capability contract  
- persona enforcement contract  
- determinism contract  
- error propagation contract  
- replay/debug contract  

---

## **6. Audit Summary Verdict**

Each audit run must produce:

- **PASS** — no CRITICAL/MAJOR findings  
- **CONDITIONAL PASS** — MAJOR findings with remediation plan  
- **FAIL** — any CRITICAL finding  

---

## **7. Integration with Path B Governance**

SIDAS‑B is binding under:

- Release v1.0 Path B Governance Charter  
- Release v1.0 Path B Persona  
- runtime‑contract‑suite  
- Path A lock  

Any deviation requires:

- ADR  
- tranche  
- governance approval  

---

## **8. B1.1 Runtime Loop v2 Audit Expansion**

This section is mandatory for the B1.1 design and all follow-on implementation tranches inheriting B1.1 semantics.

### **8.1 Runtime Loop v2 Audit Surface**
- phase transition legality
- deterministic phase ordering
- state machine terminal-state correctness
- canonical metadata propagation across phases
- local and distributed semantic equivalence checks

### **8.2 Persona Enforcement v2 Audit Surface**
- persona gate executes before routing and invocation
- fail-closed behavior for missing persona metadata
- persona policy attestation propagation
- denial path determinism and error-class stability
- no replay/debug bypass of persona gate

### **8.3 Routing v2 Audit Surface**
- capability-first routing enforcement
- provider binding compatibility checks
- immutable route-plan freeze validation
- deterministic ranking and tie-break validation
- degraded-route eligibility and safety constraints

### **8.4 Determinism Enforcement Audit Surface**
- canonical input normalization checks
- invocation queue order stability checks
- deterministic digest chain generation checks
- final output envelope ordering stability checks
- replay hash equivalence checks across repeated runs

### **8.5 Error Propagation v2 Audit Surface**
- canonical error family mapping coverage
- origin-phase and transition-id tagging completeness
- fatal vs recoverable propagation policy enforcement
- fail-stop seal blocking behavior
- deterministic fallback policy behavior where allowed

### **8.6 Replay and Debug v2 Audit Surface**
- replay envelope completeness and schema version checks
- debug trace completeness for phase, route, and transition decisions
- strict replay equivalence checks
- validating replay digest comparison checks
- replay-mode persona and routing re-enforcement checks

### **8.7 B1.1 Minimum Audit Reporting Outputs**

B1.1 audit runs must include:

- Runtime Loop v2 Structural Report
- Runtime Loop v2 Determinism Report
- Persona Enforcement v2 Report
- Routing v2 Report
- Error Propagation v2 Report
- Replay and Debug v2 Report
- B1.1 consolidated PASS / CONDITIONAL PASS / FAIL verdict

## **9. B1.2 Runtime Loop v2 Implementation Audit Hooks**

This section defines implementation-level audit hooks for Runtime Loop v2 enforcement surfaces.

### **9.1 Runtime Loop Core Hooks**
- hook.runtime_v2.state_machine.timeline: captures phase timeline and validates legal transitions
- hook.runtime_v2.intake.canonicalization: validates canonical metadata key ordering and required field presence
- hook.runtime_v2.run_id.binding: validates deterministic run-id stability across equivalent inputs

### **9.2 Persona Enforcement Hooks**
- hook.runtime_v2.persona.validation: captures persona metadata validation outcomes
- hook.runtime_v2.persona.policy_gate: captures allow/deny decision with policy version
- hook.runtime_v2.persona.fail_closed: validates deny behavior on missing/invalid persona surfaces

### **9.3 Routing Hooks**
- hook.runtime_v2.routing.capability_resolution: captures candidate and selected capability route
- hook.runtime_v2.routing.provider_resolution: captures candidate and selected provider route
- hook.runtime_v2.routing.route_plan_freeze: validates route-plan immutability during execution

### **9.4 Invocation Hooks**
- hook.runtime_v2.invocation.plan: captures sequence index and batch id assignments
- hook.runtime_v2.invocation.execute: captures deterministic execution order per batch
- hook.runtime_v2.invocation.merge: validates stable merge ordering by route-key then sequence-index

### **9.5 State Transition and Sealing Hooks**
- hook.runtime_v2.transition.digest_chain: validates deterministic transition digest generation
- hook.runtime_v2.sealing.result_envelope: validates canonical result envelope schema
- hook.runtime_v2.sealing.replay_envelope: validates replay hash and digest completeness
- hook.runtime_v2.sealing.debug_envelope: validates phase, routing, invocation, and distributed debug coverage

### **9.6 Distributed Hook Audit Surfaces**
- hook.runtime_v2.distributed.partition
- hook.runtime_v2.distributed.lease
- hook.runtime_v2.distributed.commit
- hook.runtime_v2.distributed.reconcile
- hook.runtime_v2.distributed.replay_collector

Each hook must emit deterministic metadata-only payloads and preserve local-vs-distributed semantic equivalence.

### **9.7 B1.2 Required Audit Assertions**

- equivalent inputs produce equivalent run-id, result envelope, replay envelope, and final state hash
- persona denials terminate before routing and invocation
- unresolved routes fail closed with canonical routing error family
- provider invocation failures map to canonical invocation error family
- replay/debug envelopes include minimum required schema fields
- distributed hooks produce deterministic outputs for equivalent inputs

### **9.8 B1.2.1 Fix-Forward Assertions**

- replay mode enforcement:
	- STRICT_REPLAY enforces route-plan, transition-chain, execution-order, and digest equivalence against replay reference
	- VALIDATING_REPLAY recomputes and compares semantic digests and permits differences only in non-semantic debug fields
- intake contract strictness:
	- invalid or missing evaluator-runtime contract fields fail with canonical deterministic intake error classes
- degraded-route semantics:
	- PRIMARY_ROUTE, DEGRADED_ROUTE, and NO_ROUTE outcomes are explicit
	- degraded-route selection remains deterministic and policy constrained
- error metadata completeness:
	- all runtime loop v2 error families include origin_phase, transition_id, route_id, and determinism_profile_id
	- metadata remains stable for repeated equivalent failures

## **10. B1.3 Error Propagation and Recovery v2 Audit Expansion**

This section defines design-level audit surfaces for B1.3 and is mandatory for follow-on B1.3 implementation tranches.

### **10.1 Error Propagation Audit Surface**

- canonical error family mapping correctness
- deterministic error code stability
- required deterministic tag completeness
- deterministic propagation chain ordering
- fail-stop vs recoverable classification correctness

### **10.2 Recovery Semantics Audit Surface**

- deterministic fallback route selection
- deterministic retry schedule enforcement
- deterministic compensating action ordering
- persona-safe recovery policy enforcement
- capability-safe and provider-safe recovery enforcement

### **10.3 Distributed Error Semantics Audit Surface**

- distributed failure envelope schema completeness
- partition-safe error propagation correctness
- deterministic reconciliation ordering
- reconciliation idempotency
- distributed replay error verdict stability

### **10.4 Replay Error Semantics Audit Surface**

- STRICT_REPLAY error equivalence enforcement
- VALIDATING_REPLAY semantic error equivalence enforcement
- replay persona re-enforcement checks
- replay routing re-enforcement checks
- semantic-vs-debug variance classification correctness

### **10.5 B1.3 Required Audit Assertions**

- equivalent failures emit equivalent canonical error envelopes and required deterministic tags
- recovery behavior is deterministic and contract-authorized
- distributed error reconciliation is deterministic and idempotent
- replay error equivalence verdicts are deterministic for equivalent traces
- replay mode cannot bypass persona or routing error constraints

### **10.6 B1.3.1 Implementation Hook Expansion**

Implementation-level hooks for B1.3.1:

- hook.runtime_v2.errors.canonical_envelope: validates canonical error envelope schema and required deterministic tags
- hook.runtime_v2.errors.chain_ordering: validates deterministic propagation chain ordering
- hook.runtime_v2.recovery.fallback: validates deterministic fallback route/provider semantics
- hook.runtime_v2.recovery.compensating_actions: validates deterministic and persona-safe compensation action surfaces
- hook.runtime_v2.distributed.error_envelope: validates distributed failure envelope schema completeness
- hook.runtime_v2.distributed.error_reconcile: validates deterministic distributed error reconciliation digest and equivalence verdicts
- hook.runtime_v2.replay.error_equivalence: validates STRICT_REPLAY and VALIDATING_REPLAY error-chain equivalence behavior

### **10.7 B1.3.1 Required Validation Evidence**

- `pytest tests/unit/test_runtime_loop_v2_b12.py -q` -> 18 passed
- `pytest tests/unit/test_runtime_errors_v2_b13.py -q` -> 10 passed

### **10.8 B1.3.1 Fix-Forward (Micro-tranche) Assertions**

- hook.runtime_v2.intake.profile_id_reachability:
	- determinism_profile.profile_id validation executes inside intake contract validation path before phase progression
	- missing profile_id yields deterministic canonical intake error (`E-RUNTIME-INTAKE-MISSING-DETERMINISM-PROFILE`)
- hook.runtime_v2.distributed.error_family_prefix:
	- distributed error families normalize to canonical design prefix `E-DIST-*`
	- no residual `E-DISTRIBUTED-*` family emission in v2 runtime error surfaces

Fix-forward validation evidence:

- `pytest tests/unit/test_runtime_loop_v2_b12.py -q` (includes missing determinism_profile.profile_id regression)
- `pytest tests/unit/test_runtime_errors_v2_b13.py -q` (includes canonical distributed prefix regression)
- latest fix-forward gate run: `pytest tests/unit/test_runtime_loop_v2_b12.py tests/unit/test_runtime_errors_v2_b13.py -q` -> 30 passed

## **11. B2.1 Scena Semantics v2 Audit Expansion**

This section defines design-level audit surfaces for B2.1 and is mandatory for follow-on B2 implementation tranches.

### **11.1 Scena Syntax v2 Audit Surface**

- scena declaration and statement forms remain compliant with frozen Chord grammar surfaces
- strict identifier-role constraints are enforced for declaration and target positions
- dotted references remain reference expressions and are not accepted as declaration identifiers
- unsupported or ambiguous syntax forms fail with canonical deterministic syntax errors

### **11.2 Scena AST v2 Audit Surface**

- AST node families are schema-stable and semantically typed
- stage/invocation/transition ordering metadata is present and deterministic
- persona/capability/distributed annotations are explicit where required
- metadata schema-version markers are explicit and non-null

### **11.3 Scena to IR Lowering v2 Audit Surface**

- AST to IR mapping preserves stage graph and invocation semantics
- IR to EffectiveIR projection preserves deterministic ordering and semantic intent
- transition target normalization is deterministic and collision-safe
- metadata/persona/capability/distributed markers propagate without semantic loss

### **11.4 Scena Determinism v2 Audit Surface**

- equivalent scena inputs produce equivalent canonical semantic artifacts
- deterministic tie-break behavior is stable for stage/invocation/transition ordering
- semantic digest stability is maintained across repeated equivalent runs
- no non-deterministic semantic branch sources are introduced

### **11.5 Scena Error Semantics v2 Audit Surface**

- canonical scena error families are used consistently at syntax, AST, lowering, and contract boundaries
- error envelope deterministic fields are complete and stable
- error propagation preserves semantic boundary anchors and remediation references
- deterministic error ordering is preserved under equivalent failure conditions

### **11.6 B2.1 Contract Integration Audit Surface**

- scena-evaluator contract metadata invariants are satisfied
- evaluator-runtime intake assumptions are satisfied by lowering outputs
- determinism/error/replay contract marker requirements are preserved
- no semantic bypass of persona or capability enforcement boundaries exists

### **11.7 B2.1 Required Audit Reporting Outputs**

B2.1 audit runs must include:

- Scena Syntax v2 Report
- Scena AST v2 Structural and Semantic Report
- Scena to IR Lowering v2 Report
- Scena Determinism v2 Report
- Scena Error Semantics v2 Report
- Scena Contract Integration Report
- B2.1 consolidated PASS / CONDITIONAL PASS / FAIL verdict

## **12. B2.2 IR v2 Audit Expansion**

This section defines design-level audit surfaces for B2.2 and is mandatory for follow-on B2 implementation tranches.

### **12.1 IR v2 Syntax and Structure Audit Surface**

- IR v2 node families are schema-stable and structurally well-formed
- canonical required fields are explicit and non-null where required
- canonical identity fields are deterministic and collision-safe
- unsupported or ambiguous IR structures fail with canonical deterministic errors

### **12.2 IR v2 Metadata Audit Surface**

- metadata schema/version markers are explicit and stable
- metadata key ordering is canonicalized deterministically
- persona/capability metadata propagation is complete and non-lossy
- distributed lineage and replay markers are explicit and stable

### **12.3 IR v2 Lowering and Projection Audit Surface**

- AST to IR lowering preserves semantic intent and deterministic ordering
- IR to EffectiveIR projection preserves deterministic ordering vectors
- projection preserves metadata/persona/capability/distributed semantics
- projection reference normalization and graph constraints are deterministic

### **12.4 IR v2 Determinism Audit Surface**

- stage/invocation/transition ordering and tie-break behavior are deterministic
- canonical identity construction is deterministic
- digest material surfaces are stable across equivalent runs
- replay-equivalence semantic verdicts are deterministic for equivalent artifacts

### **12.5 IR v2 Error Semantics Audit Surface**

- canonical IR error families and deterministic codes are used consistently
- lowering-time and projection-time failures are boundary-classified deterministically
- required deterministic error metadata fields are complete and stable
- equivalent failures preserve deterministic error ordering

### **12.6 IR v2 Distributed Semantics Audit Surface**

- distributed lineage markers are deterministic and schema-stable
- partition/reconcile metadata is deterministic and idempotent
- distributed replay markers are preserved through projection boundaries
- distributed metadata does not alter local semantic equivalence

### **12.7 B2.2 Required Audit Reporting Outputs**

B2.2 audit runs must include:

- IR v2 Node Family Structural Report
- IR v2 Metadata Report
- IR v2 Lowering and Projection Report
- IR v2 Determinism Report
- IR v2 Error Semantics Report
- IR v2 Distributed Semantics Report
- B2.2 consolidated PASS / CONDITIONAL PASS / FAIL verdict

## **13. B2.3 EffectiveIR v2 Audit Expansion**

This section defines design-level audit surfaces for B2.3 and is mandatory for follow-on B2 implementation tranches.

### **13.1 EffectiveIR v2 Syntax and Structure Audit Surface**

- EffectiveIR v2 node families are schema-stable and structurally well-formed
- canonical required fields are explicit and non-null where required
- canonical identity and stage/transition linkage fields are deterministic and collision-safe
- unsupported or ambiguous EffectiveIR structures fail with canonical deterministic errors

### **13.2 EffectiveIR v2 Metadata Audit Surface**

- metadata schema/version and governance lineage markers are explicit and stable
- metadata key ordering is canonicalized deterministically
- persona/capability/distributed/replay markers are complete and non-lossy
- projection diagnostics metadata remains canonicalized and deterministic

### **13.3 EffectiveIR v2 Projection Audit Surface**

- IR to EffectiveIR projection preserves semantic intent and deterministic ordering
- profile/posture/governance resolution order is deterministic and stable
- projection preserves persona/capability/distributed/replay semantics
- projection graph and target normalization constraints are deterministic and fail-closed

### **13.4 EffectiveIR v2 Determinism Audit Surface**

- stage/invocation/transition ordering and tie-break behavior are deterministic
- canonical identity normalization is deterministic
- digest material surfaces are stable across equivalent projections
- replay-equivalence semantic verdicts are deterministic for equivalent EffectiveIR artifacts

### **13.5 EffectiveIR v2 Error Semantics Audit Surface**

- canonical EffectiveIR error families and deterministic codes are used consistently
- projection-time and metadata-propagation failures are boundary-classified deterministically
- required deterministic error metadata fields are complete and stable
- equivalent failures preserve deterministic error ordering

### **13.6 EffectiveIR v2 Distributed Semantics Audit Surface**

- distributed lineage markers are deterministic and schema-stable
- partition/reconcile metadata is deterministic and idempotent
- distributed replay markers are preserved through projection boundaries
- distributed metadata does not alter local semantic equivalence

### **13.7 B2.3 Required Audit Reporting Outputs**

B2.3 audit runs must include:

- EffectiveIR v2 Node Family Structural Report
- EffectiveIR v2 Metadata Report
- EffectiveIR v2 Projection Report
- EffectiveIR v2 Determinism Report
- EffectiveIR v2 Error Semantics Report
- EffectiveIR v2 Distributed Semantics Report
- B2.3 consolidated PASS / CONDITIONAL PASS / FAIL verdict

## **14. B2.4 Compiler Pipeline v2 Implementation Audit Expansion**

This section defines implementation-level audit surfaces for B2.4 and is mandatory for B2.4 validation and follow-on implementation tranches.

### **14.1 Lowering Engine Audit Surface**

- scena -> IR v2 lowering preserves semantic intent and deterministic ordering
- canonical stage identity and transition target normalization are deterministic
- metadata/persona/capability/distributed fields propagate without semantic loss
- lowering-time failures emit canonical deterministic error envelopes

### **14.2 Projection Engine Audit Surface**

- IR v2 -> EffectiveIR v2 projection preserves deterministic ordering vectors
- metadata schema/version propagation is complete and deterministic
- persona/capability/distributed/determinism/replay markers are preserved
- projection-time failures emit canonical deterministic error envelopes

### **14.3 Determinism Engine Audit Surface**

- canonical serialization and key ordering are deterministic
- stage/invocation/transition vectors are stable across repeated runs
- digest surfaces are stable for equivalent inputs
- replay-equivalence metadata is stable and deterministic

### **14.4 Error Propagation Engine Audit Surface**

- canonical error family and deterministic code usage is consistent
- deterministic tags (semantic boundary, determinism profile, metadata) are complete
- lowering-time and projection-time errors are boundary-classified
- equivalent failures preserve deterministic error ordering

### **14.5 Distributed Semantics Engine Audit Surface**

- lineage propagation (partition/lease/commit/reconcile/replay collector) is deterministic
- distributed metadata ordering is deterministic and idempotent
- distributed replay metadata survives handoff boundaries
- distributed semantics do not alter local deterministic semantic equivalence

### **14.6 Replay and Digest Surface Audit**

- semantic/order/metadata digest surfaces are present and stable
- transition vector digest is present and stable
- evaluator-runtime envelope includes replay mode and digest references
- replay/debug contract metadata requirements are satisfied

### **14.7 Contract Compliance Audit Surface**

- scena-evaluator envelope includes required metadata invariants
- evaluator-runtime envelope includes persona/capability/determinism/distributed/replay markers
- determinism contract markers are complete
- error-handling and replay/debug contract markers are complete

### **14.8 B2.4 Required Validation Evidence**

- `pytest tests/unit/test_compiler_pipeline_v2_b24.py -q` -> 10 passed

### **14.9 B2.4 Required Audit Reporting Outputs**

B2.4 audit runs must include:

- B2.4 Lowering Engine Report
- B2.4 Projection Engine Report
- B2.4 Determinism Engine Report
- B2.4 Error Propagation Engine Report
- B2.4 Distributed Semantics Engine Report
- B2.4 Replay and Digest Report
- B2.4 Contract Compliance Report
- B2.4 consolidated PASS / CONDITIONAL PASS / FAIL verdict

### **14.10 B2.4.1 Fix-Forward Closure**

The following B2.4 surfaces previously assessed as conditional are now satisfied by B2.4.1:

- Error Propagation Engine Surface: satisfied via canonical error-family expansion and deterministic code-to-family enforcement across lowering/projection/semantic boundaries.
- Contract Compliance Surface: satisfied via semantic contract assertions (not only field presence), including replay and digest semantic invariants.
- Persona/Capability Semantic Surface: satisfied via explicit enforcement checks and deterministic rejection envelopes for missing/invalid markers.

Updated validation evidence:

- `pytest tests/unit/test_compiler_pipeline_v2_b24.py -q` -> 20 passed

## **15. B3.1 Runtime Debugger v1 Design Audit Expansion**

This section defines design-level audit surfaces for B3.1 and is mandatory for follow-on B3 implementation tranches.

### **15.1 Stepping Semantics Audit Surface**

- step-in, step-out, and step-over semantics align to canonical runtime/evaluator boundary events
- step-to-next-evaluator-call and step-to-next-runtime-transition semantics are deterministic
- step-to-next-distributed-event uses deterministic distributed ordering keys
- step-to-error halts on canonical deterministic error envelope boundaries

### **15.2 Breakpoint Semantics Audit Surface**

- scena, IR, EffectiveIR, evaluator, runtime, and distributed breakpoint families are explicit and non-overlapping
- conditional and metadata breakpoints evaluate deterministic canonical fields only
- breakpoint conflict resolution priority is deterministic and stable
- error breakpoints support canonical family/code matching with deterministic tags

### **15.3 State Capture Semantics Audit Surface**

- evaluator/runtime/distributed/replay snapshot domains are explicitly defined
- snapshot checkpoints are deterministic and boundary-anchored
- snapshot payload canonicalization and key ordering are deterministic
- snapshot digest surfaces are stable for equivalent semantic checkpoints

### **15.4 Replay Alignment Semantics Audit Surface**

- replay -> debugger cursor alignment uses canonical event index and digest anchors
- debugger -> replay stepping preserves replay cursor and semantic boundaries
- replay equivalence visualization surfaces semantic/order/metadata digest parity
- drift and mismatch domain classification is deterministic and schema-stable

### **15.5 Distributed Debugging Semantics Audit Surface**

- lineage visualization includes partition/lease/commit/reconcile/replay-collector markers
- distributed stepping semantics preserve deterministic distributed ordering
- distributed replay alignment preserves local semantic equivalence expectations
- distributed determinism visualization exposes reconcile ordering and idempotence markers

### **15.6 Error and Recovery Debugging Audit Surface**

- error breakpoint semantics align to canonical error family and code model
- recovery stepping semantics for retry/fallback/compensating actions are deterministic
- deterministic error envelope inspection includes required propagation tags
- distributed error inspection preserves deterministic reconcile and replay alignment semantics

### **15.7 B3.1 Required Audit Reporting Outputs**

B3.1 audit runs must include:

- B3.1 Stepping Semantics Report
- B3.1 Breakpoint Semantics Report
- B3.1 State Capture Semantics Report
- B3.1 Replay Alignment Semantics Report
- B3.1 Distributed Debugging Semantics Report
- B3.1 Error and Recovery Debugging Report
- B3.1 consolidated PASS / CONDITIONAL PASS / FAIL verdict

## **16. B3.2 Runtime Debugger v1 Implementation Audit Expansion**

This section defines implementation-level audit surfaces for B3.2 and is mandatory for B3.2 validation and follow-on implementation tranches.

### **16.1 Stepping Engine Audit Surface**

- step-in/step-out/step-over behavior is deterministic across equivalent traces
- step-to-next-evaluator-call, runtime-transition, distributed-event, and error boundaries are correctly resolved
- replay cursor constraints are preserved during stepping
- mismatch boundary controls prevent unacknowledged cross-mismatch stepping

### **16.2 Breakpoint Engine Audit Surface**

- scena/IR/EffectiveIR/evaluator/runtime/distributed breakpoint families are executable and deterministic
- conditional and metadata breakpoints evaluate canonical fields only
- error breakpoints match canonical family/code surfaces
- breakpoint hit ordering follows canonical priority and lexical tie-break

### **16.3 State Capture Engine Audit Surface**

- evaluator/runtime/distributed/replay snapshot domains are emitted at deterministic checkpoints
- snapshot payload canonicalization is stable
- snapshot digest surfaces are stable for equivalent checkpoints
- snapshot records are schema-stable and reproducible

### **16.4 Replay Alignment Engine Audit Surface**

- replay -> debugger cursor alignment is deterministic
- mismatch domains are detected and surfaced deterministically
- digest comparison surfaces include semantic/order/metadata/transition-vector markers
- canonical envelope diff output is deterministic

### **16.5 Distributed Debugging Engine Audit Surface**

- lineage lane model includes partition/lease/commit/reconcile/replay-collector semantics
- lane ordering is deterministic and tie-break stable
- distributed stepping boundaries are deterministic
- distributed replay alignment preserves deterministic equivalence expectations

### **16.6 Envelope Inspection and Error/Recovery Debugging Audit Surface**

- scena-evaluator and evaluator-runtime envelope inspection is schema-aware and deterministic
- canonical error envelope inspection validates deterministic propagation tags
- error/recovery stepping semantics are deterministic
- distributed error inspection remains deterministic and replay-aligned

### **16.7 B3.2 Required Validation Evidence**

- `pytest tests/unit/test_runtime_debugger_v1_b32.py -q` -> 20 passed

### **16.8 B3.2 Required Audit Reporting Outputs**

B3.2 audit runs must include:

- B3.2 Stepping Engine Report
- B3.2 Breakpoint Engine Report
- B3.2 State Capture Engine Report
- B3.2 Replay Alignment Engine Report
- B3.2 Distributed Debugging Engine Report
- B3.2 Envelope Inspection and Error/Recovery Debugging Report
- B3.2 consolidated PASS / CONDITIONAL PASS / FAIL verdict

## **16.1 B3.2.1 Golden/Dark Tests + User Documentation**

This section defines B3.2.1 implementation-fix-forward audit surfaces and is mandatory for B3.2 validation gate closure.

### **16.1.1 Golden Test Audit Surface**

- golden stepping tests cover scena/IR/EffectiveIR/evaluator/runtime boundaries
- golden breakpoint tests cover location, distributed, metadata, and error breakpoints
- golden state capture tests verify canonical snapshot and digest equivalence
- golden replay alignment tests verify cursor and digest equivalence surfaces
- golden distributed tests verify lineage ordering and replay alignment

### **16.1.2 Dark Test Audit Surface**

- dark tests cover ordering drift, metadata drift, digest mismatch, and replay mismatch domains
- dark tests cover invalid envelope handling for scena-evaluator/evaluator-runtime/error envelopes
- dark tests cover breakpoint conflict determinism
- dark tests cover distributed divergence and reconcile/partition drift handling
- dark tests verify deterministic mismatch reporting and cursor behavior

### **16.1.3 User Documentation Audit Surface**

- user guide documents debugger startup and command flow
- stepping semantics are explained in user-facing terms
- breakpoint usage and conflict interpretation are documented
- replay alignment and drift interpretation workflows are documented
- distributed lineage and error/recovery inspection workflows are documented

### **16.1.4 Mismatch Reporting Audit Surface**

- mismatch-domain reporting is deterministic for equivalent drift inputs
- mismatch reports include replay and metadata drift classification surfaces
- mismatch-gated stepping behavior is explicit and deterministic

### **16.1.5 Distributed Divergence Handling Audit Surface**

- distributed divergence is detected deterministically
- partition/lease/commit/reconcile divergence handling is explicit and repeatable
- distributed replay-alignment failures preserve deterministic verdict behavior

### **16.1.6 B3.2.1 Required Validation Evidence**

- `pytest tests/unit/test_runtime_debugger_v1_b321_golden.py tests/unit/test_runtime_debugger_v1_b321_dark.py tests/unit/test_runtime_debugger_v1_b32.py -q` -> passing

### **16.1.7 B3.2.1 Required Audit Reporting Outputs**

B3.2.1 audit runs must include:

- B3.2.1 Golden Test Report
- B3.2.1 Dark Test Report
- B3.2.1 Mismatch Reporting Report
- B3.2.1 Distributed Divergence Report
- B3.2.1 User Documentation Readiness Report
- B3.2.1 consolidated PASS / CONDITIONAL PASS / FAIL verdict

## **17. B3.3 Debugger CLI Integration (Design)**

This section defines design-level audit surfaces for B3.3 and is mandatory for debugger CLI implementation follow-on readiness.

### **17.1 Command Determinism Audit Surface**

- CLI command grammar maps deterministically to debugger command surfaces
- stepping command aliases preserve one-to-one deterministic dispatch behavior
- breakpoint, snapshot, replay, distributed, and inspection command parsing is deterministic
- command normalization is stable across equivalent input forms

### **17.2 Output Determinism Audit Surface**

- CLI outputs are canonical and key-order stable
- row ordering is deterministic for stepping, breakpoints, snapshots, and distributed lanes
- human and machine output modes are schema-stable
- equivalent debugger inputs produce equivalent CLI outputs

### **17.3 Replay and Determinism Alignment Audit Surface**

- replay alignment command surfaces expose deterministic cursor and mismatch-domain outputs
- replay mismatch-gated stepping behavior is explicit and deterministic
- determinism digest surfaces (semantic, ordering, metadata, transition vector) are first-class CLI outputs
- replay drift reporting remains deterministic and classification-stable

### **17.4 Distributed Lineage Correctness Audit Surface**

- distributed lane rendering covers partition/lease/commit/reconcile/replay-collector semantics
- lane ordering is deterministic by canonical tie-break chain
- distributed next/diff command semantics are deterministic
- distributed divergence reporting is deterministic and replay-aligned

### **17.5 Error and Recovery Correctness Audit Surface**

- CLI supports deterministic error breakpoint control surfaces
- error inspection output covers canonical error envelope fields
- recovery stepping behavior remains deterministic and mismatch-safe
- error-chain rendering is stable and contract-aligned

### **17.6 Envelope Inspection Correctness Audit Surface**

- scena-evaluator and evaluator-runtime inspections are schema-aware
- missing required fields are surfaced deterministically
- distributed and error envelope inspection surfaces are deterministic and canonical
- inspection formatting remains stable across equivalent inputs

### **17.7 B3.3 Required Validation Evidence (Design Gate)**

- B3.3 design specification published with command, output, UX, and diagram surfaces
- ADR-0080 published with deterministic CLI integration decision and boundaries
- SIDAS-B Section 17 added with complete audit surfaces
- implementation test plan defined (design only)

### **17.8 B3.3 Required Audit Reporting Outputs**

B3.3 audit runs must include:

- B3.3 CLI Architecture and Session Lifecycle Report
- B3.3 Command Determinism Report
- B3.3 Output Determinism Report
- B3.3 Replay and Determinism Alignment Report
- B3.3 Distributed Lineage CLI Correctness Report
- B3.3 Envelope Inspection and Error/Recovery CLI Report
- B3.3 design readiness PASS / CONDITIONAL PASS / FAIL verdict

## **18. B3.4 Debugger CLI Integration (Implementation)**

This section defines implementation-level audit surfaces for B3.4 and is mandatory for B3.4 validation and B3.4.1 follow-on test/doc tranches.

### **18.1 Command Determinism Audit Surface**

- CLI command parsing is deterministic and canonicalized before dispatch
- command routing maps deterministically to debugger session command surfaces
- stepping, breakpoint, snapshot, replay, distributed, and inspection commands are complete and deterministic
- command errors are surfaced deterministically and never silently swallowed

### **18.2 Output Determinism Audit Surface**

- table/json/ndjson renderers emit stable schemas for equivalent debugger state
- key ordering, row ordering, and lane ordering are deterministic
- breakpoint and snapshot listings are deterministically ordered
- canonical diff surfaces remain deterministic across runs

### **18.3 Replay and Determinism Audit Surface**

- replay alignment command exposes deterministic aligned cursor and mismatch domains
- mismatch-gated stepping behavior remains explicit and deterministic
- determinism digest surfaces are exposed without non-canonical transformation
- replay drift reporting is deterministic and classification-stable

### **18.4 Distributed Lineage Audit Surface**

- distributed lane listing preserves canonical partition/lease/commit/reconcile/replay-collector semantics
- distributed next stepping resolves deterministic boundaries
- distributed diff reporting is deterministic for equivalent runtime/replay inputs
- distributed divergence diagnostics are deterministic and replay-aligned

### **18.5 Error and Recovery Audit Surface**

- error inspection command surfaces canonical error envelope requirements
- error/recovery stepping outputs remain deterministic
- error-chain diagnostics include deterministic propagation markers
- recovery boundary signaling is deterministic and replay-safe

### **18.6 Envelope Inspection Audit Surface**

- inspect envelope/evaluator/runtime/distributed/error commands are schema-aware
- missing-field reporting is deterministic
- canonical metadata section projection is stable across equivalent inputs
- inspection payload formatting is deterministic in all render modes

### **18.7 B3.4 Required Validation Evidence**

- debugger CLI implementation modules are present and wired into entrypoint
- command surfaces implemented across all required categories
- deterministic output pipeline implemented for table/json/ndjson
- targeted implementation smoke commands produce stable structured outputs

### **18.8 B3.4 Required Audit Reporting Outputs**

B3.4 audit runs must include:

- B3.4 CLI Command Determinism Report
- B3.4 Output Determinism Report
- B3.4 Replay and Determinism CLI Report
- B3.4 Distributed Lineage CLI Report
- B3.4 Envelope Inspection and Error/Recovery CLI Report
- B3.4 implementation PASS / CONDITIONAL PASS / FAIL verdict

## **17.1 B3.4.1 Debugger CLI Golden/Dark Tests + User Documentation**

This section defines B3.4.1 implementation-fix-forward audit surfaces and is mandatory for B3.4 validation gate closure.

### **17.1.1 Golden CLI Test Audit Surface**

- golden tests cover deterministic session lifecycle startup and session control commands
- golden tests cover stepping, breakpoints, snapshots, replay/determinism, distributed, and inspection command families
- golden tests assert deterministic output structures, stable ordering, and stable metadata surfaces
- golden tests assert deterministic replay alignment and deterministic digest summary surfaces

### **17.1.2 Dark CLI Test Audit Surface**

- dark tests cover replay drift, digest mismatch, distributed drift/divergence, and mismatch-domain stability
- dark tests cover invalid envelope surfaces and deterministic inspection behavior
- dark tests cover overlapping/conflicting breakpoint scenarios and deterministic hit ordering
- dark tests verify deterministic mismatch-gated cursor behavior

### **17.1.3 User Documentation Audit Surface**

- CLI user guide covers startup/session lifecycle and all command families
- guide documents drift and mismatch-domain interpretation workflows
- guide documents distributed lineage interpretation and divergence workflows
- guide documents error/recovery operator workflows and examples

### **17.1.4 Mismatch Reporting Audit Surface**

- mismatch-domain outputs are deterministic for equivalent replay drift inputs
- drift surfaces include ordering/metadata/replay-cursor/distributed/error-chain categories
- mismatch-gated stepping behavior remains explicit and deterministic

### **17.1.5 Distributed Divergence Handling Audit Surface**

- distributed divergence detection is deterministic across equivalent drift scenarios
- partition/lease/commit/reconcile divergence reporting is deterministic
- distributed replay-alignment failures preserve deterministic verdict behavior

### **17.1.6 B3.4.1 Required Validation Evidence**

- `pytest tests/unit/test_runtime_debugger_cli_b341_golden.py tests/unit/test_runtime_debugger_cli_b341_dark.py -q` -> passing
- CLI guide published at `docs/user/runtime-debugger-cli-guide.md`

### **17.1.7 B3.4.1 Required Audit Reporting Outputs**

B3.4.1 audit runs must include:

- B3.4.1 Golden CLI Test Report
- B3.4.1 Dark CLI Test Report
- B3.4.1 Mismatch Reporting Report
- B3.4.1 Distributed Divergence Report
- B3.4.1 CLI User Documentation Readiness Report
- B3.4.1 consolidated PASS / CONDITIONAL PASS / FAIL verdict

## **18.1 B3.4.SPLIT CLI Boundary Audit & Command Surface Split (Design)**

This section defines design-level audit surfaces for B3.4.SPLIT and is mandatory for CLI boundary freeze readiness for the remainder of Lane B3.

### **18.1.1 Domain Correctness Audit Surface**

- command surfaces are explicitly classified into Chord-domain, Chorais-domain, distributed runtime domain, and tooling domain
- no language command appears in runtime or distributed runtime root namespaces
- no runtime/debug/replay/distributed command appears in language root namespace
- ambiguous bridge commands are split into explicit domain-owned commands

### **18.1.2 Command Determinism Audit Surface**

- canonical command hierarchy and grammar are deterministic and versioned
- command discovery/help surfaces are deterministic across equivalent invocations
- migration alias behavior is deterministic and explicit
- command routing semantics preserve deterministic runtime debugger behavior without semantic mutation

### **18.1.3 Output Determinism Audit Surface**

- output contract model for table/json/ndjson remains deterministic under split roots
- key ordering and row ordering requirements are stable across all CLI roots
- error and deprecation payload schemas are deterministic and machine-parsable
- editor-facing JSON surfaces remain schema-stable across equivalent inputs

### **18.1.4 Distributed and Runtime Separation Audit Surface**

- distributed operational commands are isolated in dedicated `sutarti` namespace
- runtime debugger and replay commands remain under `chorais` runtime namespace
- distributed lineage and reconcile operations are not exposed under language root
- distributed namespace remains contract-consumptive and runtime-only

### **18.1.5 Tooling Separation Audit Surface**

- canonical tooling command model is explicit (`chorais <tool>`)
- optional first-class tool wrappers are alias-only and non-canonical
- tooling commands do not cross language/runtime domain boundaries
- tooling namespace growth does not require mixed-root command introduction

### **18.1.6 Governance Compliance Audit Surface**

- split plan enforces Chord language-only and Chorais runtime-only governance boundaries
- split plan preserves replay/debug, determinism, distributed, and error-handling contract obligations
- split plan introduces no runtime-loop or compiler semantic mutation
- split plan preserves stable command APIs for IDE integration surfaces

### **18.1.7 B3.4.SPLIT Required Validation Evidence (Design Gate)**

- B3.4.SPLIT design document published with command-domain inventory and canonical hierarchy
- ADR-0081 published with decision, alternatives, governance boundaries, and compatibility policy
- Path B overview updated with B3.4.SPLIT tranche record
- SIDAS-B Section 18.1 published with complete CLI boundary audit surfaces

### **18.1.8 B3.4.SPLIT Required Audit Reporting Outputs**

B3.4.SPLIT audit runs must include:

- B3.4.SPLIT CLI Domain Correctness Report
- B3.4.SPLIT Command Surface Determinism Report
- B3.4.SPLIT Output Determinism and UX Consistency Report
- B3.4.SPLIT Distributed Runtime Namespace Separation Report
- B3.4.SPLIT Tooling Namespace Separation Report
- B3.4.SPLIT governance readiness PASS / CONDITIONAL PASS / FAIL verdict

## **18.2 B3.M1 Observability Tools Unified Design (Design)**

This section defines design-level audit surfaces for B3.M1 and is mandatory for the observability tranche readiness of Lane B3.

### **18.2.1 Unified Envelope Model Audit Surface**

- trace, profiling, distributed, replay, determinism, and lineage envelopes share a canonical base shape
- tool-specific envelopes extend the shared base without conflicting field semantics
- envelope ordering, keys, and schema versioning remain deterministic

### **18.2.2 Unified UX Model Audit Surface**

- table/json/ndjson output modes are supported across all observability tools
- filtering and navigation semantics are deterministic and documented
- human-readable and machine-readable surfaces remain aligned

### **18.2.3 Unified CLI Model Audit Surface**

- canonical tool roots are `chorais trace`, `chorais profile`, `chorais distributed`, `chorais replay`, `chorais determinism`, and `chorais lineage`
- each tool remains root-owned and boundary-compliant
- no tool introduces cross-domain command leakage

### **18.2.4 Trace Viewer Audit Surface**

- trace timeline and event stream views are deterministic
- envelope inspection reflects the trace source-of-truth
- trace filters preserve canonical ordering and stable selection identity

### **18.2.5 Profiler Audit Surface**

- deterministic profiling spans are the canonical audit surface
- hotspot and call-graph outputs are stable
- sampling, when present, remains subordinate to deterministic profiling

### **18.2.6 Distributed Execution Visualiser Audit Surface**

- distributed lane ordering remains canonical
- lane timeline and lane diff views are deterministic
- Sutarti namespace boundaries remain respected

### **18.2.7 Replay Inspector Audit Surface**

- replay alignment and drift categorisation are deterministic
- mismatch domains are canonical and stable
- blocked boundary reporting remains reproducible

### **18.2.8 Determinism Visualiser Audit Surface**

- digest and stability reports are deterministic
- drift and mismatch matrices preserve canonical ordering
- replay and distributed projections remain aligned

### **18.2.9 Lineage Debugger Audit Surface**

- lineage graphs and diffs are deterministic
- replay/distributed provenance remains explicit
- node and edge ordering is canonical

### **18.2.10 B3.M1 Required Validation Evidence**

- B3.M1 unified design document published
- six tool-specific design documents published
- ADRs 0082 through 0087 published
- SIDAS-B section 18.2 published
- Path B overview updated with B3.M1 tranche record
- session log entry recorded for B3.M1 design tranche

### **18.2.11 B3.M1 Required Audit Reporting Outputs**

B3.M1 audit runs must include:

- B3.M1 Unified Envelope Model Report
- B3.M1 Unified UX Model Report
- B3.M1 Unified CLI Model Report
- B3.M1 Trace Viewer Report
- B3.M1 Profiler Report
- B3.M1 Distributed Execution Visualiser Report
- B3.M1 Replay Inspector Report
- B3.M1 Determinism Visualiser Report
- B3.M1 Lineage Debugger Report
- B3.M1 observability tranche PASS / CONDITIONAL PASS / FAIL verdict

### **18.2.12 B3.M2 Observability Tools Unified Implementation Skeleton**

This section defines implementation-level audit surfaces for B3.M2 and is mandatory for scaffold readiness of Lane B3.

### **18.2.13 Determinism Surfaces**

- observability tool skeletons return fixed placeholder payloads
- placeholder payloads use canonical key ordering and stable tool identifiers
- no randomized identifiers, timestamps, or environment-derived values are introduced by the skeletons

### **18.2.14 Placeholder Output Surfaces**

- each tool emits the same payload shape with tool-specific fixed names and messages
- table/json/ndjson rendering stays deterministic across equivalent invocations
- placeholder output remains machine-parseable and human-readable

### **18.2.15 CLI Integration Surfaces**

- `chorais trace`, `chorais profile`, `chorais distributed`, `chorais replay`, `chorais determinism`, and `chorais lineage` dispatch to their corresponding skeleton classes
- each command accepts `--format json|table|ndjson`
- each command exits with code `0` on placeholder execution

### **18.2.16 Boundary Compliance Surfaces**

- no scena/evaluator/runtime semantics are modified
- no distributed semantics are implemented
- no evaluator/provider imports are introduced
- no external I/O is performed by the skeleton modules

### **18.2.17 B3.M2 Required Validation Evidence**

- observability package skeleton files published
- CLI dispatcher wiring published in `chorais/cli/main.py`
- B3.M2 implementation note document published
- ADRs 0082 through 0087 updated with skeleton summary material
- Path B overview updated with B3.M2 tranche record
- session log entry recorded for B3.M2 implementation tranche

### **18.2.18 B3.M2 Required Audit Reporting Outputs**

B3.M2 audit runs must include:

- B3.M2 Skeleton Importability Report
- B3.M2 CLI Dispatch Determinism Report
- B3.M2 Placeholder Output Report
- B3.M2 Boundary Compliance Report
- B3.M2 observability skeleton PASS / CONDITIONAL PASS / FAIL verdict

## **18.3 B3.M3 Observability Tools Unified Implementation**

This section defines implementation-level audit surfaces for B3.M3 and is mandatory for full observability implementation readiness of Lane B3.

### **18.3.1 Determinism Audit Surfaces**

- all six tools implement deterministic ordering rules with explicit canonical tie-breaks
- output rendering remains deterministic in table/json/ndjson modes
- no randomness, time-derived ordering, or process-local hash behavior affects outputs

### **18.3.2 Envelope Audit Surfaces**

- each tool ingests envelope JSON objects only
- envelope normalization and classification are deterministic and schema-aware
- reference envelope ingestion for diff/comparison paths is deterministic

### **18.3.3 CLI Audit Surfaces**

- `chorais trace`, `chorais profile`, `chorais distributed`, `chorais replay`, `chorais determinism`, and `chorais lineage` dispatch to full implementations
- CLI supports deterministic filters and `--format json|table|ndjson`
- invalid envelope input surfaces deterministic machine-readable error envelopes

### **18.3.4 Ordering Audit Surfaces**

- Trace Viewer ordering: timestamp, domain rank, index
- Profiler ordering: descending cost, name
- Distributed ordering: canonical lane order, then timeline order
- Replay ordering: canonical mismatch-domain order, then position
- Determinism ordering: canonical determinism domain order
- Lineage ordering: node-first graph order and stable edge ordering

### **18.3.5 Boundary Compliance Audit Surfaces**

- no scena/IR/EffectiveIR mutation
- no evaluator/provider/runtime-loop mutation
- no debugger semantic mutation
- no distributed execution logic ownership crossover into observability tooling
- no external I/O in analyzer logic beyond stdout/stderr via CLI renderer

### **18.3.6 B3.M3 Required Validation Evidence**

- full observability modules published for all six tools
- CLI integration in `chorais/cli/main.py` published with deterministic filters and formats
- B3.M3 implementation note published
- ADRs 0082 through 0087 updated with full implementation sections
- SIDAS-B section 18.3 published
- Path B overview updated with B3.M3 tranche record
- session log entry recorded for B3.M3 implementation tranche

### **18.3.7 B3.M3 Required Audit Reporting Outputs**

B3.M3 audit runs must include:

- B3.M3 Envelope Ingestion Determinism Report
- B3.M3 Ordering Determinism Report
- B3.M3 Filtering/Grouping/Graph Determinism Report
- B3.M3 CLI Integration and Error Envelope Report
- B3.M3 Boundary Compliance Report
- B3.M3 observability implementation PASS / CONDITIONAL PASS / FAIL verdict

## **18.4 B3.M4 Observability Tools Unified Test Suites + User Documentation**

This section defines test-and-documentation audit surfaces for B3.M4 and is mandatory for observability certification readiness.

### **18.4.1 Golden Test Audit Surfaces**

- deterministic success-path behavior is validated for all six tools
- deterministic ordering/grouping/diffing/graph/timeline outputs are asserted
- deterministic json/table/ndjson rendering is asserted for each tool

### **18.4.2 Dark Test Audit Surfaces**

- malformed envelope and sparse envelope behaviors are validated deterministically
- drift/mismatch/inconsistency surfaces are validated deterministically
- invalid JSON and invalid CLI flag handling are validated deterministically

### **18.4.3 Documentation Audit Surfaces**

- unified user guide covers envelope model, UX model, and CLI model
- each tool section includes purpose, schema, usage, flags, filtering, and deterministic guarantees
- guide includes drift/mismatch interpretation and error/recovery workflows

### **18.4.4 Determinism Audit Surfaces**

- golden/dark tests assert stable row ordering and stable metadata surfaces
- deterministic error envelope schema, error code, and row ordering are asserted
- repeated invocations under equivalent inputs are asserted to match exactly

### **18.4.5 Envelope Audit Surfaces**

- tests cover minimal envelopes, multi-event/multi-domain envelopes, multi-lane envelopes, replay chains, determinism domains, and lineage graphs
- tests validate deterministic envelope classification and normalization paths

### **18.4.6 CLI Audit Surfaces**

- tests validate all six `chorais` observability command roots
- tests validate json/table/ndjson output contracts
- tests validate deterministic error behavior for invalid JSON and invalid flags

### **18.4.7 B3.M4 Required Validation Evidence**

- twelve observability test files published under `tests/unit/observability`
- unified user guide published at `docs/user/observability-tools-guide.md`
- ADRs 0082 through 0087 updated with test strategy and coverage sections
- SIDAS-B section 18.4 published
- Path B overview updated with B3.M4 tranche record
- session log entry recorded for B3.M4 tranche

### **18.4.8 B3.M4 Required Audit Reporting Outputs**

B3.M4 audit runs must include:

- B3.M4 Golden Determinism Report
- B3.M4 Dark Behavior Determinism Report
- B3.M4 Envelope Classification and Schema Report
- B3.M4 CLI Error Envelope and Flag Handling Report
- B3.M4 User Documentation Completeness Report
- B3.M4 certification PASS / CONDITIONAL PASS / FAIL verdict

## **18.5 B3.M5.FIX Trace Viewer Implementation Alignment**

This section defines fix-forward audit surfaces for B3.M5.FIX and is mandatory for Trace Viewer re-certification under B3.M5 validation scope.

### **18.5.1 Design Alignment Audit Surface**

- Trace Viewer CLI structure matches B3.M1 subcommand model exactly
- Trace views (timeline, stream, inspect, filter) are mapped to deterministic analyzer paths
- no design contract relaxation is introduced in implementation or docs

### **18.5.2 Required-Field Audit Surface**

- trace event required fields are enforced: `timestamp`, `domain`, `index`, `kind`, `message`
- missing required fields emit deterministic error envelopes
- required-field validation is deterministic across equivalent payloads

### **18.5.3 CLI Subcommand Audit Surface**

- `chorais trace timeline` is wired and deterministic
- `chorais trace stream` is wired and deterministic
- `chorais trace inspect` is wired and deterministic
- `chorais trace filter` is wired and deterministic
- trace help and argparse surfaces reflect subcommand ownership and deterministic flag handling

### **18.5.4 Ordering Audit Surface**

- timeline ordering is canonical: timestamp asc, domain canonical rank, index asc
- ordering behavior is stable across render formats and equivalent envelopes
- ordering does not depend on process-local nondeterministic state

### **18.5.5 Error-Envelope Audit Surface**

- invalid trace envelope JSON remains deterministic with stable error code and row ordering
- missing-field trace errors remain deterministic with stable details shape
- CLI return code is non-zero for deterministic trace validation failures

### **18.5.6 B3.M5.FIX Required Validation Evidence**

- trace CLI subcommand model published in `chorais/cli/main.py`
- trace required-field enforcement and ordering updates published in `chorais/observability/_core.py` and `chorais/observability/trace_viewer_v1.py`
- trace golden/dark suites updated in `tests/unit/observability/test_trace_viewer_v1_golden.py` and `tests/unit/observability/test_trace_viewer_v1_dark.py`
- user guide and ADR-0082 updated for trace alignment
- Path B overview updated with B3.M5.FIX tranche record
- session log entry recorded for B3.M5.FIX

### **18.5.7 B3.M5.FIX Required Audit Reporting Outputs**

B3.M5.FIX audit runs must include:

- B3.M5.FIX Design Alignment Report
- B3.M5.FIX Required-Field Enforcement Report
- B3.M5.FIX Trace CLI Subcommand Determinism Report
- B3.M5.FIX Trace Ordering Determinism Report
- B3.M5.FIX Error-Envelope Determinism Report
- B3.M5.FIX recertification PASS / CONDITIONAL PASS / FAIL verdict

## **18.6 B3.M5.FIX2 Trace Viewer Envelope Contract Completion**

This section defines fix-forward audit surfaces for B3.M5.FIX2 and is mandatory for completion of Trace Viewer B3.M1 contract alignment.

### **18.6.1 Direct-Form Audit Surface**

- direct-form Trace Viewer invocation is supported: `chorais trace <trace-envelope>`
- direct-form invocation defaults to `timeline` view deterministically
- direct-form and subcommand forms coexist without CLI boundary regressions

### **18.6.2 Envelope-Level Required-Field Audit Surface**

- required trace envelope fields are enforced: `envelope_type`, `schema_version`, `cursor`, `determinism`, `replay`, `distributed`
- `envelope_type` is validated as `trace`
- missing/invalid required envelope fields emit deterministic error envelopes

### **18.6.3 Ordering Audit Surface**

- timeline ordering remains canonical: timestamp asc, domain canonical rank, index asc
- ordering behavior remains stable across equivalent payloads and render formats

### **18.6.4 Error-Envelope Audit Surface**

- invalid JSON envelope errors remain deterministic
- missing required envelope field errors are deterministic with stable details shape
- missing required event field errors remain deterministic with stable details shape
- error envelope rows remain stable: tool, status, message, details

### **18.6.5 B3.M5.FIX2 Required Validation Evidence**

- direct-form trace CLI path published in `chorais/cli/main.py`
- trace required envelope/event field validation published in `chorais/observability/_core.py` and `chorais/observability/trace_viewer_v1.py`
- trace golden/dark tests updated for direct-form and envelope contract checks
- user guide and ADR-0082 updated to reflect direct-form and envelope-level requirements
- Path B overview updated with B3.M5.FIX2 tranche record
- session log entry recorded for B3.M5.FIX2

### **18.6.6 B3.M5.FIX2 Required Audit Reporting Outputs**

B3.M5.FIX2 audit runs must include:

- B3.M5.FIX2 Direct-Form CLI Determinism Report
- B3.M5.FIX2 Envelope Required-Field Enforcement Report
- B3.M5.FIX2 Trace Ordering Determinism Report
- B3.M5.FIX2 Error-Envelope Determinism Report
- B3.M5.FIX2 completion PASS / CONDITIONAL PASS / FAIL verdict

## **17.2 B3.4.FIX Debugger CLI Determinism & Boundary Compliance**

This section defines fix-forward audit surfaces for B3.4.FIX and is mandatory for B3.4.V gate re-certification.

### **17.2.1 Session Token Determinism Audit Surface**

- debugger session token is derived from canonical deterministic metadata digest
- token generation is stable across processes and interpreter invocations for equivalent session metadata
- token generation does not use runtime-randomized hash salts

### **17.2.2 Canonical Distributed Lane Ordering Audit Surface**

- distributed lane outputs use canonical lane order:
	- partition
	- lease
	- commit
	- reconcile
	- replay_collector
	- distributed_error_reconcile
- canonical lane ordering is preserved in distributed lanes/diff surfaces
- within-lane event ordering remains deterministic by canonical tie-break rules

### **17.2.3 CLI Boundary Enforcement Audit Surface**

- `chord` root does not dispatch runtime debugger command surfaces
- `chorais` root does not identify as `chord` and remains runtime-oriented
- `sutarti` remains isolated distributed-runtime namespace placeholder
- no cross-domain command leakage across chord/chorais/sutarti roots

### **17.2.4 Design Alignment Audit Surface**

- utility commands `commands`/`introspect`/`format` are design-canonicalized
- universal `--quiet` requirement is explicitly removed for v1 interactive command surfaces
- user documentation reflects final utility and output-mode decisions

### **17.2.5 Expanded Determinism Test Surface Audit**

- golden suite includes deterministic table rendering assertions
- golden suite includes deterministic ndjson rendering assertions
- golden suite includes deterministic unknown-command error-envelope assertions
- golden suite includes cross-process stable session token assertions

### **17.2.6 B3.4.FIX Required Validation Evidence**

- `pytest tests/unit/test_runtime_debugger_cli_b341_golden.py tests/unit/test_runtime_debugger_cli_b341_dark.py -q` -> passing
- B3.4.FIX implementation notes recorded in B3.4 tranche implementation document
- ADR-0080 updated with fix-forward determinism/boundary/design-alignment decisions

### **17.2.7 B3.4.FIX Required Audit Reporting Outputs**

B3.4.FIX audit runs must include:

- B3.4.FIX Session Token Determinism Report
- B3.4.FIX Distributed Lane Ordering Report
- B3.4.FIX CLI Boundary Enforcement Report
- B3.4.FIX Design Alignment Report
- B3.4.FIX Expanded Determinism Test Coverage Report
- B3.4.FIX recertification PASS / CONDITIONAL PASS / FAIL verdict

