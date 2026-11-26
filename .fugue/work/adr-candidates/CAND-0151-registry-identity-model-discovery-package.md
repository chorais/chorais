# ADR Context Package — Registry Identity Model
## CAND-0151 Discovery Package (Deliverable D-ID-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption
**ADR:** ADR-ID-01 — Registry Identity Model
**Artefact:** CAND-0151-registry-identity-model-discovery-package.md
**Commission Deliverable:** D-ID-1 (`adr-id-01-discovery.md`) per ADR-ID-01-COMMISSION-01 §9
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0151 (reserved at draft time; highest existing number across `docs/adr/` — ADR-0144 — and the candidate corpus — CAND-0150 — is 0150, so next free is 0151, per candidate-area README CM-1)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-ID-01-COMMISSION-01
- Source Refs: ADR-ID-01-COMMISSION-01; AD-PRR-01-01; AD-RA-ADR-1-CLOSURE-01; D-ADR-1 (adr-catalogue-01.md); ARM-01
- Disposition Authority: external

---

# 1. Purpose

This package fulfils the discovery stage of the sequence commissioned by
ADR-ID-01-COMMISSION-01 §10:

```text
Discover
↓
Analyse
↓
Draft
```

It produces the ADR Context Package for the Registry Identity Model,
containing the five discovery outputs required by commission §6:

```text
Identity Doctrine Summary
Identity Evidence Matrix
Identity Stability Analysis
Reference Churn Analysis
RegistryHub Conformance Review
```

This package is read-only with respect to architecture: it adopts no
position on any open question. Classification follows the discovery
discipline: Known claims carry path + locator citations; Unknown is
preferred over invention; Assumed claims are labelled with provenance.

---

# 2. Settled Inputs

Not reopened.

## Core Doctrine

```text
TM-1    Domains Own
FM-7    Families
TY-8    Type Is Declared
RL-M    Relationships From References
AD-1    Advertisement Is Declaration
AP-M    Declarations Are Exercised
```

## Identity Doctrine

```text
I-1 .. I-11
registry-identity-v1.md
(RA-CORE:1 deliverable; accepted by
AD-RA-CORE-1-CLOSURE-01)
```

## Federation And Adoption Doctrine

```text
FED-1   Authority Domain Federation
FED-4   Authority Boundary = Federation Boundary
DIS-5   Authority Visibility Model
CON-2   Equivalent Understanding
TR-2    Authority Provenance Model
TR-LAYER-1  Layered Trust
OC-01 / OC-01A / OC-01B
```

## Adoption Record

```text
ARM-01              ADR Readiness Matrix
D-ADR-1             adr-catalogue-01.md
                    (ADOPTED)
AD-PRR-01-01        Reconciliation Ruling
                    (ED-30 residuals routed here)
```

---

# 3. Governing Question

The commission's governing question is:

```text
What constitutes the
identity of a
registry declaration?
```

The commission's mandatory questions are:

```text
IQ-1  What elements comprise identity?
IQ-2  How does identity relate to Domain,
      Authority, Ownership?
IQ-3  When is identity preserved?
      When is identity replaced?
IQ-4  How should references behave across
      identity-preserving and
      identity-changing events?
IQ-5  How does identity behave across
      Visibility, Discovery, Resolution
      boundaries?
IQ-6  Can identity survive Python, Go,
      other languages, different
      storage models?
```

---

# 4. Identity Doctrine Summary

Commission output 1.

The adopted identity doctrine is ratified in two places:
`registry-identity-v1.md` (RA-CORE:1) and ADR-0100. This ADR
ratifies the former in ADR form; it does not re-derive it.

## 4.1 From registry-identity-v1.md

