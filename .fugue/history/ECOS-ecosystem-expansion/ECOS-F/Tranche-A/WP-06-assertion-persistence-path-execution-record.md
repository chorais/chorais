# ECOS-F Tranche A
# WP-06 Execution Record
# Assertion Persistence Path

## Status

EXECUTED — CLOSED, awaiting Authority disposition

## Authority Basis

Executed under:

```text
TA-05 D-5
WP-06 Commencement
```

with the authority questions of:

```text
TA-05 D-6
AQ-1 ULID Admission Policy
AQ-2 IA-01 Record Envelope
AQ-3 Assertion Update Semantics
```

and the success condition of:

```text
TA-05 D-7
```

---

# Inputs Consumed

```text
WP-05 Filesystem Provider (internal/store, internal/store/fs)
WP-05 ET-1 / ET-2 error taxonomy
WP-06 Handoff Package (docs/WP-06-HANDOFF.md)
Generated contract artefacts (WP-04, regeneration gate verified empty)
Generated positive fixture corpus
IA-01 Persistence Contract
```

---

# Implementation Surface

## internal/identity (new)

Canonical ULID form validation (IA-01 §2.2):

```text
26 characters
Crockford Base32, uppercase only (lowercase rejected, never folded)
timestamp head ≤ 7 (48-bit timestamp, two excess high bits zero)
```

Identity issuance (generation) is deliberately out of scope (IA-01 §15
explicit non-goal); this package validates form only.

## internal/assertion (new)

The typed FA-ASSERTION record lifecycle over a `store.Store` provider:

```text
New(provider, registerRevision)
Persist(gen.Assertion)            admission through full policy chain
Retrieve(id) (gen.Assertion)      resolution + decode into generated type
Exists(id)                        presence only, no validation
Supersede(priorID, successor)     update semantics (AQ-3)
```

Layering preserved (ADR-0140 D-5):

```text
contract layer (internal/contract/gen)   only conformance authority
provider layer (internal/store, fs)      storage + ET-1/ET-2 taxonomy
path layer (internal/assertion)          lifecycle policies
identity layer (internal/identity)       canonical ULID form
```

The WP-05 provider surface was not modified. No contract artefact was
modified. No hand-authored contract asset was created.

---

# AQ Dispositions

## AQ-1 — ULID Admission Policy

DETERMINED: enforced at the path layer, fail closed (ET-1).

```text
The assertion identity and every record identity it references
(Evidence, Derived From, Supersedes, Contradictions) must be a
canonical ULID at admission (IA-01 §2.2; IR-1).
```

Layering clarification: the generated contract layer constrains identifier
structure only. The WP-04 fixture identities (for example
`asrt-positive-001`) are conformance placeholders and remain admissible at
the provider surface; the path layer adds the identity admission policy
above contract conformance. The WP-04 fixture corpus was not modified;
path tests substitute ULID identities explicitly and leave all other
fixture content untouched.

Retrieval is deliberately NOT identity-policy gated: a non-ULID identity
cannot exist as an admitted record, and absent-identity retrieval degrades
as ET-2 (resolution is an availability discipline, ACA-10 D-4).

## AQ-2 — IA-01 Record Envelope

DETERMINED: deferred. Not introduced in WP-06.

Reason: the WP-04 canonical interchange envelope has closed envelope keys;
the generated validator rejects unknown envelope keys (`E-ENVELOPE`). Any
envelope-level extension (RecordVersion, LifecycleState, StorageClass,
timestamps) is therefore a contract-surface amendment requiring a Canonical
Contract Register revision, which WP-06 is not authorised to perform
(TA-05 clarification; TA-04 D-5 amendment constraint).

Consequences recorded:

```text
RecordVersion-based optimistic concurrency (IA-01 §9.2) is deferred
with envelope introduction.

The contract envelope already carries identity (object.Id, IR-1),
type, and register revision; the IA-01 Record Envelope extends
rather than replaces it.

No contradiction with contract authority was discovered; the
deferral is staged, tracked, and surfaced to the Authority.
```

## AQ-3 — Assertion Update Semantics

DETERMINED: admitted assertions are immutable; updates are expressed as
supersession.

