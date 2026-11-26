# Registry Identity — v1

```text
Artefact:   registry-identity-v1.md (RA-CORE:1 deliverable D-3)
Programme:  REGISTRY-ARCHITECTURE
Tranche:    RA-CORE:1 — Registry Core
Status:     SUBMITTED — pending WS-2 Registry Core Submission review determination
Date:       2026-11-25
Inputs:     Authoritative Input Set v1 (accepted AD-WS1-CORPUS-REVIEW-01).
            No new historical recovery (AD-2).
Scope note: This document defines the authoritative identity model for the
            Registry (Q-4). It is implementation-neutral: it defines no
            allocation service, no issuance protocol, no wire format, and no
            storage scheme (R-2; RA-API:4 owns contracts; issuance remains an
            explicit non-goal per the input set). It governs the Registry
            Identity category; other identity categories are referenced, not
            redefined.
```

## Provenance marking

Identical to registry-core-v1 §Provenance marking: `[RA: source]` ratified /
executed authority; `[R: RD-n / AI-n]` formalised recovered decision; `[F]`
new WS-2 formalisation requiring the Authority's WS-2 acceptance.

---

## 1. Identity as a Core Concept

```text
Identity is a CORE architectural concept of the Registry. [F]
```

**Formal role.** Identity is the precondition of every other core concept:
a Record exists in a Registry only by possessing Identity (registry-core-v1
C-1 clause 1; registry-object-v1 RP-1). Identity is ratified doctrine in its
own right: Registry Identity is one of ten identity categories, with
authority at the registration and contract layer, explicitly *not* the
resolution substrate `[RA: ADR-0100]`.

**Why core, not derived.** Remove Identity and there is no participation
(Q-3 P-1), no reference model (registry-object-v1 O-5), no lineage continuity
(O-6), and no basis for evidence attribution (RP-4). The corpus treats
identity as decided more completely than any other concept (RD-1, RD-2).

---

## 2. The Identity-First Principle

### I-1 — Identity precedes persistence and discovery `[F]`, formalising WF-4 from `[R: RD-1]` and `[RA: ADR-0100]`

```text
Identity precedes Persistence.

  A Record is identifiable before it is persisted. Identity
  is never minted as a side effect of storage, and never
  derived from storage location, storage key, or storage
  engine. A persisted thing without prior identity is not a
  Registry Object.

Identity precedes Discovery.

  A Record is discoverable only through its Identity and its
  declared discovery metadata. There is no discovery of an
  unidentifiable record. Discovery expressions select over
  identity and declared attributes; they never conjure
  identity.
```

**Rationale.** WF-4 (AD-WS1-CORPUS-REVIEW-01 §2) accepts
"identity precedes persistence and discovery" as a recovered architectural
position requiring formalisation in subsequent work streams; this section is
that formalisation. Grounding: identity-before-persistence (RD-1, PSU
series); identity-keyed discovery with the registry-mode filter set
(AI-23); "Discovery is Query" over declared attributes, never payload
semantics (AI-23).

### I-2 — Identity properties (normative) `[F]`, formalising `[R: RD-1, AI-2]` with `[RA: ADR-0100]`

Registry Identity is:

```text
  IP-1  Globally unique        one identity, one Record (O-6).
  IP-2  Immutable              identity never changes once
                               established; a new version is a
                               new identity related by lineage.
  IP-3  Opaque                 identity carries no semantics
                               beyond identification; consumers
                               derive nothing from its internal
                               structure.
  IP-4  Location-independent   identity is unaffected by where
                               a Record is stored or resolved;
                               resolution context is separate
                               from identity.
  IP-5  Locally generatable    any conformant implementation can
                               establish identity for its own
                               records without consulting a
                               central allocator.
  IP-6  Centrally unallocated  no central allocation service is
                               required for, or implied by,
                               Registry Identity.
  IP-7  Runtime-silent         runtime boundaries (process, node,
                               estate internals) never appear in
                               identity.
  IP-8  Stable across          identity survives implementation
        implementations        migration, estate transfer, and
                               projection; projections never
                               mint, rewrite, or rekey identity.
```