```text
I-1   Identity is core
      to registry architecture.

I-2   Eight identity properties
      (IP-1 .. IP-8):
      Globally unique
      Immutable
      Opaque
      Location-independent
      Locally generatable
      Centrally unallocated
      Runtime-silent
      Stable across implementations

I-3   Canonical form:
      namespace/name@version
      Version is part of identity,
      not metadata.
      A new version is a new identity.
      Namespaces are identity-scoping,
      not ownership domains;
      they confer no authority.

I-4   Identity, Locator and
      Discovery Expression are
      layered and never conflated.
      Resolution states never alter
      identity or authority.

I-5   Address → Reference → Record.
      Reference =
      {ContractType, RecordId}.

I-6   The addressability boundary
      is a role, not a component.

I-7   Identity confers no authority.
      RP-3 names Authority separately.

I-8   Identity claims carry
      evidence grades.

I-9   Lineage is continuity,
      not rewrite.
      supersedes / derived_from.
      Estate boundaries are crossed
      by lineage, not by rekeying.

I-10  Issuance is out of scope.
      IP-5 / IP-6 stand without
      an issuer.

I-11  Validation failures are
      loud and typed (G-1).
```

## 4.2 From ADR-0100 (root ratification)

ADR-0100 ratifies identity as a first-class architectural domain
with ten categories, of which Category 1 is Registry Identity:

```text
Category 1 — Registry Identity
Form:    namespace/name@version
Scope:   Registry · Runtime
Authority:
  Registration and contract layer
  (not the hub — RH-7)
Participation:
  Identity-keyed lookup and access;
  discovery; namespace allowlist
  enforcement
```

Source: `docs/adr/ADR-0100-architectural-identity-model.md`
L72 (§Identity Categories, row 1).

Binding amendments relevant to this ADR:

```text
A1  Categories are extensible,
    not exhaustive.               (L68)
A2  No unified identity
    correlation surface is
    required or implied.          (L121)
A3  Identity Authority ≠
    Identity Access.
    RegistryHub is an access
    host and carrier, not an
    authority.                    (L100)
A4  Identity Freeze is a
    pattern, not a specific
    runtime implementation.       (L88)
A5  No generic Trait→Identity
    resolution mechanism is
    ratified.                     (L124)
```

ADR-0100's ratified findings that constrain this ADR:

```text
AF-1  Identity is a first-class domain
AF-2  Identity is distributed
AF-3  Identity is layered
AF-4  Identity is deterministic
AF-5  Identity freeze creates
      architectural stability
AF-6  Identity equality is a
      replay primitive
```

Source: `docs/adr/ADR-0100-architectural-identity-model.md` L37-46.

ADR-0100 explicitly rejected a single unified identifier and naming
RegistryHub as identity authority (L128-129). This ADR inherits both
rejections as settled posture.

---

# 5. Identity Evidence Matrix

Commission output 2.

## 5.1 Known

Each entry carries path + locator.

