# Registry Core — v1

```text
Artefact:   registry-core-v1.md (RA-CORE:1 deliverable D-1)
Programme:  REGISTRY-ARCHITECTURE
Tranche:    RA-CORE:1 — Registry Core
Status:     SUBMITTED — pending WS-2 Registry Core Submission review determination
Date:       2026-11-25
Inputs:     Authoritative Input Set v1 (registry-architecture-corpus-review-v1.md,
            accepted by AD-WS1-CORPUS-REVIEW-01). No new historical recovery
            was performed (AD-2 — Recover Once, Reuse Many Times).
Scope note: This document specifies THE REGISTRY, not A Registry (charter §2).
            It is implementation-neutral: it references no language, runtime,
            storage engine, or product. Per R-2 it defines no APIs (RA-API:4),
            no federation model (RA-FED:5), and no taxonomy (RA-TAX:2).
```

## Provenance marking

Every normative clause carries a provenance tag:

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority (ADR-0093/0097/0100/0105/0142, ACA-10). Binding already. |
| `[R: RD-n / AI-n]` | Formalises a recovered decision accepted by AD-WS1-CORPUS-REVIEW-01 AD-3. Valid input; formal form requires this submission's acceptance. |
| `[F]` | New formalisation authored by WS-2 — not present as a decision in the input set. Requires explicit Authority acceptance at the WS-2 review determination; acceptance of the document as a whole constitutes that acceptance unless the Authority excepts individual clauses. |

---

## 1. Definition of the Registry

### C-1 — The Registry (normative definition) `[F]`, composed from `[R: RD-6, RD-7, RD-8, RD-9]`

```text
A Registry is a governed logical surface of Records, in which:

  1. every Record possesses Identity that is independent of
     location, storage, language, and runtime;

  2. every Record possesses Meaning by declaring the Contract
     it satisfies;

  3. every Record possesses Authority — a named authority to
     which its lifecycle is answerable;

  4. every Record possesses Evidence — an evidence grade with
     provenance, from which trust is derived and never asserted;

  5. every Record participates in Lineage — explicit
     relationships to other Records, including at minimum its
     provenance lineage;

  6. Records are persisted as records from which runtime
     projections are constructed; collections are logical,
     not storage;

  7. the surface is governed by a governance contract of loud
     typed failure, fail-closed protection disciplines, and
     no fabricated state.

A Registry is not a storage system, not a registry-of-registries,
not a discovery surface, not a registration host, not a
governance decision-maker, and not a federation fabric.
```

**Rationale.** Clause 7's exclusions restate ratified doctrine: the resolution
substrate is none of the four "not" roles (ADR-0097); registry artefacts are
governed but are not themselves governance decisions (PSU-005 via RD-3); the
fabric routes and does not decide (ADR-0142). Clauses 1–5 restate the five
candidate core concepts elevated by WF-5 and formally classified in §4.
Clause 6 is RD-6 (persisted records + runtime projections; logical not
storage collections).

### C-2 — Definition-ownership, not custody `[F]`, resolving T-2 from `[R: RD-6, RD-7]`

Where records or the estate are said to be "owned", ownership means
**definition-ownership**: the authority that defines what a Record class
means, what satisfies its Contract, and what its lifecycle rules are.
Ownership does not mean custody of storage, and does not mean execution of
governance. The distinction matters because the corpus used "owns" in both
senses (corpus review T-2); this specification fixes the architectural sense.

### C-3 — The term "Registry" is reserved `[F]`, resolving T-3 from `[R: RD-11, AI-19]`

```text
The term "Registry" is reserved for the authoritative
runtime estate defined by C-1.

A descriptive, derived collection of programme or governance
records is a "Register". A Register is descriptive state
about other records; it never supersedes the state it
describes; it is refreshed by explicit recorded acts, never
self-applied.
```

