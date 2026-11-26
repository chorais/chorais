# Registry Object — v1

```text
Artefact:   registry-object-v1.md (RA-CORE:1 deliverable D-2)
Programme:  REGISTRY-ARCHITECTURE
Tranche:    RA-CORE:1 — Registry Core
Status:     SUBMITTED — pending WS-2 Registry Core Submission review determination
Date:       2026-11-25
Inputs:     Authoritative Input Set v1 (accepted AD-WS1-CORPUS-REVIEW-01).
            No new historical recovery (AD-2).
Scope note: This document defines the Registry Object — the unit of
            participation in a Registry (registry-core-v1 C-1, M-1) — and
            the minimum contract for participating in a Registry (Q-3).
            It is implementation-neutral. It defines no API, wire format,
            or storage schema (R-2; those belong to RA-API:4 and
            implementation authority to successor programmes).
```

## Provenance marking

Identical to registry-core-v1 §Provenance marking: `[RA: source]` ratified /
executed authority; `[R: RD-n / AI-n]` formalised recovered decision; `[F]`
new WS-2 formalisation requiring the Authority's WS-2 acceptance.

---

## 1. Definition of the Registry Object

### O-1 — The Registry Object (normative definition) `[F]`, composed from `[R: RD-1, RD-4, RD-6]`

```text
A Registry Object (synonymously, a Record) is the unit of
participation in a Registry. A Registry Object is a typed,
identity-bearing, governed, evidenced, lineage-connected
record — persisted as a record, from which runtime
projections may be constructed.

A Registry Object is not a runtime instance, not a storage
row, not a cache entry, and not an in-memory projection.
Projections derive from Registry Objects; they are never
Registry Objects themselves.
```

**Rationale.** Restates RD-6 (registry artefacts are persisted records from
which runtime projections are constructed; collections logical, not storage)
and RD-1 (identity precedes persistence). The projection/record distinction
is the reconciliation answer (three-role separation: the substrate owns
definitions, storage persists, the runtime hub projects — RD-6, RD-7).

### O-2 — Meaning by contract `[F]`, formalising `[R: RD-6, AI-7]`

A Registry Object possesses Meaning by declaring the Contract it satisfies
(registry-core-v1 C-1 clause 2). Behaviour of an Object is contract-driven:
consumers interpret an Object through its declared Contract, never through
its storage shape or its implementation class. An Object with no declared
Contract cannot participate in a Registry (§3 P-2).

---

## 2. Object Properties — Required / Optional / Implementation

Per the Q-2 acceptance framework (R-6) and AC-3, the three property classes
are separated explicitly. An Object's property classes are architectural;
any concrete field list is an implementation projection.

### 2.1 Required properties `[F]`, each grounded as tagged

An Object that lacks any Required property does not exist as a Registry
Object; it may be a draft, a candidate, or an implementation artifact, but it
cannot participate in a Registry.

| # | Property | Grounding |
|---|---|---|
| RP-1 | **Identity** — Registry Identity, well-formed, unique, immutable, opaque, location-independent; identity precedes persistence | `[RA: ADR-0100]`; `[R: RD-1, RD-2]`; full model in registry-identity-v1 |
| RP-2 | **Contract declaration** — the Contract the Object satisfies | `[F]` from `[R: RD-6, AI-7]`; `ContractType` pairing per `[R: RD-4]` |
| RP-3 | **Authority** — a named authority to which the Object's lifecycle is answerable | `[F]` from `[R: RD-3]`; `[RA: ADR-0093]` |
| RP-4 | **Evidence grade with provenance** — the Object's assertions are carried with an evidence grade and provenance chains | `[R: RD-4]`; `[RA: ADR-0105]`; 6-chain provenance de facto `[RA: ADR-0005 (de facto)]` |
| RP-5 | **Lineage participation** — at minimum, provenance lineage to its originating assertion(s) | `[F]` from `[R: RD-5]` |
| RP-6 | **Mutation discipline** — versioned, concurrency-safe mutation under recorded rules; history is never silently rewritten | `[R: RD-1]` (immutability), `[R: RD-4]` (governance never rewrites provenance), PSU-002 Record Identity/mutation framing |