```text
K-1  Canonical grammar ratified:
     namespace/name@version;
     version is part of identity;
     namespaces are identity-scoping,
     not ownership.
     Source:
       .fugue/history/REGISTRY-ARCHITECTURE/
         RA-CORE-1/registry-identity-v1.md
       §I-3

K-2  Identity properties IP-1..IP-8
     ratified.
     Source: same file, §I-2

K-3  Identity / Locator /
     Discovery Expression layering.
     Source: same file, §I-4

K-4  Reference structure:
     {ContractType, RecordId}.
     Source: same file, §I-5
     (RL-M; registry-object-v1 O-5)

K-5  Identity confers no authority.
     Source: same file, §I-7

K-6  Lineage is continuity
     (supersedes / derived_from).
     Source: same file, §I-9

K-7  Issuance out of scope;
     IP-5/IP-6 stand without
     an issuer.
     Source: same file, §I-10

K-8  Loud typed validation failure.
     Source: same file, §I-11

K-9  Registry Identity is
     ADR-0100 Category 1; authority
     resides in registration and
     contract layer, not the hub.
     Source:
       docs/adr/ADR-0100-architectural-identity-model.md
       L72; L94-101 (A3)

K-10 ADR-0100 categories extensible
     (A1); no correlation surface
     required (A2); freeze is a
     pattern (A4); no trait→identity
     mechanism (A5).
     Source: same file, L68, L121,
     L88, L124

K-11 Freeze requirements binding
     as baseline: deterministic
     winner with recorded tie-break;
     canonical identity; re-derivable
     selection; auditable frozen
     record; deterministic envelope.
     Source: docs/adr/ADR-0096-
       deterministic-selection-identity-freeze.md
       L42

K-12 RegistryEntry canonical schema
     includes id, category, namespace,
     version; SemanticVersion formal;
     major-version-match compatibility.
     Source: docs/adr/0002-canonical-
       registry-contract.md L65-69, L74,
     L118-122

K-13 ED-30 residuals routed here by
     AD-PRR-01-01 §5: KQ-05 (identity
     stability under reorganisation)
     and RIA-10 (reference churn).
     Source:
       .fugue/future/future-concern-register.md
       L807-811;
       .fugue/history/REGISTRY-ARCHITECTURE/
         PRR-01/prr-01-findings-v1.md
       L881-882, L947-951

K-14 ED-30 document boundaries:
     respect ADR-0140/0142/0143/0144/
     0119/0126; URI formats, schemes,
     address specs, DB schemas,
     networking protocols out of scope.
     Source:
       .fugue/future/ED-30-registry-identity-
         addressability-resolution-semantics.md
       L493-511, L517-531
       (locator corroborated by
       registry-reconciliation-05 L152-156)

K-15 Catalogue scope for ADR-ID-01:
     ratification of adopted grammar;
     second decision axis = identity
     stability (KQ-05, RIA-10);
     open questions = issuance posture,
     stability policy, churn obligations.
     Source:
       .fugue/history/REGISTRY-ARCHITECTURE/
         RA-ADR-1/adr-catalogue-01.md
       L163-167, L211-235, L1049-1053

K-16 CODE — canonical entry identity
     is computed as
     category:name@version.
     Source: chorais/core_identity.py
       L89-91 (canonical_entry_identity)

K-17 CODE — name/version split on "@"
     with default version "1.0" when
     unversioned.
     Source: chorais/core_identity.py
       L94-100 (split_name_and_version)

K-18 CODE — identity contract payload =
     {canonical_id, category, name,
     namespace (lowercased),
     adapter_fingerprint, metadata
     snapshot}; sha256 hash
     (compute_identity_hash, L70-71);
     schema "x13.core.identity.v1".
     Source: chorais/core_identity.py
       L122-138

K-19 CODE — registration defaults
     namespace to "workspace".
     Source: chorais/registry/
       base_registry.py L212-229
       (register signature)

K-20 CODE — identity contract built at
     registration; hash committed into
     entry metadata.
     Source: chorais/registry/
       base_registry.py L233-270

K-21 CODE — declared-vs-expected identity
     hash mismatch raises ValueError
     ("Identity hash mismatch ...").
     Source: chorais/registry/
       base_registry.py L551-566;
     chorais/core_identity.py L141-150
       (validate_declared_identity_hash)

K-22 CODE — namespace impersonation
     guard: namespace=stdlib with
     non-stdlib source blocked.
     Source: chorais/registry/
       base_registry.py L515-529

K-23 CODE — protected-core version
     gazumping guard blocks
     re-registration of an existing
     protected version.
     Source: chorais/registry/
       base_registry.py
       (guard messages in
       _enforce_registration_guards,
       L506-566 region)

K-24 CODE — RegistryEntry is frozen;
     namespace restricted to
     {stdlib, plugins, workspace, scena};
     namespace aliases coerced
     (stdlib/standard_library/
     standard-library → stdlib, etc.).
     Source: chorais/
       registry_entry_boundary_adapter.py
       L52-60, L64-68, L442-448

K-25 CODE — protected core set keyed
     by category:name@version strings
     (e.g. providers:openai@1.0).
     Source: chorais/core_identity.py
       L13-25
```

## 5.2 Unknown

```text
U-1  Which canonical-string reading the
     Authority will ratify for the ADR:
     the doctrinal grammar renders
     namespace/name@version (K-1)
     while the implementation's
     canonical identity string is
     category:name@version with
     namespace carried in the identity
     contract payload and hash
     (K-16, K-18).
     This divergence is recorded as an
     observation in §8; its disposition
     is an Authority matter, not an
     executor one.

U-2  Identity retirement model.
     IP-2 (Immutable) implies a retired
     identity persists; no retirement
     model exists (registry-identity-v1
     §7 open item G-4; ADR-0100
     Future Concern 2, L122).

U-3  Issuance mechanics posture
     (successor authority, reservation).
     registry-identity-v1 §7 open item;
     catalogue open question
     (adr-catalogue-01.md L231-235).

U-4  Identity stability policy per
     reorganisation class (KQ-05,
     RIA-10 raw material; §6 below).

U-5  Reference churn repair obligations
     and their failure semantics
     (RIA-10; §7 below).

U-6  Ownership-in-identity posture:
     whether ownership may participate
     in identity in any encoded form,
     or only by reference
     (KQ-05; constrained by K-1's
     namespace-not-ownership doctrine).

U-7  Residual cross-family reference
     semantics beyond RL-M's reference
     structure — historically routed to
     RA-TAX:2 / RA-REL:3
     (registry-identity-v1 §7); whether
     any residue remains unadopted is
     not established in this package.
```