IP-1..IP-7 restate the converged PSU/ADR-0100 properties (RD-1, AI-2).
IP-8 formalises the Q-4 acceptance criterion ("stable across
implementations") and ACX-4 (Registry Objects outlive implementations).

---

## 3. Canonical Form

### I-3 — Canonical form of Registry Identity `[RA: ADR-0100]`, with `[F]` framing

```text
The canonical form of Registry Identity is:

    namespace/name@version

The version component is part of the identity, not state
about it. A Record's version is not updatable metadata; a
new version is a new identity (registry-object-v1 O-6).
```

The canonical form is ratified at ADR-0100 for the Registry Identity
category and is adopted here unchanged. The ten identity categories of
ADR-0100 stand as ratified; this document governs only the Registry
Identity category and states the model properties (I-2) that the other
categories share where they participate in the Registry (e.g. identity-only
references, registry-object-v1 O-5).

**Namespaces.** A namespace is an identity-scoping construct `[F]`. Namespaces
exist to make IP-5 (local generatability without central allocation)
achievable at scale; they are not ownership domains and do not confer
authority (that is RP-3's role) `[F]` from `[R: RD-1, RD-3]`.

---

## 4. The Identity / Locator / Discovery Layering

### I-4 — Three distinct concerns `[F]`, formalising `[R: RD-2, AI-3]`

```text
Identity, Locator, and Discovery Expression are three
distinct concerns and are never conflated:

  Identity            what the thing IS — permanent, unique,
                      location-independent (§2).

  Locator             WHERE it may presently be found — a
                      resolvable hint, a search optimisation,
                      mutable, optional (registry-object-v1
                      OP-1). A locator never defines ownership,
                      authority, or meaning.

  Discovery Expression  HOW it is sought — a query over
                      identity and declared attributes
                      (key, namespace, version, author,
                      category). A discovery expression never
                      IS an identity and never grants one.

Resolution states (Resolved, Archived, Retired, Unavailable,
AccessDenied, Broken and their recovered equivalents) describe
locator/resolver condition and influence lifecycle decay —
they never alter identity or authority.
```

**Rationale.** RD-2 is the converged reconciliation answer; the resolution-
state rule restates RD-11 and is constrained by ACA-10 (G-2/G-3: resolution
may degrade; protection fails closed).

### I-5 — Address → Reference → Record `[F]`, formalising `[R: AI-3]`

```text
The canonical participation chain is:

  Address     a human-readable, meaningful designation.

  Reference   a deterministic, persisted identity-bearing
              designation — {ContractType, RecordId}
              (registry-object-v1 O-5).

  Record      the Registry Object itself.

Addresses resolve to References; References resolve to
Records. Meaning attaches to Records and their Contracts —
never to Addresses or Locators.
```

### I-6 — The Addressability Boundary `[F]`, formalising `[R: AI-3, RD-7]`

```text
The resolution substrate's entry point (architecturally, the
addressability boundary; in the reference implementation, the
hub role) is where hierarchy ends: beyond it, resolution
proceeds by Identity and Reference, not by nested naming.

The boundary is a ROLE, not a component. Any implementation
may realise the role. The reference implementation's hub
component is one realisation and is not architecture
(registry-core-v1 C-4, C-6).
```

---

## 5. Identity and the Other Core Concepts

### I-7 — Identity and Authority `[F]`, from `[R: RD-3]`, `[RA: ADR-0093, ADR-0142]`

Identity confers no authority. Authority is named separately on the Record
(RP-3). Identity namespaces do not confer authority; locators do not confer
authority; resolution does not confer authority. Authority is never
transferred by transport or topology (fabric routes, does not decide).

### I-8 — Identity and Evidence `[F]`, from `[R: RD-4]`, `[RA: ADR-0105]`

Identity claims are themselves evidenced: an assertion that an identity is
well-formed, live, or authoritative is carried with an evidence grade.
Evidence never rewrites identity (I-2 IP-2), and identity is the stable key
under which evidence accumulates.

### I-9 — Identity and Lineage `[F]`, from `[R: RD-5]`

```text
Identity is continuous through lineage, never through
rewrite.

  Successors inherit identity context through lineage
  relationships (supersedes, derived_from); they never
  retroactively rewrite a predecessor's identity. Estate or
  implementation boundaries are crossed by lineage, not by
  rekeying.
```

This is the mechanism satisfying the Q-7 acceptance criterion (lineage
supports future cross-implementation participation) and the Q-4 criterion
(stability across implementations): continuity travels in relationships, so
identity can remain immutable everywhere.

---

## 6. Issuance Posture

### I-10 — Issuance is out of scope `[F]`, preserving `[R: AI-4]` and the F10-OQ1/FC8 gate

```text
This specification is validation-oriented. It defines what
identity must satisfy for participation (§2–§3) and how
identity behaves (§4–§5). It does not define an issuance
protocol, an allocation service, or a minting authority —
consistent with the recovered position that issuance is an
explicit non-goal and remains unratified (corpus review G-4).
```

Consequence: IP-5/IP-6 stand without an issuer. Where a future authority
ratifies issuance mechanics (e.g. fabric-level identity issuance for
DF-B-adjacent concerns), this model constrains but does not preempt them.

### I-11 — Validation requirements `[F]`, from §2–§3

An identity is Registry-conformant if and only if: it conforms to the
canonical form (I-3); it satisfies IP-1..IP-8; its namespace and name are
declared under a Contract (RP-2); and no property of its structure encodes
runtime boundaries (IP-7). Validation failure is loud and typed (G-1).

---

## 7. Open Items (recorded, not resolved)

| Item | Status | Destination |
|---|---|---|
| **ED-30 registry-addressing boundary** — wildcards are discovery expressions, not addressability; contextual resolution fails closed mesh-wide; the ownership of the addressing/discovery split is unrecorded in the corpus | Open (corpus review T-11, G-5). This document applies the constraint implicitly via I-4 (wildcards select over identity/attributes — they never mint or substitute identity) but does not claim the boundary's ownership | Later authority / RA-FED:5 |
| **Identity retirement** — how retirement is evidenced and how retired identity remains referable | Open (G-4). I-2 IP-2 implies retired identity persists as identity; no retirement model is specified here | Later tranche |
| **Identity issuance mechanics** | Open (I-10) | Successor authority |
| **Cross-family reference semantics** — how references behave across registry families | Open (G-7) | RA-TAX:2 / RA-REL:3 |
| **Category vocabulary divergence** (three sets) | Implementation-class; RA-TAX:2 raw material (T-7) | RA-TAX:2 |

---

## 8. Acceptance Mapping

| R-6 criterion | Satisfied by |
|---|---|
| Q-4: defined independently of implementation, storage mechanism, programming language; stable across implementations | §1–§3 (no implementation reference; IP-4, IP-8) |
| WF-4: identity precedes persistence and discovery, formalised | §2 (I-1) |
| Q-3 P-1 support (identity as participation precondition) | §6 (I-11), registry-object-v1 §3 |
| Q-8 Shared Identity minimum | §3 (canonical form), §4 (layering), §5 (identity/authority/evidence/lineage rules) |
| AC-4 (identity model established) | this document in full |

---

```text
END OF ARTEFACT

registry-identity-v1.md
RA-CORE:1 deliverable D-3 — SUBMITTED for WS-2 Registry Core Submission
Next authority event: WS-2 Registry Core Submission review determination
```