**Rationale.** The corpus carries two senses of "registry": the authoritative
runtime estate and the descriptive governance programme register ("The
registry is descriptive"; consult-then-refresh proposed, never self-applied —
REG-2026-11-R1, AI-19). Conflating them corrupts both the authority model and
the truthfulness model. This clause fixes the vocabulary; RA-TAX:2 owns any
further taxonomy of registers.

### C-4 — The Registry is independent of its implementations `[RA: RA-P1, RA-P4; R: RD-7]`

The Registry defined by C-1 exists independently of any implementation.
RegistryHub is the reference implementation of a **resolution substrate** —
a behavioural contract over surface, resolution, and access — and is not the
specification (RA-P1). The logical registry surface outranks any single
implementation (RA-P4). Nothing in C-1 is derivable from the reference
implementation's organisation; where the implementation and this definition
diverge, this definition governs and the divergence is an implementation
fact, not an architecture fact.

---

## 2. What the Registry Is Not

| Exclusion | Basis |
|---|---|
| Not a storage system | ACX-1; RD-6 (records + projections; collections logical) |
| Not a registry-of-registries | ADR-0097 (Ratified) |
| Not a discovery surface | ADR-0097 (Ratified); discovery is a distinct fail-closed mode (AI-23) |
| Not a registration host | ADR-0097 (Ratified) — no register/unregister semantics at the substrate |
| Not a governance decision-maker | RD-3 — the estate stores governance records; evaluation is a service; artefacts are governed, not governance |
| Not a federation fabric | ADR-0142 (Ratified) — fabric routes, does not decide; Registry federation preserves ownership and meaning |
| Not a trust authority | ADR-0105 (Ratified) — trust consumes evidence, never creates it |
| Not an authority aggregator | RD-8 — absorption-federates-meaning is rejected; meaning and authority stay local |

## 3. The Minimum Registry Architecture

### C-5 — Minimum model `[F]`, composed from `[R: RD-1..RD-11]` and commission §7

The minimum architecture of a Registry comprises exactly these concepts:

```text
  M-1  Record            the unit of participation (registry-object-v1)
  M-2  Identity          the identity model (registry-identity-v1)
  M-3  Authority         the authority model (§4.1)
  M-4  Evidence          the evidence model (§4.2)
  M-5  Lineage           the lineage model (§4.3)
  M-6  Governance
       Contract          the behavioural contract (§5)
```

Any system realising M-1..M-6 hosts a Registry as defined by C-1, regardless
of language, runtime, or storage. Concepts beyond the minimum — families,
taxonomy, cross-record relationship semantics, API contracts, federation, and
convergence — are required for fuller participation in a logical registry
surface and are specified by subsequent tranches (RA-TAX:2, RA-REL:3,
RA-API:4, RA-FED:5). Their absence does not make a system non-Registry; their
violation does.

### C-6 — Essential, Optional, and Implementation concepts `[F]`, executing commission §7 / AC-6

| Class | Concepts | Disposition |
|---|---|---|
| **Essential (architectural)** | M-1..M-6; definition-ownership (C-2); the Registry/Register distinction (C-3); identity-before-persistence (registry-identity-v1 §2) | Normative for all implementations |
| **Optional (architectural)** | Privacy gates; capability advertisement; compatibility policy; additional identity categories beyond Registry Identity; locator optimisation structures | May be realised; when realised, must obey M-6 |
| **Implementation (accidental or mechanics)** | Category enum sets and their cardinalities; storage keys; in-memory provenance chains; claim envelope field layout; precedence ordering; conflict policy enumerations; hub component structure | Never normative; valid only as projections of Essential concepts; divergence from this document is an implementation fact (C-4) |

The reference implementation's three divergent category vocabularies
(corpus review T-7) are Implementation-class by this table: they are raw
material for RA-TAX:2, not architecture.

---

## 4. Core Concept Classifications