## 5.3 Assumed

```text
A-1  The identity-contract schema label
     "x13.core.identity.v1" (K-18) is an
     implementation detail, not an
     architectural commitment of this
     ADR. Provenance: naming convention
     observed in code; no doctrine cites
     it.

A-2  PRR-01 census claims about RegistryHub
     identity machinery previously carried
     as Assumed are now upgraded to Known
     by direct code verification
     (K-16..K-25). No census claim relied
     on in this package remains Assumed.
```

---

# 6. Identity Stability Analysis

Commission output 3. Raw material for IQ-3.

## 6.1 What is already settled

```text
Version is part of identity.
A new version is a new identity.
(registry-identity-v1 §I-3)

Identity is immutable (IP-2)
and stable across implementations
(IP-8).
```

Therefore the stability question is NOT
"can an identity change?" — it cannot.
The question is:

```text
For each reorganisation event class,
does the declared thing keep its
identity, or does the event constitute
a new declaration?
```

## 6.2 ADR-0100 stability classes

ADR-0100 (L28) evidences six stability
classes across the identity domain:

```text
Transient
Persistent
Deterministic
Derived
Canonical
Composite
```

Registry Identity (Category 1) sits in the
Persistent/Canonical band. These classes are
evidenced classifications, not a policy.

## 6.3 Reorganisation event classes (RIA-10)

ED-30 RIA-10 (L440-456) names the identity
stability pressure points:

```text
Family renaming
Ownership migration
Hierarchy reorganisation
Registry evolution
Sub-lattice reorganisation
```

Doctrine already answers part of this:

```text
Namespaces confer no authority and
are not ownership domains (K-1) —
so ownership migration cannot be
answered by rekeying identity.

Lineage is continuity, not rewrite:
supersedes / derived_from record
descent without altering identity
(K-6).
```

The remaining open surface is which event
classes are identity-preserving (descended
by lineage) versus identity-constituting
(new declaration), and what references
owe when each occurs. That disposition is
the analysis stage's and the Authority's,
not this package's.

## 6.4 Retirement pressure

Retirement is the unresolved edge of
stability (U-2): immutability implies a
retired identity persists as identity even
when the declaration stops being exercised.
ADR-0100 records retirement explicitly as a
future concern, not solved (L122). This ADR
may define policy posture or route the
concern; it may not contradict IP-2.

---

# 7. Reference Churn Analysis

Commission output 4. Raw material for IQ-4.

## 7.1 Settled structure

References are:

```text
{ContractType, RecordId}
```

(K-4; RL-M). Reference churn policy must
operate on this structure; this ADR does
not invent a new reference format.

## 7.2 Churn sources

Given the settled grammar, identity-changing
events are exactly:

```text
Version change → new identity
Name change → new identity
```

Identity-preserving events are everything
else (movement, reorganisation, lineage
descent — §6.3).

Churn therefore arises when references
point at an identity that is superseded by
a new declaration, or when a target moves
in a way references do not track
(location-independence, IP-4, is designed
to prevent the latter class).

## 7.3 Open obligations surface

The open question (U-5) is the obligation
model:

```text
Detection-only:
  dangling or stale references are
  loud typed failures at use time
  (consistent with I-11 / G-1 and
  OC-01B fail-closed posture)

Repair obligations:
  who must update references when
  an identity-changing event occurs,
  and within what scope

Recording obligations:
  whether supersedes/derived_from
  lineage (K-6) is the mandatory
  bridge that makes old references
  resolvable to their successors
```

No disposition is adopted here.

---

# 8. RegistryHub Conformance Review

Commission output 5.