### 2.2 Optional properties `[F]`, grounded as tagged

Optional properties may be present or absent. When present, they obey the
governance contract (registry-core-v1 C-7); their absence never constitutes
failure under G-1.

| # | Property | Grounding |
|---|---|---|
| OP-1 | **Locator(s)** — resolvable location hints; search optimisation, never identity, never ownership/authority/meaning | `[R: RD-1, RD-2]` |
| OP-2 | **Discovery metadata** — key, namespace, version, author, category filterable attributes (registry-mode filter set) | `[R: AI-23]` |
| OP-3 | **Extensions** — declared extension data (e.g. adapter/config) outside the required core | de facto ADR-0002 `adapter_config`; `[F]` classification |
| OP-4 | **Privacy gates** — visibility restrictions evaluated at access, fail-closed | implementation-observed (sutarti privacy gates), `[R: RD-11]` |
| OP-5 | **Capability advertisement** — declared capabilities of the Object for consumer selection | implementation-observed (claim envelope capabilities); `[F]` classification |
| OP-6 | **Compatibility policy** — declared compatibility semantics | de facto ADR-0006 / canonical CompatibilityPolicy; interaction open (T-8) — see §5 |

### 2.3 Implementation properties `[F]`, grounded as tagged

Implementation properties are valid projections only. They are never
normative and never architecture (registry-core-v1 C-4, C-6).

| Class examples | Source | Disposition |
|---|---|---|
| Category enum membership (8-value vs 11-family sets) | ADR-0100 evidence basis; implementation estate | RA-TAX:2 raw material |
| Storage keys, storage-engine naming | PSU-006 platform contract | Projection of logical collections |
| In-memory provenance chain mechanics | ADR-0100 evidence basis | Durability mechanism open (T-4) |
| Claim envelope field layout (registry_id / instance_id / authoritative_rank / claim_hash + signature) | implementation estate | Cross-instance participation projection — see §4 |
| Precedence ordering (stdlib→plugins→workspace→scena) | implementation estate | Consumer-side resolution mechanics |
| Conflict policy enumerations (LAST_WRITE_WINS / MERGE / REJECT) | implementation estate | Distributed-tier projection; activation out of scope (T-12) |

---

## 3. The Minimum Participation Contract

Per Q-3 acceptance: a minimum participation model implementable by multiple
systems; implementation-neutral, versionable, extensible.

### O-3 — Participation requirements `[F]`, composed from §2 and registry-core-v1

```text
A system or record participates in a Registry if and only if:

  P-1  it possesses Registry-conformant Identity
       (registry-identity-v1 §2–§3);

  P-2  it declares the Contract it satisfies;

  P-3  it names its Authority;

  P-4  it carries an evidence grade with provenance;

  P-5  it participates in lineage (at minimum provenance
       lineage);

  P-6  it is governed by the governance contract
       (registry-core-v1 C-7): loud typed failure, fail-closed
       protections, evidence-true reporting, trust at use.

P-1..P-5 are the Required properties (§2.1). P-6 binds the
hosting implementation as much as the record.
```

**Implementation-neutral.** P-1..P-6 reference no language, runtime, storage
mechanism, wire format, or product. Each is realisable in any system that can
hold typed records.

**Versionable.** The participation contract itself is versioned: this
document is `registry-object-v1`; later versions supersede by lineage
(relationship verbs), never by silent mutation `[F]` from `[R: RD-5]`. An
Object records which contract version it participates under as part of RP-2
`[F]`.

**Extensible.** Extensibility is by declared Optional properties (§2.2) and
by new Object classes under new Contracts — not by mutating Required
properties `[F]`. Consumers that do not understand an extension ignore it
without failure; consumers that require an extension fail loudly in its
absence (G-1) `[F]` from `[R: RD-11]`.

### O-4 — What participation does not require `[F]`

Participation does **not** require: registration by a central allocator
(`[R: RD-1]` — central allocation prohibited); presence of a locator (OP-1 is
optional); successful resolution at any particular moment (resolution is an
availability discipline — registry-core-v1 G-3); membership of any particular
family or category vocabulary (taxonomy belongs to RA-TAX:2; category
vocabularies are Implementation-class — §2.3); federation participation
(RA-FED:5 authority).

