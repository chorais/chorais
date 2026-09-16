# X.8.4.8 — Security Determinism Model

**Ticket**: X.8.4.8  
**Status**: Implemented  
**Module**: `chorais/execution/security_determinism.py`  
**Tests**: `tests/unit/test_security_determinism_x848.py`

---

## 1. Objective

Define the canonical determinism model that ensures:

> **Every security-relevant decision is identical given identical inputs.**

This model is the mathematical backbone of the X.8.4 security enforcement tranche.
It governs:

- trust classification
- provenance validation
- evaluator enforcement
- runtime enforcement
- federated enforcement
- diagnostics
- envelope hashing
- replay validation

---

## 2. Scope

### In-scope

This document defines determinism rules for surfaces implemented in:

| Ticket  | Surface                              |
|---------|--------------------------------------|
| X.8.4.1 | Loader security gate                 |
| X.8.4.2 | Provider/persona/pipe security gate  |
| X.8.4.3 | Security posture                     |
| X.8.4.4 | Runtime security enforcement         |
| X.8.4.5 | Federated security enforcement       |
| X.8.4.6 | Security provenance model            |
| X.8.4.7 | Security diagnostics model           |
| —       | Execution envelope hashing/sealing   |
| X.8.4.9 | Replay enforcement (referenced)      |

### Out-of-scope

This document does **not** redefine:

- trust classification rules (X.8.4.1/X.8.4.2)
- provenance structure (X.8.4.6)
- diagnostic structure (X.8.4.7)
- replay semantics (X.8.4.9)
- envelope structure

---

## 3. Canonical Ordering Constants

All security surfaces share a single authoritative set of ordering constants
defined in `security_determinism.py`. These constants are the single source of
truth; all other modules import from here.

### 3.1 Trust Order

```python
CANONICAL_TRUST_ORDER: dict[str, int] = {
    "unknown":   0,
    "untrusted": 1,
    "guest":     2,
    "trusted":   3,
}
```

Invariant: `trusted > guest > untrusted > unknown`.

### 3.2 Trust Rank (extended)

```python
CANONICAL_TRUST_RANK: dict[str, int] = {
    "untrusted":  0,
    "guest":      1,
    "external":   2,
    "partner":    3,
    "authorized": 4,
    "trusted":    5,
    "high_trust": 6,
}
```

### 3.3 Severity Order

```python
CANONICAL_SEVERITY_ORDER: dict[str, int] = {
    "BLOCK": 0,
    "ERROR": 1,
    "WARN":  2,
    "INFO":  3,
}
```

Invariant: BLOCK(0) < ERROR(1) < WARN(2) < INFO(3). Lower index = more severe.

### 3.4 Evaluator Order

```python
CANONICAL_EVALUATOR_ORDER: dict[str, int] = {
    "security":      0,
    "governance":    1,
    "precedence":    2,
    "federation":    3,
    "compatibility": 4,
    "replay_sealing":5,
}
```

Security evaluator always runs first. This is the canonical order for all
pipeline sequencing, diagnostic sorting, and replay reconstruction.

---

## 4. Nondeterministic-Token Detection

Any security-relevant payload that contains a nondeterministic token is a
hard determinism violation. The canonical set of forbidden tokens is:

```python
NONDETERMINISTIC_TOKENS: frozenset[str] = frozenset({
    "random", "randint", "uuid4", "os.environ", "time.time", "datetime.now"
})
```

Detection functions:

- `has_nondeterministic_token(value) -> bool`
- `nondeterministic_tokens_present(value) -> list[str]`

Both operate on the lowercased string representation of `value`, making them
safe to apply to arbitrary Python objects.

---

## 5. Deterministic Trust Classification

### Rules

1. Given identical signatures, authorities, metadata, provenance, and trust
   configuration → trust classification must be identical (§3.1).
2. Trust classification must not depend on timestamps, environment variables,
   node identity, random values, or non-canonical ordering (§3.2).
3. Trust levels are ordered `trusted > guest > untrusted > unknown` (§3.3).
4. Trust divergence is severity **BLOCK** (§3.4).

### Assertion function

```python
assert_trust_classification_deterministic(
    trust_a: str,
    trust_b: str,
    context_label: str = "",
) -> DeterminismValidationResult
```

