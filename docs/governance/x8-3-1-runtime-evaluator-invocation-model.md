# X.8.3.1 — Runtime Evaluator Invocation Model

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

**Define the canonical rules, ordering, metadata construction, and runtime semantics for evaluator invocation during scena execution.**

---

## GC Implementation Requirement

**This ticket requires GC to actively implement runtime evaluator invocation.**

GC must:

- integrate evaluator invocation into the scena execution runtime
- construct runtime metadata and runtime context for evaluators
- ensure evaluators run in the exact order defined in X.8.2.B
- ensure runtime posture/trust/federation/compatibility/sealing rules are enforced
- ensure runtime diagnostics propagate correctly
- ensure runtime determinism is preserved
- ensure runtime caching is applied safely
- ensure no evaluator is skipped or bypassed during execution
- add full unit and integration test coverage for runtime evaluator invocation
- ensure no weakening of governance/security/precedence/federation/compatibility/sealing posture

This is a **code-level implementation ticket**.

---

## 1. Objective

Define the **canonical runtime invocation model** for evaluators during scena execution, ensuring:

- evaluators run deterministically during execution
- runtime metadata/context is constructed correctly
- runtime posture is enforced
- runtime provenance is captured
- runtime diagnostics propagate
- runtime caching is safe
- runtime replay sealing is validated

This ticket operationalizes evaluator semantics *inside the execution runtime*.

---

## 2. Scope

### 2.1 In-scope

This ticket defines:

- runtime evaluator invocation rules
- runtime metadata construction
- runtime context construction
- runtime diagnostic propagation
- runtime posture enforcement
- runtime determinism rules
- runtime caching rules
- runtime replay sealing integration

### 2.2 Out-of-scope

This ticket does **not** define:

- evaluator logic (X.8.2.C → X.8.2.H)
- evaluator pipeline ordering (X.8.2.B)
- registry-time evaluator invocation (X.8.2.I)
- scena lifecycle semantics (ADR-0058)
- ingestion/persistence/execution envelope substrate (X.5)

---

## 3. Runtime Invocation Pipeline

During scena execution, evaluators must run in the same order as registry-time invocation:

1. **Governance Evaluator**
2. **Security Evaluator**
3. **Precedence Evaluator**
4. **Federation Evaluator**
5. **Compatibility Evaluator**
6. **Replay Sealing Evaluator**

This ordering is **mandatory** and must not be altered.

---

## 4. Runtime Invocation Phases

Evaluators must run during the following runtime phases:

### 4.1 Pre-Execution Phase

Before execution begins:

- validate scena identity
- validate scena hash
- validate registry hash
- validate execution context
- validate runtime posture

### 4.2 Execution Envelope Construction Phase

During envelope construction:

- validate scena steps
- validate provider/persona/pipe bindings
- validate runtime metadata
- validate runtime provenance
- seal envelope

### 4.3 Execution Phase

During execution:

- validate runtime trust boundaries
- validate runtime federation boundaries
- validate runtime compatibility
- validate runtime posture

### 4.4 Post-Execution Phase

After execution:

- validate replay sealing
- validate envelope hash
- validate provenance chain
- validate runtime determinism

---

## 5. Runtime Metadata Construction

GC must construct runtime metadata including:

### 5.1 Execution Metadata

- execution timestamp (recorded, not generated)
- execution posture
- execution trust level
- execution workspace
- execution federated node (if applicable)

### 5.2 Scena Metadata

- scena canonical hash
- scena config
- scena parameters
- scena provenance

### 5.3 Registry Metadata

- registry canonical hash
- registry provenance

### 5.4 Binding Metadata

- provider metadata
- persona metadata
- pipe metadata

### 5.5 Federated Metadata

- federated trust
- federated provenance
- federated routing hints

### 5.6 Capability Metadata

- required capabilities
- provided capabilities
- version compatibility

---

## 6. Runtime Context Construction

GC must construct runtime context including:

- workspace ID
- execution posture
- trust level
- federated execution context
- scena hash
- registry hash
- envelope hash (if applicable)
- runtime provenance

Context must be:

- immutable
- deterministic
- hash-stable

---

## 7. Runtime Diagnostic Propagation

Runtime diagnostics must:

- accumulate across evaluators
- preserve evaluator provenance
- preserve severity
- preserve ordering
- be included in the execution envelope
- be returned to the orchestrator

Evaluators must not:

- suppress diagnostics
- reorder diagnostics
- mutate diagnostics

---

## 8. Runtime Posture Enforcement

Evaluators must enforce:

### 8.1 Governance Posture

- scena allowed to execute?
- scena allowed in this workspace?
- scena allowed in this posture?

### 8.2 Security Posture

- trust boundary respected?
- persona/provider/pipe allowed?
- scena allowed to access required resources?

### 8.3 Precedence Posture

- correct provider/persona/pipe selected?
- no ambiguous precedence?

### 8.4 Federation Posture

- local vs remote execution allowed?
- federated trust boundaries respected?

### 8.5 Compatibility Posture

- scena steps compatible with runtime?
- scena parameters compatible with provider/persona/pipe?

### 8.6 Replay Sealing Posture

- scena hash valid?
- registry hash valid?
- envelope hash valid?

---

## 9. Runtime Determinism Requirements

GC must ensure:

### 9.1 Deterministic Evaluator Invocation

Given identical scena + context → identical evaluator outputs.

### 9.2 Deterministic Envelope Construction

Envelope must be:

- stable
- hash-deterministic
- provenance-deterministic

### 9.3 Deterministic Replay

Replay must produce:

- identical scena hash
- identical registry hash
- identical envelope hash
- identical diagnostics

### 9.4 Deterministic Federation

Federated execution must not introduce nondeterminism.

---

## 10. Runtime Caching Rules

GC must implement:

### 10.1 Evaluator Runtime Cache

Cache evaluator outputs during execution.

### 10.2 Envelope Runtime Cache

Cache envelope construction results.

### 10.3 Replay Runtime Cache

Cache replay results.

### 10.4 Cache Safety

Caching must not:

- skip evaluators
- skip sealing
- skip precedence selection
- weaken posture

---

## 11. Tests

### Unit Tests

- runtime metadata correctness
- runtime context correctness
- evaluator invocation correctness
- diagnostic propagation correctness
- runtime posture enforcement
- runtime determinism
- runtime caching correctness
- federated runtime correctness

### Integration Tests

- scena execution → replay determinism
- scena execution → envelope sealing
- scena execution → federated determinism
- scena execution → precedence correctness
- scena execution → compatibility correctness
- scena execution → trust boundary correctness

### Non-weakening Check

GC must confirm:

- runtime semantics do not weaken governance posture
- runtime semantics do not weaken security posture
- runtime semantics do not weaken precedence/federation/compatibility/sealing posture

---

## 12. Acceptance Criteria

X.8.3.1 is complete when:

1. Runtime evaluator invocation rules are defined.
2. Runtime metadata model is defined.
3. Runtime context model is defined.
4. Runtime diagnostic propagation rules are defined.
5. Runtime posture model is enforced.
6. Runtime determinism rules are defined.
7. Runtime caching rules are defined.
8. Tests are defined.
9. GC implements runtime evaluator invocation.
10. GC acknowledges X.8.3.1 as the canonical runtime invocation specification.

---
