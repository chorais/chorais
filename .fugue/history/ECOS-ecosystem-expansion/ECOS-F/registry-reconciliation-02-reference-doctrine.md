# ECOS-F Authority Reconciliation Act

## Registry Ownership, Reference Semantics And Resolution Doctrine

### Deliverable 2 — Reference Doctrine Assessment

Status: Authority-Directed Reconciliation Review (no new doctrine, no ADRs)

---

# Question

Are references currently treated as pointers, identity tokens,
addresses, artefacts, relationships — or some combination? And does
existing doctrine already support typed references, URI-like
references, identity references, locator references and discovery
expressions?

---

# Evidence

## PSU-002 (Concurrency, Versioning, Record Mutation)

```text
L473-475: "References are first-class Core concepts. References
          shall not be represented as arbitrary identifiers."
L481-497: Reference { ContractType, RecordId } — a typed,
          two-field structure.
L517-526: Reference Principle — "References provide Identity only."
L527-539: References do not provide Meaning, Confidence, Ranking,
          Importance, Relationship Semantics.
```

PSU-002's position: a reference is a **typed identity token** whose
payload is identity and nothing else.

## PSU-007 (Reference Resolution And Knowledge Lifecycle)

```text
L97-99:  "References are knowledge artefacts. References are not
         merely storage pointers."
L101-111: Reference resolution is Knowledge Activity / Lifecycle
          Activity / Traversal Activity, not a persistence lookup.
L125-136 (PSU-007.1): "References are not a single concept within
         Lattice. Identity references, locator references, registry
         references and discovery references represent distinct
         reference classes with different resolution semantics."
L140-150 (PSU-007.5): "Reference characteristics are not necessarily
         mutually exclusive."
L220-227 (PSU-007.2): Weak references "identify a candidate class or
         semantic equivalence group rather than a specific artefact."
L371-379 (PSU-007.6): Resolution is lifecycle-aware; may return a
         lifecycle state (Resolved Record, Retirement Record, Archive
         Record, Migration Record, Unresolved).
L505-530 (PSU-007.10): "Identity should remain independent of
         location. Location therefore acts as: Locator Information,
         Search Optimisation, Traversal Assistance rather than
         becoming part of identity."
```

PSU-007's position: references are substrate citizens **and** already
a multi-class concept — identity, locator, registry and discovery
classes with different resolution semantics.

## Ratified ADRs

```text
ADR-0140 IR-3 (L587-591): "references never embeddings" — objects
          refer by typed reference; content never embedded in place
          of a reference.
IR-4 (L593-595): every cross reference is typed by the contract of
          its target class; untyped/wrong-typed is non-conformant.
IR-2 (L582-585): the schema records an identifier's presence, type
          and uniqueness — never its minting, scoping or resolution
          semantics.
ADR-0142 R-1 (L434-440): every ratified knowledge artefact is
          addressable by its ratified identity regardless of physical
          placement. D-4 (L706-720): "A location is an operational
          locator… Locations have NO semantic standing… artefacts are
          addressable by identity, not by where they are."
```

## Implementation

```text
plugin_identity_contract.py:
  §6.2/§6.3 (L14-19): identity is name@version; version is part of
    identity, not metadata.
  §6.6 (L23-24, L143-147, L172-176): "name" and "name@latest" are
    shorthand references only — never identities; resolving a
    shorthand to a concrete identity is required before execution.
  §7.1 (L151-169): composed form address
    namespace.plugin-name.registration-name@version — an ADDRESS
    derived from identity + registration identity.
  Three distinct terms are used and enforced in code: shorthand
  reference, Plugin Identity, composed address.

chorais/cognition/registry/resolve.py:
  parse_reference (L44-73) accepts scheme-prefixed forms
  (path:, workspace:, plugin:, stdlib:) and requires name@version.
  Resolution is expansion + ordering logic, distinct from identity.
```

## Shared Understanding

```text
F:1 and F:3: no reference/identity/locator doctrine at all
             (negative finding).
F:11 L392-394: "Knowledge artefacts remain independently
             addressable" — asserted without supporting model.
F:11 L907-949: Shared Reference exchange mode uses "Remote
             Resolution" as a characteristic, undefined.
```

---

# Reconciliation Assessment

## The CR-02 contradiction dissolves at layer boundaries

PSU-002 and PSU-007 are not actually asserting opposite things —
they are asserting things at different layers:

```text
PSU-002 "References provide Identity only"
        → constrains reference CONTENT (payload semantics).

PSU-007 "References are knowledge artefacts"
        → constrains reference STATUS (substrate citizenship,
          lifecycle, resolution behaviour).
```

Both are simultaneously satisfiable: **a reference is an artefact
whose payload is identity.** Nothing in either document forbids the
other's claim once the layers are separated. The contradiction is
real only when the two statements are read at the same layer.

## Does doctrine already support the five forms?

```text
Typed references:      YES — PSU-002 Reference{ContractType,
                       RecordId}; ADR-0140 IR-4 (contract-typed
                       cross references, structural grade).
URI-like references:   PARTIAL — observed in implementation only
                       (abyss:// grammar, resolver schemes,
                       composed plugin addresses); no ratified
                       doctrine names them.
Identity references:   YES — PSU-002 Reference Principle +
                       PSU-007.1 identity-reference class +
                       ADR-0142 R-1 (addressability by identity).
Locator references:    YES (implied) — PSU-007.1 names the class;
                       PSU-007.10 and ADR-0142 D-4 both separate
                       location from identity.
Discovery expressions: YES (implied) — PSU-007.1 names the class;
                       PSU-007.2/.3 route weak references through
                       candidate discovery; no grammar exists.
```

## Classification

```text
CR-02 verdict:  Wording-level contradiction; resolves at layer
                separation without either side being wrong.
Remaining gap:  The layered reading is implied by evidence but
                not ratified anywhere — exactly the space ED-30
                (KQ-01..KQ-05) is registered to investigate.
```

---

# Recommendation

```text
Classification: Authority Clarification (primary) +
                Open Question (ED-30, unchanged scope)

An authority note should record that CR-02 reconciles as
content-vs-status layering: "References provide Identity only"
constrains payload; "References are knowledge artefacts" constrains
substrate status. No doctrine is created by this recording — it
identifies the reading the existing evidence already supports.

The formal Identity / Locator / Discovery Expression boundary
remains owned by ED-30 (RIA-01..RIA-10, KQ-01..KQ-05), whose scope
this assessment confirms is correct and unchanged. F11-OQ3
(Shared Reference Lifecycle) remains the owner of reference
expiry/revocation/migration behaviour.
```