Compares two independently computed trust classifications.  Any mismatch
produces a `DeterminismViolation(rule=TRUST_CLASSIFICATION, severity="BLOCK")`.

### Predicate

```python
is_canonical_trust_ordering(trust_levels: Sequence[str]) -> bool
```

Returns `True` if the sequence is in canonical descending privilege order.

---

## 6. Deterministic Provenance Validation

### Rules

1. Given identical provenance chains → identical validation results (§4.1).
2. Signature validation must not depend on local clock, environment, or node
   identity (§4.2).
3. Authority allowlists must be canonically sorted (§4.3).
4. Parent → child ordering must be canonical (§4.4).
5. Provenance divergence is severity **BLOCK** (§4.5).

### Assertion functions

```python
assert_provenance_chain_deterministic(
    chain_a: Sequence[str],
    chain_b: Sequence[str],
    context_label: str = "",
) -> DeterminismValidationResult

assert_authority_allowlist_canonical(
    allowlist: Sequence[str],
    context_label: str = "",
) -> DeterminismValidationResult
```

`chain_a` and `chain_b` are serialised provenance chains produced by
`serialize_provenance_chain` (X.8.4.6).

---

## 7. Deterministic Evaluator Behaviour

### Rules

Per §5 of the spec:

- Evaluators must produce identical outputs for identical inputs.
- Evaluators must produce identical diagnostics for identical violations.
- Evaluators must never mutate posture or provenance.
- Evaluators must never introduce nondeterministic ordering.
- Evaluators must never depend on runtime timestamps.

### Assertion function

```python
assert_evaluator_output_deterministic(
    allowed_a: bool,
    diagnostics_a: Sequence[Any],
    allowed_b: bool,
    diagnostics_b: Sequence[Any],
    context_label: str = "",
) -> DeterminismValidationResult
```

Compares the `allowed` flag and the diagnostic sequence fingerprint
`(code, severity, evaluator, posture_domain)` from two independent runs.

---

## 8. Deterministic Runtime Enforcement

### Rules

Per §6:

- Trust boundaries applied deterministically.
- Scena/binding/federated/routing trust requirements applied deterministically.
- No dependency on node identity, environment, or nondeterministic ordering.

### Assertion function

```python
assert_enforcement_deterministic(
    result_a: Any,
    result_b: Any,
    context_label: str = "",
) -> DeterminismValidationResult
```

Compares `allowed`, `blocked`, `security_level`, and diagnostic fingerprints
on two `RuntimeSecurityEnforcementResult`-compatible objects.

---

## 9. Deterministic Federated Enforcement

### Rules

Per §7:

- Federated trust classification is deterministic.
- Federated provenance validation is deterministic.
- Federated routing validation is deterministic.
- Federated node identity validation is deterministic.
- No dependency on network latency, node-specific metadata, or nondeterministic
  routing decisions.
- Federated divergence is severity **BLOCK**.

### Assertion function

```python
assert_federated_enforcement_deterministic(
    result_a: Any,
    result_b: Any,
    context_label: str = "",
) -> DeterminismValidationResult
```

---

## 10. Deterministic Diagnostics

### Rules

Per §8:

- Diagnostics are constructed deterministically.
- Canonical severity mapping (`BLOCK < ERROR < WARN < INFO`).
- Canonical evaluator ordering (security=0, governance=1, …).
- Canonical diagnostic ordering (6-tuple sort key from X.8.4.7).
- Canonical provenance included.
- Deterministic serialization.
- Diagnostics must not include runtime timestamps, nondeterministic metadata,
  or nondeterministic ordering.

### Assertion functions

```python
assert_diagnostics_deterministic(
    diags_a: Sequence[Any],
    diags_b: Sequence[Any],
    context_label: str = "",
) -> DeterminismValidationResult

assert_diagnostic_provenance_deterministic(
    provenance_a: Sequence[tuple[str, ...]],
    provenance_b: Sequence[tuple[str, ...]],
    context_label: str = "",
) -> DeterminismValidationResult
```

### Predicate

```python
is_canonical_severity_ordering(severities: Sequence[str]) -> bool
```

---