Per WF-5 (AD-WS1-CORPUS-REVIEW-01 §2), the formal classification reserved for
this specification is made here. Identity is classified in
registry-identity-v1; the remaining three are classified here.

### 4.1 Authority — CORE architectural concept

```text
Authority is a CORE architectural concept of the Registry.
```

**Formal role.** Every Record names an Authority (C-1 clause 3). Authority is
a first-class record class — a thing the estate records — and evaluation of
authority is a service performed over records, not a property of the
substrate `[R: RD-3]`. Registry authority is singular per surface: exactly
one owner per authority concern `[RA: ADR-0093]`. Authority is never
transferred by transport: the fabric routes and does not decide; there is no
authority federation; trust is evaluated at use and never cached `[RA:
ADR-0142]`. Absorption of meaning is not acquisition of authority — the
"Registry-Becoming-Authority" pattern is rejected `[R: RD-8]`.

**Why core, not derived.** Remove Authority and Records have no lifecycle
answerability, no singular ownership, and no basis for the fail-closed
protection disciplines; the estate degenerates into unowned storage. The
corpus decides authority's architectural role repeatedly and consistently
(RD-3), across ratified sources.

### 4.2 Evidence — CORE architectural concept

```text
Evidence is a CORE architectural concept of the Registry.
```

**Formal role.** Every Record carries an evidence grade with provenance
(C-1 clause 4) `[R: RD-4]`. Trust is derived from evidence and never created
by consumers: trust consumes evidence, and governance outcomes never rewrite
provenance `[RA: ADR-0105]`. Convergence and reported state must align with
actual evidence; absence of evidence is reported as absence, never as a
fabricated value `[R: RD-11, AI-18]`.

**Why core, not derived.** Evidence is the epistemic basis of every other
core concept: authority acts are evidenced, lineage is evidenced, and
identity claims are evidenced. A derived treatment would permit unevidenced
authority and unevidenced lineage — both prohibited by ratified doctrine.

**Open item carried.** Provenance durability (immutable-per-entry vs
in-memory projection chains — corpus review T-4) is unresolved in the corpus
and is not resolved by this document. The object specification (§5 of
registry-object-v1) states the requirement; the durability mechanism is a
specified-in-implementation concern pending later tranche or ADR treatment.

### 4.3 Lineage — CORE architectural concept

```text
Lineage is a CORE architectural concept of the Registry.
```

**Formal role.** Lineage is expressed through explicit relationships —
directed, named relationship verbs (e.g. supersedes, derived_from) — and not
through lifecycle mechanisms `[R: RD-5]`. Contradictions and supersessions
are relationships, never deletion events `[R: RD-5]`. Lineage is the
mechanism by which identity persists across implementation and estate
boundaries: successors inherit identity through lineage; identity is never
rewritten retroactively `[R: RD-5]`. Lineage is itself evidenced: a lineage
relationship is a Record-level assertion subject to C-1 clause 4.