```text
An update is a NEW assertion record whose Supersedes reference
includes the prior record.

Prior record absent            → ET-2 (degradation, never success)
Successor missing the link     → ET-1 (field Supersedes)
Successor identity exists      → ET-1 (duplicate, provider)
Prior record                   → never mutated, never destroyed
                                 (IA-01 §11.1 historical preservation)
```

Rationale: the FA-ASSERTION contract itself carries `Supersedes`
(ADR-0116 D-3 responsibility table), so supersession is the
contract-aligned evolution mechanism. In-place mutation would require
RecordVersion state (deferred with AQ-2) and would conflict with the
provider's duplicate-identity fail-closed discipline and IA-01 §11.1.

---

# TA-05 D-7 Chain Demonstration

Demonstrated by `internal/assertion` test `TestTA05D7MilestoneChain`:

```text
Generated Assertion      generated fixture, identity-substituted
Validation               provider admission gate (gen.ValidateLatticeDocument)
Persistence              path → provider → records/FA-ASSERTION/<Id>.yaml
Retrieval                decode into generated type, DeepEqual round trip
Identity Behaviour       non-ULID admission ET-1; absent identity ET-2
Update Behaviour         supersession: successor linked, prior immutable,
                         lineage retrievable
Contract Preservation    every persisted document in the lifecycle
                         revalidates against the generated contract layer
```

Additional guards:

```text
TestPathRenderingMatchesProviderTypedPath
  the path-layer envelope rendering is byte-identical to the WP-05
  provider typed path for the same assertion value — mechanical
  drift guard across the two renderings.

13 assertion-path tests + 2 identity tests, covering:
  admission policy (identity, references, contract violations),
  duplicate fail-closed, ET-2 absence, corrupt-record retrieval
  fail closed, full supersession lifecycle, constructor discipline.
```

---

# Verification Results

```text
go build ./...        PASS
go vet ./...          PASS
go test ./...         PASS (assertion, identity, fs, tests)
regeneration gate     PASS (empty diff — WP-04 artefacts unchanged)
```

No new external dependency was introduced (`gopkg.in/yaml.v3` already in
use). `go.mod` unchanged.

---

# Findings

## F-1

The first complete Assertion lifecycle is operational:

```text
admission → persistence → retrieval → supersession
```

## F-2

The path adds no contract semantics; the generated contract layer remains
the only validation authority, and the WP-05 provider surface is unmodified.

## F-3

AQ-1, AQ-2 and AQ-3 are dispositioned as recorded above; none reopens
WP-02, WP-04 or contract authority, and no contradiction was discovered.

## F-4

The contract envelope's closed-key property is what defers the IA-01
Record Envelope; envelope introduction is a Canonical Contract Register
revision concern, surfaced as a future contract work item (CCR domain).

## F-5

Identity issuance (ULID generation) remains an open implementation concern
for future work packages; only canonical-form validation exists.

---

# Success Condition Statement

TA-05 D-7 is demonstrated in full through the milestone-chain test, using
the Filesystem Provider delivered by WP-05, without contract
reinterpretation and without modifying any contract artefact.

---

# Deliverables For Downstream Work Packages

```text
internal/assertion          typed assertion lifecycle (WP-07, WP-08 input)
internal/identity           canonical ULID form validation
docs/assertion-path.md      API, policies, AQ dispositions, error mapping
```

WP-08 (Integration Test Foundation) inherits the proven chain:

```text
Contract → Generated Type → Filesystem Provider → Persist Assertion →
Retrieve Assertion → Validate Assertion → Integration Success
```

---

# Limitations Surfaced (owned, not lapsed)

```text
RecordVersion / optimistic concurrency — deferred with IA-01 Record
Envelope (AQ-2); contract register revision concern.

Identity issuance — ULID generation not implemented (IA-01 §15
non-goal at persistence layer); future concern.

In-place update / delete — do not exist; supersession is the only
update path (AQ-3).

Provider-level limitations carry through unchanged
(docs/providers/filesystem.md).
```

---

# WP-06 Disposition Requested

WP-06 is submitted for Authority disposition as:

```text
COMPLETE
```

with the AQ dispositions of TA-05 D-6 recorded herein for review.

## End Of WP-06 Execution Record
