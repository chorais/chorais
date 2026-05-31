# Canonical Registry Entry Invariants

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

**Version**: X.6.0  
**Date**: 2026-04-13  
**Purpose**: Formal specification of all invariants that registry entries must satisfy

---

## Invariant Categories

Registry invariants are organized into 4 categories:

1. **Structural Invariants** (1–4): Entry structure is well-formed
2. **Consistency Invariants** (5–14): Fields are consistent with each other
3. **Temporal Invariants** (15–18): Timestamps follow correct ordering
4. **Audit Invariants** (19–25): Provenance and replay are valid

---

## Structural Invariants

### INV-1: Uniqueness Within Category and Namespace

**Statement**:
```
For any category C and namespace N:
  No two RegistryEntry objects can have (C, N, id) tuple.
```

**Meaning**: The combination of category, namespace, and id must uniquely identify an entry.

**Enforcement**:
- Loader prevents duplicate registration (load-time check in X.6.4)
- Hub lookup uses (category, id) as key within namespace

**Violation Example** ❌:
```python
# Both have (category=provider, namespace=stdlib, id=openai)
entry1 = RegistryEntry(category=PROVIDER, namespace="stdlib", id="openai")
entry2 = RegistryEntry(category=PROVIDER, namespace="stdlib", id="openai")
# VIOLATES INV-1
```

**Valid Example** ✅:
```python
# Different namespaces
entry1 = RegistryEntry(category=PROVIDER, namespace="stdlib", id="openai")
entry2 = RegistryEntry(category=PROVIDER, namespace="workspace", id="openai")
# OK — different namespaces, same id in each
```

---

### INV-2: Version Is Valid SemanticVersion

**Statement**:
```
For any RegistryEntry:
  entry.version must be a valid SemanticVersion (major.minor.patch format).
```

**Format**: `major.minor.patch[-prerelease]`

**Validation Rules**:
- major, minor, patch are non-negative integers
- prerelease (if present) is alphanumeric string

**Enforcement**:
- Constructor validates version in SemanticVersion.parse()
- TypeError raised if format is invalid

**Violation Example** ❌:
```python
entry = RegistryEntry(
    version=SemanticVersion(1, None, 0)  # Invalid: minor is None
)
# VIOLATES INV-2
```

**Valid Example** ✅:
```python
entry = RegistryEntry(
    version=SemanticVersion(1, 2, 3, prerelease="beta")
)
# OK — version is "1.2.3-beta"
```

---

### INV-3: Category Is Valid RegistryCategory Enum

**Statement**:
```
For any RegistryEntry:
  entry.category must be one of RegistryCategory enum values:
  {PROVIDER, MEMORY, SAFETY, PERSONA, CLUSTER, INGRESS, GOVERNOR}
```

**Enforcement**:
- Type system (category: RegistryCategory)
- ValueError raised if invalid category string is passed

**Violation Example** ❌:
```python
entry = RegistryEntry(
    category="unknown_category"  # Not in enum
)
# VIOLATES INV-3
```

**Valid Example** ✅:
```python
entry = RegistryEntry(
    category=RegistryCategory.PROVIDER
)
# OK
```

---

### INV-4: Namespace Is Known Value

**Statement**:
```
For any RegistryEntry:
  entry.namespace must be one of {"stdlib", "plugins", "workspace", "scena"}
```

**Semantics**:
- "stdlib": Standard library entries (immutable, vetted)
- "plugins": Third-party plugin entries
- "workspace": User workspace customizations/overlays
- "scena": Scena-local runtime entries

**Enforcement**:
- Validated in RegistryEntry.validate_invariants()
- Raises RegistryInvariantViolation if invalid

**Violation Example** ❌:
```python
entry = RegistryEntry(
    namespace="custom_layer"  # Not in known set
)
# VIOLATES INV-4
```

**Valid Example** ✅:
```python
entry = RegistryEntry(
    namespace="workspace"
)
# OK
```

---

## Consistency Invariants

### INV-5: Governance Provenance Link

**Statement**:
```
If metadata.governance.provenance_required == True:
  Then provenance.source_id must be non-empty
```

**Meaning**: If governance policy requires provenance tracking, the entry must have a source attribution.

**Enforcement**:
- Checked in RegistryEntry.validate_invariants()
- Also checked at load time (X.6.3 security gate)

**Violation Example** ❌:
```python
entry = RegistryEntry(
    metadata=RegistryMetadata(
        governance=GovernanceMetadata(provenance_required=True),
        ...
    ),
    provenance=RegistryProvenance(source_id="")  # Empty!
)
# VIOLATES INV-5
```