**Why core, not derived.** Lineage is load-bearing for three ratified
positions simultaneously: provenance integrity (evidence), identity
continuity across implementations (Q-7 acceptance: "support future
cross-implementation participation"), and non-destructive evolution
(contradictions are relationships). A lifecycle-mechanism treatment would
make deletion a governance act and destroy identity continuity.

---

## 5. The Governance Contract

### C-7 — Behavioural contract of every Registry `[F]`, formalising `[R: RD-11, AI-14..AI-18]` and `[RA: ACA-10]`

Every Registry, and every implementation hosting one, obeys:

```text
  G-1  Loud typed failure. Failure to resolve, validate, or
       admit is reported as a typed, explicit failure. Registry
       output is never fabricated, defaulted into existence, or
       silently degraded.

  G-2  Fail-closed protection disciplines. Discovery, visibility,
       governance, and access are protection disciplines and fail
       closed: uncertainty never grants access, widens visibility,
       or constitutes discovery success.

  G-3  Availability may degrade. Resolution is an availability
       discipline and MAY degrade according to policy; degraded
       outcomes carry identifying metadata and never relax any
       fail-closed discipline (complementary planes, not
       contradiction).

  G-4  Evidence-true reporting. Reported state aligns with actual
       evidence. Absence of evidence is reported as absence
       (e.g. an unreported convergence state), never as a
       fabricated value.

  G-5  Trust at use. Trust and visibility are evaluated at the
       point of access or use and are never cached as
       authorisation state.

  G-6  Registers never govern. A Register (C-3) never supersedes
       the state it describes; registry consultation followed by
       refresh is a proposed, recorded act, never self-applied.
```

G-1..G-3 restate ratified/executed doctrine (ADR-0097 loud failure posture;
ACA-10 D-1..D-6; ADR-0105; implementation-observed truthfulness constraints
EXECUTED in DEMO-ALIGNMENT). G-4..G-6 formalise recovered decisions AI-18,
RD-11, and AI-19.

---

## 6. Relationship to the Logical Registry Surface

The governing design objective of the programme (determination §5, as
amended) is:

```text
One Registry Model

Many Implementations

One Logical Registry Surface

Composed of Many Implementations

Across Many Nodes
```

This document establishes the part of that objective belonging to RA-CORE:1:

- **C-1** defines the one Registry Model, independent of implementations.
- **C-4** makes implementations projections, not definitions, of the model.
- **C-5** fixes the minimum an implementation must realise to host a Registry.
- **registry-identity-v1** fixes Shared Identity — the first of the four
  shared minima (Shared Identity, Shared Meaning, Shared Authority, Shared
  Discovery) recovered for Q-8.

The remaining shared minima are completed across the programme: Shared
Meaning by RA-TAX:2 (families, types, allocation rules — CC-6) and RA-REL:3;
Shared Authority and Shared Discovery by RA-API:4 and RA-FED:5 under
ratified constraints (ADR-0142: federation preserves ownership and meaning;
fabric routes, does not decide). This document defines none of those
mechanisms (R-2).

**T-12 boundary (per AD-WS1-CORPUS-REVIEW-01 §6).** REGISTRY-ARCHITECTURE
may define *what a distributed registry is* (definition, participation
model, federation concepts, surface concepts, architectural requirements).
It may not determine *whether a distributed runtime should be activated* —
that authority remains with FCQR and successor authorities.

---

## 7. Success Condition Statement

The Authority can answer **"What is the Registry?"** from §1 alone, without
reference to Python, Go, Lattice, RegistryHub implementation details, or any
product — as a stable conceptual architecture on which the remaining
tranches build (commission §12, AC-2, AC-6).

---

## 8. Open Items Inherited

The following input-set records remain open and are carried, not resolved:

| Item | Destination |
|---|---|
| Provenance durability mechanism (T-4) | Later tranche / ADR treatment; object spec states the requirement only |
| Compatibility model interaction (T-8, G-11) | RA-TAX:2 / RA-API:4 |
| Resolution state set reconciliation (T-9, G-12) | RA-FED:5 under ACA-10 constraints |
| Register/Registry naming beyond C-3 (T-10) | RA-TAX:2 |
| ED-30 addressability boundary ownership (T-11, G-5) | registry-identity-v1 §7 records it; resolution by later authority |
| Category vocabulary divergence (T-7) | RA-TAX:2 raw material |
| Convergence sense-fixing (T-14) | RA-FED:5 |
| ADR status drift (T-1) and reconciliation gap (G-13) | ROUTED — FCQR / GOV-DEBT-1 (AD-WS1-CORPUS-REVIEW-01 §§7–8); this programme may observe, reference, and classify only |

---

```text
END OF ARTEFACT

registry-core-v1.md
RA-CORE:1 deliverable D-1 — SUBMITTED for WS-2 Registry Core Submission
Next authority event: WS-2 Registry Core Submission review determination
```