Evidence standard: implementations are
validation targets, never evidence for
architecture claims. The observations below
assess conformance of RegistryHub code to
adopted doctrine; they authorise nothing
and disposition nothing.

## 8.1 Conformant behaviours observed

```text
C-1  Canonical identity is computed,
     deterministic, and hash-committed
     at registration (K-16, K-18, K-20).

C-2  Version is separated from name by
     a grammar delimiter and is part of
     the canonical identity string
     (K-16, K-17) — consistent with
     "version is part of identity".

C-3  Identity tampering at registration
     fails loudly and typed
     (K-21) — consistent with I-11/G-1
     and OC-01B fail-closed posture.

C-4  Namespace impersonation is blocked
     (K-22) — consistent with identity
     claims carrying evidence grades
     and guards at the registration
     surface.

C-5  Protected-core versions cannot be
     gazumped (K-23) — consistent with
     identity immutability pressure
     (IP-2) at the registration seam.

C-6  RegistryEntry is immutable data
     with namespace/version as
     first-class fields and a closed
     namespace vocabulary (K-24) —
     consistent with declared,
     identity-scoped entries.
```

## 8.2 Divergence observation (recorded, not dispositioned)

```text
The doctrinal canonical grammar is
namespace/name@version (K-1).

The implementation's canonical
identity string is
category:name@version, with namespace
carried as a first-class field of the
RegistryEntry, a first-class field of
the identity-contract payload (and
therefore inside the committed hash),
but NOT inside the canonical_id
string (K-16, K-18, K-24).

Additionally, the implementation
applies a default version of "1.0"
when a declaration is unversioned
(K-17), and a default namespace of
"workspace" (K-19) — defaults are an
issuance-adjacent behaviour the
doctrine does not currently speak to
(U-3).
```

This is an implementation-conformance
observation against the ratified grammar,
not a doctrine conflict: doctrine governs
architecture; the observation records where
an implementation's concrete rendering
differs in string form. Its disposition
(alignment work, doctrinal clarification,
or acceptance as a conformance nuance) is
routed to the ADR's analysis and the
Authority's review. It is recorded here
because a conformance review that omitted
it would be dishonest.

## 8.3 Conformance posture summary

```text
Registration-surface identity discipline:
  CONFORMANT (loud failure, guards,
  hash commitment)

Canonical identity string rendering:
  DIVERGENT IN FORM (namespace placement),
  recorded per §8.2

Unversioned/un-namespaced defaults:
  OUTSIDE CURRENT DOCTRINE SCOPE,
  linked to U-3
```

---

# 9. Related ADRs

```text
ADR-0100  Architectural Identity Model
          — root ratification of the
          identity category model;
          SUPPORTS this ADR (no
          supersession relationship)

ADR-0096  Deterministic Selection &
          Identity Freeze — freeze
          requirements binding as
          baseline

ADR-0097  RegistryHub Architectural Role
          — hub is access host/carrier,
          never identity authority

ADR-0098  Semantic Resolution
          Participation Model —
          identity-keyed lookup (E)

ADR-0099  Common Resolution Vocabulary

ADR-0002  Canonical Registry Contract —
          RegistryEntry schema incl.
          namespace/version fields

ADR-0111  Identity Carriage Model —
          memory-domain execution-identity
          carriage; distinct domain
          (downstream consumer of identity
          concepts; no scope overlap with
          registry declaration identity)

ADR-0119, ADR-0126, ADR-0140, ADR-0142,
ADR-0143, ADR-0144
          — ED-30 boundary ADRs; this
          ADR must respect them
          (K-14)
```

---

# 10. Dependencies

Downstream ADRs that consume this one:

```text
ADR-ADDR-01  Addressability (locator
             boundary sits on identity)
ADR-RES-01   Resolution Model
ADR-RES-02   AP-M / INV-2 Reconciliation
ADR-TRUST-01 Trust & Provenance
             (provenance must identify
             what it is about)
ADR-FAM-01   Family Governance &
             Lifecycle
```

Source: D-ADR-1 dependency graph
(adr-catalogue-01.md).

---

# 11. Blocked By

```text
Nothing.
The commission is active; the
discover → analyse → draft sequence is
authorised by ADR-ID-01-COMMISSION-01 §10.
```