**Valid Example** ✅:
```python
entry = RegistryEntry(
    metadata=RegistryMetadata(
        governance=GovernanceMetadata(provenance_required=True),
        ...
    ),
    provenance=RegistryProvenance(source_id="stdlib")
)
# OK — source_id is set
```

---

### INV-6: Security Signature Completeness

**Statement**:
```
If security.signature is not None:
  Then security.manifest_verified must be True
```

**Meaning**: If entry has a signature, it must have been verified (manifest_verified flag set).

**Enforcement**:
- Checked at load time (X.6.3 security gate)
- Maintains integrity by ensuring signature ↔ verification consistency

**Violation Example** ❌:
```python
entry = RegistryEntry(
    security=RegistrySecurity(
        signature=RegistrySignature(...),  # Signature present
        manifest_verified=False  # But not verified!
    )
)
# VIOLATES INV-6
```

**Valid Example** ✅:
```python
entry = RegistryEntry(
    security=RegistrySecurity(
        signature=RegistrySignature(...),
        manifest_verified=True  # Signature was verified
    )
)
# OK
```

---

### INV-7: Tamper Detection Flag

**Statement**:
```
If security.tamper_detected == True:
  Then entry must not be used in any operation
```

**Meaning**: Tamper detection is a hard-stop condition. Entry must be rejected immediately.

**Enforcement**:
- Checked at load time and before every use
- Raises SecurityVerificationError if True

**Violation Example** ❌:
```python
entry = RegistryEntry(
    security=RegistrySecurity(
        tamper_detected=True
    )
)
# Attempting to use this entry:
hub.get_provider("openai")  # If entry.tamper_detected, hard-stop
# VIOLATES INV-7
```

**Valid Example** ✅:
```python
entry = RegistryEntry(
    security=RegistrySecurity(
        tamper_detected=False  # No tampering detected
    )
)
# OK — entry can be used
```

---

### INV-8: Precedence Transitivity

**Statement**:
```
If layer A has higher precedence than B,
And B has higher precedence than C:
  Then A must have higher precedence than C
```

**Layer Precedence**:
```
scena > workspace > plugins > stdlib
```

**Meaning**: Precedence ordering is transitive (not partial).

**Enforcement**:
- Guaranteed by fixed layer order
- No dynamic reordering allowed

**Example**:
```
scena > workspace (layer order)
workspace > stdlib (layer order)
Therefore: scena > stdlib (transitivity holds)
```

---

### INV-9: Metadata Pillar Presence

**Statement**:
```
For any RegistryEntry:
  All 7 governance metadata pillars must be present (non-None):
  - identity
  - governance
  - behavioral
  - lifecycle
  - forensics
  - ethics
  - compatibility
```

**Enforcement**:
- Type system (all fields are required, not Optional)
- Constructor enforces presence

**Violation Example** ❌:
```python
entry = RegistryEntry(
    metadata=RegistryMetadata(
        identity=...,
        governance=...,
        behavioral=...,
        lifecycle=...,
        forensics=...,
        ethics=...,
        compatibility=None  # Missing compatibility pillar!
    )
)
# VIOLATES INV-9
```

**Valid Example** ✅:
```python
entry = RegistryEntry(
    metadata=RegistryMetadata(
        identity=...,
        governance=...,
        behavioral=...,
        lifecycle=...,
        forensics=...,
        ethics=...,
        compatibility=...  # All 7 pillars present
    )
)
# OK
```

---

### INV-10: Version Compatibility Reflexivity

**Statement**:
```
For any SemanticVersion v:
  v.is_compatible_with(v) == True
```

**Meaning**: Every version is compatible with itself (reflexive property).

**Enforcement**:
- Implemented in SemanticVersion.is_compatible_with()
- Major version of any version equals itself

**Example**:
```python
v = SemanticVersion(1, 2, 3)
assert v.is_compatible_with(v) == True  # Reflexive
```

---

### INV-11: Compatibility Policy Validity

**Statement**:
```
For any CompatibilityPolicy:
  minimum_supported_version.major <= current_version.major <= maximum_version.major
```

**Meaning**: Current version must be within [min, max] bounds.

**Enforcement**:
- Validated at construction
- ValueError raised if bounds are invalid

**Violation Example** ❌:
```python
policy = CompatibilityPolicy(
    current_version=SemanticVersion(2, 0, 0),
    minimum_supported_version=SemanticVersion(2, 1, 0),  # min > current!
    maximum_version=SemanticVersion(3, 0, 0)
)
# VIOLATES INV-11
```

