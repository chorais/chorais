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

