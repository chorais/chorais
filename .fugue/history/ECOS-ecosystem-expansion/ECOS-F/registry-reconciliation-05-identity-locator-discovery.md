# ECOS-F Authority Reconciliation Act

## Registry Ownership, Reference Semantics And Resolution Doctrine

### Deliverable 5 — Identity vs Locator vs Discovery Expression Assessment

Status: Authority-Directed Reconciliation Review. Answers the act's final question on evidence alone. No concept definitions are created.

---

# Final Question

Does the evidence support:

```text
References as pointers
References as artefacts
or
a layered model separating:
    Identity
    Locator
    Discovery Expression
```

---

# Evidence For Each Reading

## "References as pointers"

Supported partially:

```text
PSU-002 L517-526: "References provide Identity only" — the payload
of a reference is identity, not meaning (L527-539: no Meaning,
Confidence, Ranking, Importance, Relationship Semantics).
```

But even PSU-002 refuses the pure-pointer reading: references are
"first-class Core concepts", typed as {ContractType, RecordId}
(L473-497) — structurally richer than pointers.

## "References as artefacts"

Supported partially:

```text
PSU-007 L97-99: "References are knowledge artefacts. References are
not merely storage pointers."
PSU-007 L101-111: resolution is Knowledge/Lifecycle/Traversal
Activity, not a persistence lookup.
PSU-007.6: resolution may return lifecycle states (Retirement,
Archive, Migration records), not just success/failure.
```

## "Layered model separating Identity / Locator / Discovery Expression"

Supported by the widest and highest-grade evidence — each layer is
independently attested:

### Identity

```text
ADR-0142 R-1 (L434-440): every ratified artefact is addressable by
its ratified identity regardless of placement, replication or
storage location.
ADR-0142 D-4 (L706-720): locations have NO semantic standing;
"artefacts are addressable by identity, not by where they are."
ADR-0140 IR-2 (L582-585): the schema records identifier presence,
type and uniqueness — never resolution semantics.
ADR-0140 IR-7 (L610-613): serialisation never mints identity.
plugin_identity_contract.py §6.2/§6.3: identity is name@version;
version is part of identity, not metadata; identity is immutable
after admission (§6.4) and survives registration changes (§6.5).
```

### Locator

```text
ADR-0142 D-4 (L706-720): "A location is an operational locator…
Locations never define ownership, authority, trust, visibility,
governance jurisdiction or knowledge meaning."
PSU-007.10 (L505-530): "Identity should remain independent of
location. Location therefore acts as: Locator Information, Search
Optimisation, Traversal Assistance rather than becoming part of
identity."
PSU-002 L641-651, L689-703: record identity is location
independent; retrieved records possess a Resolution Context separate
from identity and remain location-aware operationally.
ADR-0144 D-1 (L517-525): the addressability invariant is consumed
by placement; execution location is operational.
```

### Discovery Expression

```text
PSU-007.1 (L125-136): "Identity references, locator references,
registry references and discovery references represent distinct
reference classes with different resolution semantics."
PSU-007.2 (L220-227): weak references "identify a candidate class
or semantic equivalence group rather than a specific artefact."
PSU-007.3/.12: weak-reference resolution uses candidate discovery
and may produce candidate sets rather than deterministic targets.
PSU-007.4: resolution should reuse candidate-selection principles
(consistent with ADR-0126: discovery constructs candidates).
Implementation analogue: resolver key-candidate expansion
(resolve.py L76-111) and shorthand expansion
(plugin_identity_contract.py resolve_shorthand L179-205) are
both "how it may be found" forms, distinct from "what it is".
```

### All three layers coexist in one implementation

```text
plugin_identity_contract.py uses and enforces three distinct terms:
  shorthand reference (§6.6)   — how it may be requested
  Plugin Identity (§6.2)       — what it is (name@version)
  composed address (§7.1)      — where/how it is addressed within
                                 a namespace family
…with freeze/replay (§8) binding execution to the identity layer.
```

---

# Assessment

```text
Doctrinal status:  The layered model is ALREADY IMPLIED by ratified
                   ADRs (identity/location separation at ADR-0142
                   grade) and by PSU-007.1's four reference classes;
                   partially supported by PSU-002 (identity-only
                   payloads); contradicted by nothing.

Pointer reading:   True only of reference PAYLOAD (identity-only
                   content), false of reference STATUS.
Artefact reading:  True only of reference STATUS (substrate
                   citizenship, lifecycle), and does not require
                   references to carry meaning.
Layered reading:   Subsumes both, matches every ratified ADR
                   statement, and is already operationalised in
                   code (shorthand / identity / address).
```

## Formal status

The boundary between the three concepts — where each begins, ends
and intersects — is **not ratified anywhere**. It is precisely the
space ED-30 is registered to investigate:

```text
ED-30 core gap (L104-128): "no authoritative position currently
exists for the boundary between: Identifier, Locator, Discovery
Expression as concepts."
ED-30 KQ-01..KQ-05 (L462-489) ask exactly these questions.
ED-30 non-scope (L517-531): URI formats/schemes/standards remain out.
```

---

# Answer

```text
The evidence supports the layered model separating:

    Identity             — what a thing is (ratified identity,
                           version-inclusive where doctrine says so)
    Locator              — where/how it is currently reachable
                           (operational, no semantic standing)
    Discovery Expression — how a class of things may be found
                           (candidate-based, discovery-owned)

…as the reading existing doctrine and existing implementation both
already imply, with the formal concept boundary owned by ED-30.

"References as pointers" survives only as a statement about
reference payload (PSU-002's layer).
"References as artefacts" survives as a statement about reference
status (PSU-007's layer).
Neither is a complete reference doctrine alone; the layered model
is the only reading consistent with all of:
PSU-002, PSU-006, PSU-007, ADR-0140 IR-2/IR-3/IR-7,
ADR-0142 R-1/D-4, ADR-0144 D-1, and the plugin identity contract.
```