**Valid Example** ✅:
```python
policy = CompatibilityPolicy(
    current_version=SemanticVersion(2, 0, 0),
    minimum_supported_version=SemanticVersion(1, 0, 0),  # min <= current
    maximum_version=SemanticVersion(3, 0, 0)  # max >= current
)
# OK
```

---

### INV-12: Governance Risk/Impact Consistency

**Statement**:
```
For any GovernanceMetadata:
  Both risk_class and impact_class must be specified (non-None)
  Values must be from {"low", "medium", "high", "critical"}
```

**Meaning**: Risk and impact are a paired concern; both must be present.

**Enforcement**:
- Type system (both fields required)
- ValueError if invalid class values

**Violation Example** ❌:
```python
metadata = GovernanceMetadata(
    risk_class="high",
    impact_class=None  # Missing impact class!
)
# VIOLATES INV-12
```

---

### INV-13: Overlay Base Entry Validity

**Statement**:
```
If entry is an OverlayEntry with base_entry_id:
  Then base entry must exist in the base_category registry
```

**Meaning**: Overlays must reference existing base entries.

**Enforcement**:
- Checked during overlay application (X.6.4)
- Raises RegistryInvariantViolation if base not found

**Violation Example** ❌:
```python
overlay = OverlayEntry(
    base_entry_id="nonexistent-provider",  # This entry doesn't exist!
    base_category=RegistryCategory.PROVIDER
)
# VIOLATES INV-13
```

---

### INV-14: Security Trust Levels

**Statement**:
```
For any RegistrySecurity:
  trust_boundary must be one of {"internal", "external", "cross-tenant"}
```

**Enforcement**:
- Enum validation
- ValueError if invalid trust level

**Example**:
```python
security = RegistrySecurity(
    trust_boundary="internal"  # Valid
)

security = RegistrySecurity(
    trust_boundary="unknown"  # Invalid — VIOLATES INV-14
)
```

---

## Temporal Invariants

### INV-15: Timestamp Ordering (Created ≤ Updated)

**Statement**:
```
For any RegistryEntry:
  created_at <= updated_at
```

**Meaning**: Entry creation precedes any updates.

**Enforcement**:
- Checked in validate_invariants()
- Enforced at construction

**Violation Example** ❌:
```python
entry = RegistryEntry(
    created_at=datetime(2026, 4, 13, 15, 0),
    updated_at=datetime(2026, 4, 13, 14, 0)  # Before creation!
)
# VIOLATES INV-15
```

---

### INV-16: Lifecycle Timestamp Ordering

**Statement**:
```
For any LifecycleMetadata:
  created_at <= updated_at <= deprecated_at <= retired_at
  (if any timestamp is None, skip comparison for that field)
```

**Meaning**: Lifecycle timestamps are strictly ordered.

**Enforcement**:
- Checked in validate_invariants()
- Enforced at construction and mutation

**Violation Example** ❌:
```python
lifecycle = LifecycleMetadata(
    created_at=datetime(2026, 1, 1),
    deprecated_at=datetime(2025, 1, 1)  # Before creation!
)
# VIOLATES INV-16
```

---

### INV-17: Last Executed Ordering

**Statement**:
```
For any ForensicsMetadata:
  If last_executed_at is not None:
    last_executed_at >= lifecycle.created_at
```

**Meaning**: Can't execute before entry is created.

**Enforcement**:
- Checked at runtime (updated during execution)

---

### INV-18: Signature Timestamp Validity

**Statement**:
```
For any RegistrySignature:
  signed_at must be a valid datetime (not None)
```

**Enforcement**:
- Type system (signed_at: datetime required)

---

## Audit Invariants

### INV-19: Provenance Chain Determinism

**Statement**:
```
For any RegistryProvenance p1, p2:
  If p1 and p2 are identical:
    Then canonical_hash(p1) == canonical_hash(p2)
  If canonical_hash(p1) == canonical_hash(p2):
    Then p1 and p2 are identical
```

**Meaning**: Hash is deterministic and collision-free.

**Enforcement**:
- Implemented in canonical_hash() (X.6.1)
- Validated by test suite

---

### INV-20: Provenance Chain Link Ordering

**Statement**:
```
For any provenance chain (identity_chain, governance_chain, etc.):
  If chain has multiple links:
    Then links[i].timestamp <= links[i+1].timestamp (ordered by time)
```

**Meaning**: Audit trail is chronological.

**Enforcement**:
- Enforced during chain construction
- Raises RegistryInvariantViolation if out of order

---

### INV-21: Source ID Stability

**Statement**:
```
For any RegistryEntry:
  provenance.source_id must not change after entry creation
```

**Meaning**: Source attribution is immutable.