---

# 12. Governance References

```text
ADR-ID-01-COMMISSION-01
AD-PRR-01-01
AD-RA-ADR-1-CLOSURE-01
AD-RA-ADR-1-SUBMISSION-01
ARM-01
OC-01 / OC-01A / OC-01B
CON-2
TR-LAYER-1
Candidate-area README
  (.fugue/work/adr-candidates/README.md)
  — CM-1 naming, CM-5 provenance,
  PWA-2/PWA-3 project scope
```

Commission constraints respected in this
package (§7 of the commission):

```text
No implementation authorised
No storage layout defined
No transport protocol defined
Consistent with OC-01 / OC-01A /
  OC-01B / CON-2 / TR-LAYER-1
```

---

# 13. Sources Examined

Recorded honestly.

## Full reads

```text
docs/adr/ADR-0100-architectural-identity-model.md
  (complete; L1-143)
docs/adr/ADR-0111-identity-carriage-model.md
  (complete; L1-163)
chorais/core_identity.py
  (targeted: L13-25, L70-71, L89-150)
chorais/registry/base_registry.py
  (outline + targeted: L8-16, L212-270,
  L437-445, L460-468, L506-566)
chorais/registry_entry_boundary_adapter.py
  (targeted: L38-60, L64-68, L74-92,
  L106-117, L442-448)
.fugue/work/adr-candidates/README.md
  (complete)
```

## Read in the preceding session of this
## commission (carried forward)

```text
.fugue/history/REGISTRY-ARCHITECTURE/
  RA-CORE-1/registry-identity-v1.md
  (complete; 300 lines)
.fugue/future/ED-30-registry-identity-
  addressability-resolution-semantics.md
  (targeted: RIA section L440-456,
  KQ section L462-491,
  boundaries L493-531)
```

## Locator-verified by search

```text
docs/adr/ADR-0096-deterministic-selection-
  identity-freeze.md (identity-relevant
  locators L42, L56)
docs/adr/0002-canonical-registry-contract.md
  (identity/version locators L65-69,
  L74, L118-122)
.fugue/future/future-concern-register.md
  (ED-30 row, L807-830)
.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
  prr-01-findings-v1.md
  (L543-547, L623-627, L881-900, L947-951)
.fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/
  adr-catalogue-01.md
  (L88-92, L163-167, L211-235, L1049-1053)
```

## Not examined

```text
The remaining ~135 ADRs in docs/adr/ were
located by filename index only; the subset
relevant to identity (§9) was selected and
read or locator-verified. No claim in this
package rests on an unexamined ADR.
```

---

# 14. Open Questions Carried Forward

To the analysis stage:

```text
OQ-1  Canonical-string reading:
      doctrine-vs-implementation
      namespace placement (§8.2) —
      ratify doctrine unchanged and
      record conformance posture, or
      clarify the grammar's rendering.

OQ-2  Stability policy per reorganisation
      class (§6.3): which events are
      identity-preserving vs
      identity-constituting.

OQ-3  Reference churn obligations (§7.3):
      detect-only vs repair vs
      lineage-bridge; failure semantics.

OQ-4  Issuance mechanics posture (U-3):
      reaffirm out-of-scope, or define
      constrained successor-authority
      posture.

OQ-5  Ownership-in-identity posture
      (KQ-05 / U-6): reference-only vs
      constrained participation.

OQ-6  Retirement posture (U-2):
      route as future concern (per
      ADR-0100 precedent) or adopt a
      policy statement consistent with
      IP-2.

OQ-7  Cross-family reference residue
      (U-7): confirm RL-M closure or
      route remainder.
```

---

# 15. Authority Observation

Discovery found the identity domain in an
unusual posture for this programme:

```text
The doctrine is already ratified.
The grammar is already adopted.
The implementation already conforms
in discipline, diverges in string
rendering, and fills two gaps with
defaults the doctrine does not
address.
```

The ADR's work is therefore not discovery
of identity, but the precise decision of
what the ADR form adds: the open axes
(KQ-05, RIA-10, issuance posture,
retirement posture) and the conformance
posture toward the observed divergence.

No position is adopted.

---

END OF PACKAGE

Status: SUBMITTED