## 11. Deterministic Envelope Hashing

### Rules

Per §9:

- Envelope hash includes: security posture, trust metadata, provenance,
  diagnostics, and evaluator outputs.
- Hash must be canonical, stable, deterministic across nodes, runs, and replay.
- Hash divergence is severity **BLOCK**.
- Payload must not contain nondeterministic tokens.

### Assertion functions

```python
assert_envelope_hash_deterministic(
    hash_a: str,
    hash_b: str,
    context_label: str = "",
) -> DeterminismValidationResult

assert_envelope_payload_canonical(
    payload: dict[str, Any],
    context_label: str = "",
) -> DeterminismValidationResult
```

`assert_envelope_payload_canonical` serialises the payload via
`canonical_json` (replay contract) and checks for nondeterministic tokens in
the resulting JSON string.

---

## 12. Deterministic Replay

### Rules

Per §10:

- Replay must reconstruct: trust classification, provenance, diagnostics,
  envelope, posture, federated trust, and evaluator outputs.
- Replay divergence is severity **BLOCK**.
- Replay must not depend on runtime timestamps, node identity, or
  nondeterministic ordering.

### Assertion function

```python
assert_replay_deterministic(
    *,
    original_allowed: bool,
    replay_allowed: bool,
    original_diagnostic_codes: Sequence[str],
    replay_diagnostic_codes: Sequence[str],
    original_envelope_hash: str,
    replay_envelope_hash: str,
    context_label: str = "",
) -> DeterminismValidationResult
```

---

## 13. Master Validator

`validate_security_determinism` runs all determinism checks in a single call
and returns an aggregated `DeterminismValidationResult`.

```python
result = validate_security_determinism(
    trust_pairs=[("trusted", "trusted")],
    provenance_chain_pairs=[(chain_a, chain_b)],
    diagnostics_pairs=[(diags_a, diags_b)],
    enforcement_pairs=[(result_a, result_b)],
    federated_enforcement_pairs=[(fed_a, fed_b)],
    envelope_hash_pairs=[("sha256:abc", "sha256:abc")],
    replay_checks=[{
        "original_allowed": True,
        "replay_allowed": True,
        "original_diagnostic_codes": ["X8S01"],
        "replay_diagnostic_codes": ["X8S01"],
        "original_envelope_hash": "sha256:abc",
        "replay_envelope_hash": "sha256:abc",
    }],
)
result.assert_valid()  # raises SecurityDeterminismError on any violation
```

All arguments are optional; omitted surfaces are skipped. All violations
across all surfaces are accumulated into `result.violations`.

---

## 14. DeterminismRule Enumeration

```python
class DeterminismRule(str, Enum):
    TRUST_CLASSIFICATION  = "trust_classification"
    PROVENANCE_VALIDATION = "provenance_validation"
    EVALUATOR_BEHAVIOUR   = "evaluator_behaviour"
    RUNTIME_ENFORCEMENT   = "runtime_enforcement"
    FEDERATED_ENFORCEMENT = "federated_enforcement"
    DIAGNOSTICS           = "diagnostics"
    ENVELOPE_HASH         = "envelope_hash"
    REPLAY                = "replay"
```

Every `DeterminismViolation` carries the rule that was violated.
Every violation is severity **BLOCK**.

---

## 15. Non-Weakening Statement

The X.8.4.8 determinism model:

- Does not relax any governance, security, precedence, federation,
  compatibility, or sealing posture.
- Does not change any enforcement decision.
- Does not suppress any diagnostic.
- Does not alter any trust classification rule.
- Does not alter any provenance chain structure.
- All violations produced by this model are severity BLOCK — the most
  restrictive available severity.
- The `validate_security_determinism` master validator raises
  `SecurityDeterminismError` on any violation, ensuring determinism failures
  are fatal, not silently ignored.

---

## 16. Implemented Artifacts

| Artifact | Path |
|---|---|
| Security determinism module | `chorais/execution/security_determinism.py` |
| Execution package exports | `chorais/execution/__init__.py` |
| Unit + integration tests | `tests/unit/test_security_determinism_x848.py` |
| This documentation | `docs/specs/security/X.8.4.8.security-determinism-model.md` |
