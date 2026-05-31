# IR Canonical Contract Addendum

Ticket: X.8.9.3  
Tranche: X.8.9  
Category: Canonicalization  
Status: Accepted (Governance Conductor)  
Dependencies: X.8.9.1 Authoritative Canonicalization Charter; X.8.9.2 Scena Canonical Contract Addendum

## 1) Authority and Purpose

- This addendum defines the canonical contract for IR-origin metadata under the authoritative runtime pipeline.
- This addendum is subordinate to and constrained by the Authoritative Canonicalization Charter.
- This addendum consumes and preserves scena canonical semantics defined in the Scena Canonical Contract Addendum.
- This addendum governs canonical form, normalization, ordering, invariants, and determinism for IR metadata.
- This addendum is implementation-agnostic and does not prescribe code-level mechanisms.

## 2) IR Canonical Form Definition

### 2.1 Canonical IR Form

- IR canonical form is the unique authoritative representation of equivalent IR semantic state.
- An IR payload is canonical only when required canonical fields are present, normalized, and ordered under this addendum.
- Canonical IR form must preserve scena to IR semantic continuity and remain transition-safe for IR to registry continuity.

### 2.2 IR Field Posture

| Field posture | Governance meaning | Decision posture |
|---|---|---|
| Required Canonical | Mandatory IR fields required for authoritative transition and downstream continuity | Must be present, normalized, and ordered |
| Conditional Canonical | Canonical only when declared IR capability or context is active | Must conform to canonical shape when applicable |
| Non-Canonical | Informational or compatibility-only IR metadata | Must not influence authoritative decisions |
| Deprecated | Transitional or retired IR metadata fields | Must not influence authoritative decisions |

### 2.3 Required Canonical IR Field Families

- Canonical identity family: IR identity and identity lineage semantics.
- Canonical posture family: IR posture semantics relevant to authoritative evaluation.
- Canonical governance-context family: IR governance context semantics required for policy continuity.
- Canonical structural family: IR structural semantics required for deterministic downstream interpretation.
- Canonical execution-context family: IR execution context semantics required for deterministic registry continuity.

### 2.4 Conditional Canonical IR Field Families

- Capability-conditional IR semantics: canonical only when declared capability context is active.
- Evaluator-conditional IR semantics: canonical only when evaluator posture context is active.
- Federation-conditional IR semantics: canonical only when federation context is explicitly active at IR boundary.

### 2.5 Non-Canonical and Deprecated IR Posture

- Non-canonical IR metadata may be retained for traceability but cannot alter canonical outcomes.
- Deprecated IR metadata is outside authoritative decision posture and cannot contribute to scena to IR or IR to registry arbitration.
- Dependency on non-canonical or deprecated IR metadata for authoritative outcomes is a governance violation.

## 3) IR Normalization Ruleset

### 3.1 IR Normalization Semantics

- Equivalent IR semantics must normalize to equivalent IR canonical outputs.
- IR normalization must be deterministic, idempotent, and invariant-preserving.
- IR normalization must reject ambiguous semantic states.
- IR normalization must not infer authoritative meaning from deprecated fields.

### 3.2 Required IR Transformations

- Shape normalization: IR canonical structures must conform to declared IR canonical schema families.
- Type normalization: IR canonical fields must hold stable declared types.
- Value normalization: IR canonical values must resolve to stable comparable representations.
- Alias collapse: synonymous IR metadata labels must converge to canonical identities.
- Compatibility isolation: compatibility metadata may remain as non-canonical context but cannot influence canonical IR semantics.
- Deprecated isolation: deprecated IR fields must be excluded from authoritative IR semantics.

### 3.3 IR Canonical Normalization Outcomes

- Outcome IR-N1: canonical IR identity continuity is preserved.
- Outcome IR-N2: canonical IR posture continuity is preserved.
- Outcome IR-N3: canonical IR governance-context continuity is preserved.
- Outcome IR-N4: canonical IR structural continuity is preserved.
- Outcome IR-N5: IR canonical state is deterministic across scena-origin transitions.

## 4) IR Ordering Ruleset

### 4.1 Deterministic IR Ordering Rules

- Canonical IR ordering must be stable for identical semantic IR state.
- Canonical IR ordering must be total within declared IR canonical schema families.
- Canonical IR ordering must be equivalent across scena to IR transitions for equivalent upstream semantics.
- Canonical IR ordering must remain continuity-safe for IR to registry transition.

### 4.2 IR Ordering Invariants