---

## 4. Reconciliation of the Corpus Object Shapes

The corpus carries three candidate object shapes (corpus review G-2). This
section reconciles them; the reconciliation is `[F]` per AD-3 (formal
specification is WS-2 responsibility).

| Corpus shape | Grade | Relationship to O-1 |
|---|---|---|
| `RegistryEntry` schema (id, category, namespace, version, 7-pillar metadata, provenance chains, security, adapter_config, timestamps) | Proposed-but-authoritative (ADR-0002, de facto) | An **implementation projection** of the Registry Object for the reference estate. Its 7 pillars and provenance chains realise RP-2..RP-6; its id/namespace/version realise RP-1. Nothing in the projection is elevated to architecture by this document. |
| Sutarti claim envelope (registry_id, version, instance_id, authoritative_rank, capabilities, privacy, metadata; claim_hash + signature) | Implementation observation | A **cross-instance participation projection**: how an Object from one implementation presents itself to another estate. Realises RP-1..RP-5 plus OP-4/OP-5. Its field layout is Implementation-class (§2.3). |
| PSU generic record (generic records + canonical operations + contract-driven behaviour; `{ContractType, RecordId}` identity-bearing references) | Advisory | The **conceptual base** from which O-1/O-2 are formalised. The identity-only reference pair is carried into the reference model (§5). |

**Rule.** Where the three shapes agree, the agreement is architecture
(identity, contract, authority/evidence fields, provenance, immutability).
Where they diverge (category vocabularies, compatibility semantics, claim
internals), the divergence is Implementation-class and is resolved — if
architecturally necessary — by later tranches (T-7, T-8).

---

## 5. The Reference Model

### O-5 — References between Objects `[F]`, formalising `[R: RD-2, RD-4]`

```text
References between Registry Objects are identity-bearing
and carry only: {ContractType, RecordId}.

A Reference does not carry meaning, ownership, authority,
or resolution state. Resolution of a Reference is a separate
concern, performed by a resolution substrate at use time.

Reference classes are distinct — identity references,
locator references, registry references, and discovery
expressions are different classes and are not interchangeable.
```

**Rationale.** Restates RD-4 (references carry `{ContractType, RecordId}`
identity-only; four reference classes distinct) and RD-2 (locator never
defines ownership/authority/meaning). The full Address → Reference → Record
chain is specified in registry-identity-v1 §4.

### O-6 — Object equality and succession `[F]`, from `[R: RD-1, RD-5]`

Two Objects with different Identity are different Objects, regardless of
content similarity. A new version is a new Object whose relationship to its
predecessor is a lineage verb (e.g. supersedes) — never a mutation of the
predecessor `[RA: ADR-0100 (version part of identity)]`, `[R: RD-1]`.
Succession is therefore visible, evidenced, and non-destructive.

---

## 6. Durability Requirement (open mechanism)

```text
Requirement [F] from [R: RD-4, RA: ADR-0105]:

  Every Required property of a Registry Object survives
  every permitted operation of its hosting implementation.
  Provenance in particular is never rewritten, truncated,
  or discarded by any consumer, projection, or governance
  outcome.

Mechanism (open): the corpus does not reconcile
immutable-per-entry provenance with in-memory projection
chains (corpus review T-4). The requirement above is
normative; the durability mechanism is an implementation
and later-tranche concern and is deliberately unspecified
here.
```

---

## 7. Boundary Statement

This document defines the conceptual object model and participation
contract. It does **not** define: wire or interface contracts (RA-API:4);
family, type, or allocation rules (RA-TAX:2 — CC-6); cross-record
relationship semantics beyond lineage participation (RA-REL:3); federation
or convergence behaviour (RA-FED:5); any storage schema, serialisation, or
code (successor programmes). Any appearance of such content in corpus
sources is treated per §2.3 and §4.

---

```text
END OF ARTEFACT

registry-object-v1.md
RA-CORE:1 deliverable D-2 — SUBMITTED for WS-2 Registry Core Submission
Next authority event: WS-2 Registry Core Submission review determination
```