**Enforcement**:
- Entry is frozen (immutable dataclass)
- No field mutation allowed

---

### INV-22: Replay Equivalence Symmetry

**Statement**:
```
If p1.is_replay_equivalent(p2) == True:
  Then p2.is_replay_equivalent(p1) == True
```

**Meaning**: Replay equivalence is symmetric.

**Enforcement**:
- Implied by deterministic canonical_hash()

---

### INV-23: Manifest Verification Immutability

**Statement**:
```
Once security.manifest_verified is set to True:
  It must never be changed to False (append-only audit trail)
```

**Meaning**: Verification is monotonic increasing.

**Enforcement**:
- Enforced at load time (can only flip False → True, never True → False)

---

### INV-24: Extension Non-Shadowing

**Statement**:
```
For any RegistryMetadata:
  extensions dict must not contain keys matching 7 pillars:
  {"identity", "governance", "behavioral", "lifecycle", "forensics", "ethics", "compatibility"}
```

**Meaning**: Custom extensions cannot shadow/replace core metadata.

**Enforcement**:
- Checked at construction
- KeyError raised if shadowing detected

---

### INV-25: Category Immutability

**Statement**:
```
For any RegistryEntry:
  category field is immutable (set at creation, never changed)
```

**Meaning**: Category defines entry's purpose; cannot change.

**Enforcement**:
- Frozen dataclass (immutable)
- TypeError if attempted mutation

---

## Invariant Validation Function

```python
def validate_all_invariants(entry: RegistryEntry) -> tuple[bool, list[str]]:
    """
    Validate all 25 invariants.
    
    Returns:
        (is_valid, list_of_violations)
    """
    violations = []
    
    # Structural Invariants (1–4)
    if not entry.id:
        violations.append("INV-1: id must be non-empty")
    
    try:
        _ = entry.version  # Will raise if invalid
    except Exception as e:
        violations.append(f"INV-2: {e}")
    
    if entry.category not in RegistryCategory:
        violations.append(f"INV-3: Invalid category {entry.category}")
    
    if entry.namespace not in {"stdlib", "plugins", "workspace", "scena"}:
        violations.append(f"INV-4: Invalid namespace {entry.namespace}")
    
    # Consistency Invariants (5–14)
    if entry.metadata.governance.provenance_required and not entry.provenance.source_id:
        violations.append("INV-5: provenance_required but source_id empty")
    
    if entry.security.signature and not entry.security.manifest_verified:
        violations.append("INV-6: signature present but not verified")
    
    if entry.security.tamper_detected:
        violations.append("INV-7: tamper_detected is True")
    
    # ... (remaining checks)
    
    # Temporal Invariants (15–18)
    if entry.created_at > entry.updated_at:
        violations.append("INV-15: created_at > updated_at")
    
    # ... (remaining checks)
    
    return (len(violations) == 0, violations)
```

---

## Testing Invariants

Each invariant should have:

1. **Violation Test**: Example that violates invariant → error raised
2. **Valid Test**: Example that satisfies invariant → no error
3. **Boundary Test**: Edge case near invariant boundary → correct handling

Example:

```python
def test_inv_5_governance_provenance_link():
    """Test INV-5: If provenance_required, source_id must exist."""
    
    # Violation: provenance_required but no source_id
    violation_entry = RegistryEntry(
        metadata=RegistryMetadata(
            governance=GovernanceMetadata(provenance_required=True),
            ...
        ),
        provenance=RegistryProvenance(source_id="")
    )
    is_valid, violations = violation_entry.validate_invariants()
    assert not is_valid
    assert any("INV-5" in v for v in violations)
    
    # Valid: provenance_required and source_id set
    valid_entry = RegistryEntry(
        metadata=RegistryMetadata(
            governance=GovernanceMetadata(provenance_required=True),
            ...
        ),
        provenance=RegistryProvenance(source_id="stdlib")
    )
    is_valid, violations = valid_entry.validate_invariants()
    assert is_valid
    
    # Boundary: provenance_required=False, source_id="" is OK
    boundary_entry = RegistryEntry(
        metadata=RegistryMetadata(
            governance=GovernanceMetadata(provenance_required=False),
            ...
        ),
        provenance=RegistryProvenance(source_id="")
    )
    is_valid, _ = boundary_entry.validate_invariants()
    assert is_valid  # No provenance required, so empty source_id is OK
```

---

**Status**: ✅ Complete | **Version**: 1.0 | **Last Updated**: 2026-04-13

**Total Invariants**: 25

**Coverage**:
- Structural: 4 invariants
- Consistency: 10 invariants
- Temporal: 4 invariants
- Audit: 7 invariants