- Ordering invariant IR-O1: equivalent canonical IR payloads produce identical ordered representations.
- Ordering invariant IR-O2: non-canonical IR metadata presence does not alter canonical ordering.
- Ordering invariant IR-O3: repeated IR canonicalization does not alter ordered output.
- Ordering invariant IR-O4: scena to IR ordering class is preserved for equivalent semantic state.
- Ordering invariant IR-O5: IR ordering class is preserved for deterministic transition into registry semantics.

### 4.3 IR Ordering Stability Guarantees

- Stability under replay: repeated IR canonicalization yields unchanged ordering.
- Stability under transport: IR canonical ordering survives serialization boundaries.
- Stability under transition: scena to IR and IR to registry transitions preserve ordering equivalence class.

## 5) IR Metadata Invariants Table

| Invariant ID | Invariant | Applies to | Governance requirement |
|---|---|---|---|
| IR-I1 | IR identity continuity | IR canonical metadata | Identity semantics remain stable across normalization and transition |
| IR-I2 | IR posture continuity | IR canonical metadata | Posture semantics remain stable and authoritative |
| IR-I3 | IR deterministic equivalence | IR canonical metadata | Equivalent IR semantics produce equivalent canonical outputs |
| IR-I4 | IR deprecated isolation | IR canonical metadata | Deprecated IR fields cannot influence authoritative outcomes |
| IR-I5 | IR compatibility containment | IR canonical metadata | Compatibility metadata cannot mutate canonical IR semantics |
| IR-I6 | Scena to IR parity preservation | scena to IR transition | Canonical meaning remains equivalent at the scena to IR boundary |
| IR-I7 | IR to registry continuity | IR to registry transition | Canonical meaning remains equivalent at the IR to registry boundary |
| IR-I8 | IR evaluator-envelope readiness | IR canonical metadata | IR canonical outputs remain deterministic for downstream evaluator-envelope alignment |

## 6) IR Determinism Requirements

- Determinism requirement ID1: identical IR semantic input state yields identical IR canonical output state.
- Determinism requirement ID2: scena to IR transition preserves deterministic canonical semantics.
- Determinism requirement ID3: IR to registry transition preserves deterministic canonical semantics.
- Determinism requirement ID4: IR-origin evaluator-envelope propagation context is deterministic for equivalent canonical IR state.
- Determinism requirement ID5: IR canonicalization replay is idempotent and invariant-preserving.
- Determinism requirement ID6: IR determinism conformance evidence is auditable and attributable.

## 7) Scena to IR to Registry Canonicalization Parity Matrix

| Transition segment | Required canonical mapping posture | Required equivalence posture | Governing invariants |
|---|---|---|---|
| scena canonical identity family -> IR identity family | Canonical identity lineage preserved | Normalization and ordering equivalence preserved | IR-I1, IR-I3, IR-I6 |
| scena canonical posture family -> IR posture family | Canonical posture semantics preserved | Normalization and ordering equivalence preserved | IR-I2, IR-I3, IR-I6 |
| scena governance-context family -> IR governance-context family | Governance context continuity preserved | Invariant continuity preserved | IR-I3, IR-I6 |
| IR identity family -> registry identity family | Canonical identity continuity preserved | Normalization and ordering equivalence preserved | IR-I1, IR-I3, IR-I7 |
| IR posture/execution-context family -> registry resolution family | Canonical posture and execution context continuity preserved | Invariant continuity preserved | IR-I2, IR-I3, IR-I7 |
| scena -> IR -> registry composite | End-to-end canonical semantic equivalence maintained | Deterministic transition continuity preserved | IR-I1, IR-I2, IR-I3, IR-I6, IR-I7, IR-I8 |

## 8) IR Compatibility Metadata Retirement Boundaries

- Compatibility metadata may remain only as non-canonical context while retirement proceeds under tranche governance.
- Compatibility metadata cannot be promoted into authoritative IR semantics.
- Transitional IR fields must be classified as deprecated before retirement and excluded from authoritative arbitration.
- Retirement sequencing must preserve scena to IR parity, IR to registry continuity, and deterministic IR invariants.

## 9) Governance Conformance and Usage

- Downstream tickets X.8.9.4 and X.8.9.10 must reference this addendum for IR canonical semantics.
- Any downstream output introducing IR canonical semantics not defined in this addendum requires Governance Conductor amendment.
- Tranche closure must include conformance evidence that IR canonicalization behavior aligns with this addendum, X.8.9.1, and X.8.9.2.

## 10) Completion Statement for X.8.9.3

- The IR Canonical Contract Addendum is established as a governance specification.
- IR canonical form, normalization, ordering, invariants, and determinism are defined.
- Scena to IR parity and IR to registry continuity requirements are defined and traceable.
- The addendum is implementation-agnostic and policy-complete.
- X.8.9.4 and X.8.9.10 are unblocked for governance-aligned execution.
