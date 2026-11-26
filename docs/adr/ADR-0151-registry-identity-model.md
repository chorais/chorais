# ADR-0151: Registry Identity Model

**Status:** Accepted — AD-ADR-ID-01-SUBMISSION-01 (2026-11-25; AC-ID-1..8 all SATISFIED; determinations D-1..D-8 adopted; Identity Model ESTABLISHED)
**Date:** 2026-11-25
**Category:** Registry Architecture — Identity
**Depends On:** ADR-0100 Architectural Identity Model · ADR-0096 Deterministic Selection & Identity Freeze · ADR-0097 RegistryHub Architectural Role · ADR-0002 Canonical Registry Contract
**Blocks:** None
**Supersedes:** None (ratifies adopted identity doctrine in ADR form; decides the open stability axes — KQ-05, RIA-10, issuance posture, retirement posture — without amending settled doctrine)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-ID-01-COMMISSION-01 (Authority: Tech Lead)
**Ratification:** AD-ADR-ID-01-SUBMISSION-01 — Authority Determination "Registry Identity Model Submission Review" (Tech Lead, 2026-11-25): disposition ACCEPTED; promoted from candidate CAND-0151. ID-OBS-01 (Classified Identity Rendering — canonical registry-reference rendering question) routed by the same determination to ADR-ADDR-01; no identity doctrine changed.

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-ID-01-COMMISSION-01 (Authority: Tech Lead)
- Source Refs:
  - Context Package: `.fugue/work/adr-candidates/CAND-0151-registry-identity-model-discovery-package.md` (D-ID-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0151-registry-identity-model-analysis-package.md` (D-ID-2)
  - Adopted doctrine: registry-identity-v1 (`.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/registry-identity-v1.md`); ADR-0100 Architectural Identity Model; ADR-0096 Deterministic Selection & Identity Freeze; ADR-0097 RegistryHub Architectural Role; ADR-0002 Canonical Registry Contract
  - Federation doctrine: FED-1, FED-2, FED-4, DIS-5, DIS-8, CON-2, TR-2, TR-LAYER-1 (RA-FED:5 closure, AD-RA-FED-5-CLOSURE-01)
  - Routed residuals: ED-30 KQ-05, RIA-10 (retired by AD-PRR-01-01 §5 into Identity ADR scope); ADR Catalogue D-ADR-1 (`.fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/adr-catalogue-01.md`)
  - Disposition: AD-ADR-ID-01-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-ID-01-SUBMISSION-01.md`)
- Disposition Authority: external

---

## Status

Accepted (Ratified) — AD-ADR-ID-01-SUBMISSION-01, 2026-11-25.

This ADR was produced by the commissioned sequence
Discover → Analyse → Draft (ADR-ID-01-COMMISSION-01 §10),
submitted as D-ID-1/D-ID-2/D-ID-3, reviewed and ACCEPTED by
AD-ADR-ID-01-SUBMISSION-01. All eight acceptance criteria
(AC-ID-1..AC-ID-8) were determined SATISFIED; candidate
determinations D-1..D-8 were adopted. The conformance
divergence recorded in the Context Package was determined by
the Authority NOT to be an identity divergence (it concerns
addressability, locatability and reference rendering, not
identity semantics); the rendering question is routed as
ID-OBS-01 to ADR-ADDR-01. No identity doctrine is changed by
the disposition.

---

## Context

Registry identity doctrine is already ratified. The canonical grammar
`namespace/name@version` was adopted with eight identity properties
(IP-1..IP-8: globally unique, immutable, opaque, location-independent,
locally generatable, centrally unallocated, runtime-silent, stable
across implementations), with version constituting part of identity
(a new version is a new identity), and with namespaces acting as
identity-scoping — not ownership domains — conferring no authority.
ADR-0100 ratified identity as a first-class architectural domain with
ten categories, of which Registry Identity is Category 1, its authority
residing in the registration and contract layer and never in the
registry hub (which is an identity access host and carrier, not an
authority). ADR-0100 also ratified that identity categories are
extensible, that no unified identity correlation surface is required,
that identity freeze is an architectural pattern, and that identity
confers no authority.

What the adopted doctrine did not decide is a set of stability axes
that surface when identity meets reorganisation, reference churn,
issuance, retirement, ownership and federation — questions carried as
ED-30 residuals (KQ-05 identity stability under reorganisation; RIA-10
reference churn) and routed into this ADR's scope by the programme
reconciliation ruling.

Meanwhile, a reference implementation (Chorais RegistryHub, Python)
exists and exercises identity in production discipline: it computes a
deterministic canonical entry identity at registration
(`chorais/core_identity.py` L89-91 — `category:name@version` via
`canonical_entry_identity`), commits a sha256 identity-contract hash
into entry metadata (L122-138, schema `x13.core.identity.v1`;
`chorais/registry/base_registry.py` L233-270), fails loudly and typed
on declared-vs-expected identity-hash mismatch (base_registry.py
L551-566), blocks namespace impersonation (L515-529) and protected-core
version gazumping, defaults unversioned declarations to version `1.0`
(core_identity.py L94-100) and un-namespaced registrations to namespace
`workspace` (base_registry.py L212-229), and restricts RegistryEntry
namespace to a closed vocabulary {stdlib, plugins, workspace, scena}
(`chorais/registry_entry_boundary_adapter.py` L64-68). Its canonical
identity string renders `category:name@version` — the namespace rides
in the identity contract payload (and therefore inside the committed
hash) rather than in the canonical string — a rendering divergence
from the doctrinal grammar recorded honestly in the Context Package.

The commissioned questions this ADR must answer:

- IQ-1: What elements comprise identity?
- IQ-2: How does identity relate to Domain, Authority, Ownership?
- IQ-3: When is identity preserved; when replaced?
- IQ-4: How do references behave across identity-preserving and
  identity-changing events?
- IQ-5: How does identity behave across visibility, discovery and
  resolution boundaries?
- IQ-6: Can identity survive Python, Go, other languages and different
  storage models?

Constraints binding this ADR: it defines no storage layout, no
transport protocol and no encoding; it authorises no implementation;
it reopens no settled doctrine; and it remains consistent with the
adopted federation doctrine (authority boundary = federation boundary;
equivalent understanding over replica equality; layered trust).

---

## Problem Statement

The identity grammar is ratified but the stability policy around it is
not. Without a decided policy, every implementation and every
downstream decision (addressability, resolution, trust, families,
mesh) must re-derive its own answer to: what happens to identity and
to references when families rename, ownership migrates, hierarchies
reorganise, registries evolve, and sub-lattices restructure; whether
ownership may be encoded into identity; whether anyone owes reference
repair when an identity changes; whether identity issuance needs a
mechanism; whether retirement destroys identity; and how identity
behaves when declarations cross authority boundaries. In addition,
the reference implementation's rendering divergence from the ratified
grammar needs an explicit conformance posture, lest silence be read
as either hidden doctrine change or tolerated drift.

---

## Decision Drivers

1. **Settled anchors bind.** Version-is-identity, namespace-not-ownership,
   lineage-continuity-not-rewrite, centrally-unallocated identity
   (IP-5/IP-6), location-independence (IP-4), immutability (IP-2) and
   loud-typed-failure validation (I-11/G-1) are each ratified; a
   decision that contradicts any of them is invalid regardless of its
   local convenience.
2. **The grammar cannot be reopened.** The canonical form
   `namespace/name@version` is adopted architecture; this ADR's
   authority extends to the open axes around it, not to it.
3. **Federation doctrine constrains identity behaviour.** Authority
   does not cross the federation boundary (FED-4); visibility may
   federate without authority transfer (DIS-5); convergence is
   equivalent understanding, not replica equality (CON-2); trust is
   layered, with authority trust evaluated from provenance and use
   trust decided locally (TR-LAYER-1).
4. **Cross-language neutrality is mandatory.** Identity must be
   conformed-to semantically, with any encoding, storage, runtime or
   language (IP-8; CL-1..CL-11 conformance pattern).
5. **Honesty about the reference implementation.** A conformance
   review that omitted observed divergence would be dishonest; a
   conformance review that adopted implementation detail as doctrine
   would be worse.

Evidence classification: doctrinal claims are E-3 (referenced adopted
architecture); code observations are E-1 (observed, with locators in
the Context Package); implementation-behaviour predictions are E-4
(experienced, justified inline); future-mechanism notes are E-6
(speculative, recorded as constraints or opportunities only).

---

## Options Considered

Eight decision axes were analysed (Analysis Package §3-§10). The
credible options per axis:

**AX-1 — Identity components and canonical-string reading.**
(A) Ratify doctrine unchanged; record the implementation's
`category:name@version` rendering as a conformance observation routed
to alignment work. (B) Amend the grammar to the implementation's
rendering. (C) Define identity as the implementation's full
identity-contract payload.

**AX-2 — Ownership-in-identity (KQ-05).**
(A) Ownership participates by reference only; identity never encodes
ownership. (B) Ownership encoded in the identity tuple. (C) Hybrid:
ownership-shaped namespaces where declared.

**AX-3 — Stability policy per reorganisation class (RIA-10).**
(A) Declared-tuple principle: identity is bound to
`{namespace, name, version}`; reorganisation that leaves the tuple
intact preserves identity; tuple change constitutes new identity.
(B) Blanket preservation under any change. (C) Blanket reconstitution
on any change.

**AX-4 — Reference churn obligations (RIA-10).**
(A) Detection-only: stale/dangling references fail loudly and typed at
use. (B) Mandatory proactive reference repair by identity-change
producers. (C) Detection-only plus a mandatory lineage bridge: every
identity-changing event records `supersedes` / `derived_from` to its
successor.

**AX-5 — Issuance posture.**
(A) Reaffirm issuance out of scope, with a binding constraint that any
future issuance mechanics preserve IP-5/IP-6 and enter by separate
authority act; implementation defaults recorded as conformance
observations. (B) Define reservation mechanics now. (C) Say nothing.

**AX-6 — Retirement posture.**
(A) Adopt one principle: retirement is not an identity event; retired
identity persists; retirement alters availability and exercise
conditions only; lifecycle mechanics remain future work. (B) Route
entirely as a future concern. (C) Define a full retirement lifecycle.

**AX-7 — Federation behaviour of identity (IQ-5).**
(A) Restate the adopted federation doctrine as identity-specific
consequences: identity is declared by its Authority Domain and never
transfers; visibility, candidates and provenance cross boundaries;
equivalent understanding includes equivalent identity reading.
(B) Define federated identity minting or identity-transfer.

**AX-8 — Cross-language and storage neutrality (IQ-6).**
(A) Identity is defined semantically; no encoding is normative.
(B) Define a canonical encoding.

---

## Decision

Eight decisions are adopted. Each states the decision, its traceable
reasoning chain, and what it does not do.

### D-1 — Identity Definition (IQ-1; AX-1)

Registry identity comprises exactly the declared tuple:

```text
{namespace, name, version}
```

rendered canonically as:

```text
namespace/name@version
```

Version is part of identity: a new version is a new identity. The
canonical rendering above is the ratified grammar, adopted unchanged
(D-1 adopts AX-1-A). The reference implementation's rendering
(`category:name@version`, with namespace carried inside the
identity-contract payload and hash — E-1, locators in Context
Package §8) is recorded as a **conformance observation**, not an
amendment: concept identity is unchanged; string rendering differs.
Alignment of the rendering is routed to implementation alignment work
and is not authorised by this ADR.

*Reasoning chain:* the grammar is settled (E-3, registry-identity-v1
§I-3; ADR-0100 Category 1) → this ADR cannot reopen it → the observed
divergence is rendering, not concept (E-1 vs E-3) → ratify unchanged,
record the divergence, route alignment.

### D-2 — Ownership By Reference Only (IQ-2; AX-2)

Ownership never enters identity. Identity relates to Domain, Authority
and Ownership as follows: identity is *declared within* a Domain's
authority; identity *confers no authority* (adopted doctrine, E-3);
ownership is expressed through Domain ownership, lineage and
provenance — all of which name ownership outside the identity tuple.
Ownership participates in identity **by reference only** (D-2 adopts
AX-2-A). This directly answers ED-30 KQ-05: ownership may participate
in identity without coupling identity to topology, and the answer is
"by reference, never by encoding".

*Reasoning chain:* namespaces are identity-scoping, not ownership
domains (E-3) → identity confers no authority (E-3) → encoding
ownership would make every ownership migration an identity-changing
event — the exact instability RIA-10 registers (E-3) → ownership
travels by reference; identity stays stable.

### D-3 — Declared-Tuple Stability Principle (IQ-3; AX-3)

Identity is bound to the declaration, not to its surroundings
(D-3 adopts AX-3-A). The general rule:

```text
An event preserves identity if and
only if it leaves the declared tuple
{namespace, name, version} intact.
```

The RIA-10 reorganisation classes are decided by that rule
(illustrative application, not an exhaustive list):

```text
Identity-preserving:
  Family renaming
  Ownership migration
  Hierarchy reorganisation
  Sub-lattice reorganisation
  Registry evolution leaving the
    tuple intact
  — succession, where meaningful,
    is recorded by lineage
    (supersedes / derived_from)

Identity-constituting:
  Namespace change
  Name change
  Version change
  — a new identity exists; the old
    identity persists (IP-2) and is
    not destroyed or rewritten
```

The principle is normative; the class list is illustrative. Events
outside the list are decided by the principle, not by analogy to the
list (this ADR anticipates unenumerated event classes, consistent
with ADR-0100's extensible-categories amendment).

*Reasoning chain:* version-is-identity (E-3) → identity tracks the
declaration → topology events do not touch the tuple → preservation
under reorganisation is the doctrine-consistent reading; tuple changes
are precisely the identity-constituting events the grammar already
defines. Blanket preservation would break version-is-identity; blanket
reconstitution would break lineage continuity and location-independence
(E-3).

### D-4 — Reference Churn: Loud Failure Plus Lineage Bridge (IQ-4; AX-4)

Reference structure remains `{ContractType, RecordId}` as adopted
(RL-M); this ADR changes no reference format. The churn policy
(D-4 adopts AX-4-C):

1. **Detection is the failure semantics.** A stale or dangling
   reference fails loudly and typed at use time, consistent with the
   adopted validation posture (I-11/G-1) and the fail-closed failure
   doctrine (OC-01B).
2. **Lineage bridge is the succession semantics.** Every
   identity-constituting event (per D-3) must record lineage —
   `supersedes` and/or `derived_from` — from the predecessor identity
   to the successor, making succession resolvable at use time without
   any participant holding a reference inventory.
3. **No proactive reference-repair obligation exists anywhere in the
   architecture.** No participant is required to enumerate, locate or
   update inbound references.

*Reasoning chain:* IP-5/IP-6 (locally generatable, centrally
unallocated, E-3) mean no participant holds — or may hold — a global
reference inventory → proactive repair (AX-4-B) is architecturally
impossible, not merely expensive (E-4, justified: an obligation with
no enforcing inventory is unenforceable without abandoning IP-6) →
fail-closed detection is the coherent failure semantics (I-11, OC-01B,
E-3) → lineage continuity is already ratified (E-3) → making its
recording mandatory at identity-changing events supplies the bridge
with zero new mechanism.

*Implementation impact (flagged, not authorised):* the mandatory
lineage-recording rule is an obligation implementations must be able
to satisfy and validate; RegistryHub and Lattice alignment activities
should assess current lineage surfaces against it. Enforcement
mechanics remain implementation concerns.

### D-5 — Issuance Posture (AX-5)

Identity exists by declaration; no issuer is architecturally required
(IP-5/IP-6 stand without an issuer). Issuance, reservation and
allocation mechanics remain out of scope of this ADR and of the
architecture (D-5 adopts AX-5-A). Any future issuance mechanics are
bound by this constraint: they must preserve IP-5 (locally
generatable) and IP-6 (centrally unallocated), and they enter the
architecture only by a separate authority act.

The reference implementation's defaults — version `1.0` for
unversioned declarations, namespace `workspace` for un-namespaced
registrations (E-1) — are **conformance observations** recorded in the
Context Package: they are implementation-adjacent issuance behaviour,
not ratified architecture, and are routed to alignment review.

*Reasoning chain:* issuance out of scope is settled posture (E-3) →
defining mechanics now would exceed this ADR's authority into
implementation design → omitting the question entirely would leave a
catalogued open question unanswered → posture-level closure with a
binding constraint on successors is the correct level of ambition.

### D-6 — Retirement Is Not An Identity Event (AX-6)

Retirement does not destroy, alter or rewrite identity. A retired
declaration's identity persists (IP-2: immutability is unconditional).
Retirement operates on availability and exercise conditions — whether
a declaration may be discovered, resolved or invoked — and never on
the identity itself. This is consistent with the layered trust model
(use-time exercise decisions are contextual, TR-LAYER-1) and with the
convergence outcome model in which availability is a
non-authoritative condition. Retirement lifecycle mechanics (states,
transitions, evidence requirements) remain future work under separate
authority; this ADR fixes only the principle that such mechanics may
not act on identity (D-6 adopts AX-6-A). If a future authority ever
needs retirement to have identity effects, that is an explicit
amendment of this ADR — recorded here as the amendment path, not an
absolute.

*Reasoning chain:* IP-2 (E-3) → identity cannot be destroyed → the
only coherent architectural reading is that retirement operates on
availability/exercise layers (TR-LAYER-1, E-3) → adopt the principle,
defer the mechanics.

### D-7 — Identity Does Not Cross Federation Boundaries (IQ-5; AX-7)

Identity is declared by its Authority Domain and never transfers
across a federation boundary. The adopted chain applies unchanged,
with identity-specific consequences:

```text
Advertise → Visible:
  an advertisement exposes a declaration;
  it does not transfer identity authority

Discover:
  discovery returns candidates —
  identity references, not authority

Resolve:
  resolution consults the declaring
  authority and returns authoritative
  declared state, bound to the
  unaltered identity

Verify Provenance → Authority Trust:
  provenance names the identity's
  origin; identity must therefore be
  stable for provenance to be
  meaningful
```

Visibility may federate while authority remains local (adopted
doctrine, E-3); identity behaves exactly as authority does — it stays
home, and its *reading* is what must be equivalent across estates.
Equivalent understanding (CON-2) includes equivalent identity reading:
participating domains must interpret an identity identically, even
where trust decisions differ (D-7 adopts AX-7-A).

*Reasoning chain:* authority boundary = federation boundary (FED-4,
E-3) → identity authority, residing in the declaring domain, cannot
cross → DIS-5/DIS-8 already define what does cross (visibility,
candidates, authoritative readings) → provenance (TR-2) requires a
stable identity object to be about anything → restatement as
identity-specific consequences, no new mechanism.

### D-8 — Semantic Conformance, Never Syntactic (IQ-6; AX-8)

Identity is defined semantically. No encoding, byte format, wire
representation or storage schema is normative, and none is defined by
this ADR. Conformance is evaluated on semantics: implementations in
any language (Python, Go, future languages), any runtime and any
storage model conform when they produce equivalent identity semantics
— the same tuple, the same stability behaviour, the same lineage
obligations, the same failure semantics — regardless of encoding
(D-8 adopts AX-8-A). This is the identity-specific instance of the
adopted cross-language conformance gates (equivalent understanding
over shared representation).

*Reasoning chain:* stable across implementations is ratified (IP-8,
E-3) → convergence doctrine requires equivalence across differing
encoding/storage/runtime (E-3) → binding conformance to semantics, not
syntax, is the only reading consistent with both → defining a
normative encoding would violate this ADR's scope constraints and
re-enter the D-1 rendering question at normative level.

### Commission Question Coverage

```text
IQ-1 → D-1   (components: {namespace, name, version})
IQ-2 → D-2   (Domain declares; authority never
              conferred; ownership by reference)
IQ-3 → D-3   (declared-tuple principle)
IQ-4 → D-4   (loud failure + lineage bridge;
              no repair obligation)
IQ-5 → D-7   (identity never transfers;
              equivalent identity reading)
IQ-6 → D-8   (semantic conformance, any
              language/storage)
```

---

## Consequences

**Benefits.**

- Every stability question raised by reorganisation (RIA-10) resolves
  by one principle instead of per-event negotiation.
- Ownership migration, family renaming and hierarchy reorganisation
  stop being identity hazards: they are identity-preserving by rule.
- References gain deterministic semantics: fail loudly when stale,
  bridge deterministically through lineage when succession is
  recorded.
- Downstream ADRs (addressability, resolution, trust, families, mesh)
  inherit a complete, bounded identity contract and can be authored
  against it without re-deriving identity.
- Federation and trust doctrine acquire their object: provenance is
  now provably *about* something — a stable, non-transferring identity.
- The identity questions a future engineer asks are answerable from
  this ADR plus ADR-0100, without programme history.

**Costs and trade-offs.**

- The lineage-bridge obligation (D-4) is a real new duty on
  identity-changing events: implementations must record succession or
  consumers lose the bridge. This is the price of forswearing repair
  obligations, and it is deliberate.
- Identity-only answers to ownership questions are explicitly given
  up: "who owns this?" always requires consulting ownership/authority
  surfaces, never identity alone.
- The retirement principle constrains future lifecycle design: any
  eventual lifecycle must treat identity as untouchable, which may
  feel restrictive to estates that expected retirement to "remove"
  declarations in a stronger sense.
- Recording the implementation's rendering divergence without fixing
  it leaves a known, visible misalignment in the reference
  implementation until alignment work is authorised — chosen over
  either silently amending doctrine or silently blessing the
  divergence.

**What is preserved.** All ratified doctrine; the grammar
`namespace/name@version`; IP-1..IP-8; the reference structure
`{ContractType, RecordId}`; loud-typed-failure validation; the
federation chain; layered trust. Nothing adopted here amends,
supersedes or reinterprets any prior decision.

**What is foreclosed.** Ownership-in-identity encodings; proactive
reference-repair obligations; identity transfer or minting across
federation boundaries; identity destruction via retirement; normative
identity encodings.

---

## Risks

- **R-1 — Observation-to-doctrine drift.** The recorded conformance
  divergence (D-1) could be misread as doctrine having changed, or the
  implementation's rendering could harden into de facto doctrine.
  Mitigation: this ADR states the divergence as an observation with an
  explicit routing to alignment work; the canonical rendering is
  restated normatively; alignment is a named follow-on, not an
  afterthought. (E-4, justified: unlabelled implementation observations
  have historically migrated into doctrine by drift in this estate.)
- **R-2 — Under-exercised lineage bridge.** D-4's mandatory lineage
  recording is architectural; without enforcement mechanics it could
  be honoured unevenly. Mitigation: the obligation is enforceable
  through the existing loud-typed-failure validation posture (an
  identity-changing event without recorded lineage is itself a
  detectable condition); enforcement mechanics are explicitly flagged
  as an implementation-impact item, not assumed.
- **R-3 — Retirement principle rigidity.** If future lifecycle work
  genuinely requires identity effects at retirement, D-6 would need
  authority revision. Mitigation: the amendment path is stated in D-6
  itself; the principle is a constraint, not an absolute.
- **R-4 — Class-list literalism.** Implementers may treat the D-3
  illustrative event list as exhaustive and improvise on unenumerated
  events. Mitigation: D-3 states the declared-tuple principle as the
  normative general rule and the list as illustration, explicitly
  anticipating unenumerated classes.

---

## Alternatives Rejected

- **Amending the grammar to `category:name@version` (AX-1-B).**
  Rejected: reopens settled doctrine; conflates the identity-scoping
  concept (namespace) with the ownership-partition concept (category)
  that adopted architecture deliberately separates (ADR-0100 Category
  2); would invalidate the ratified record downstream decisions build
  on.
- **Defining identity as the implementation contract payload
  (AX-1-C).** Rejected: couples architectural identity to an
  implementation schema including an adapter fingerprint — identity
  would change when adapter internals change, contradicting
  immutability and stability-across-implementations; effectively a
  storage layout, outside this ADR's authority.
- **Ownership encoded in identity (AX-2-B).** Rejected: couples
  identity to topology; every ownership migration becomes an
  identity-changing event — the exact instability the stability axis
  exists to prevent; contradicts namespace-not-ownership and
  identity-confers-no-authority.
- **Ownership-shaped namespaces (AX-2-C).** Rejected: reintroduces the
  coupling through ambiguity — namespace semantics become
  ownership-dependent, eroding the settled distinction without
  formally reopening it, and making conformance permanently
  ambiguous.
- **Blanket identity preservation (AX-3-B).** Rejected: breaks
  version-is-identity; version change would stop producing new
  identity, collapsing versioning semantics.
- **Blanket reconstitution (AX-3-C).** Rejected: breaks lineage
  continuity and location-independence; family renaming and ownership
  migration would mass-churn identity and references — the failure
  mode the architecture exists to prevent.
- **Proactive reference repair (AX-4-B).** Rejected: architecturally
  impossible under centrally-unallocated identity — no participant may
  hold the global reference inventory such an obligation would need to
  be enforceable; adopting it would silently abandon IP-5/IP-6.
- **Detection-only without the lineage bridge (AX-4-A).** Rejected as
  insufficient: viable on its own, but it leaves succession
  unbridged when a ratified mechanism (lineage continuity) already
  exists to provide the bridge; composing the two requires no new
  mechanism.
- **Defining issuance mechanics now (AX-5-B).** Rejected: exceeds this
  ADR's authority into implementation design; premature mechanics
  would constrain both implementations before either is aligned.
- **Silence on issuance (AX-5-C).** Rejected: leaves a catalogued open
  question unresolved and imports ambiguity into downstream ADRs.
- **Routing retirement entirely as a future concern (AX-6-B).**
  Rejected: under-delivers the commissioned stability axis; the
  retirement question's architectural core (identity vs availability)
  is decidable now with one doctrine-consistent sentence.
- **Full retirement lifecycle (AX-6-C).** Rejected: exceeds scope into
  lifecycle design; premature constraint on future mechanics.
- **Federated identity transfer or minting (AX-7-B).** Rejected:
  contradicts the adopted federation boundary — authority does not
  cross it, and identity authority resides in the declaring domain;
  a translation layer would make identity estate-relative, breaking
  global uniqueness and rendering provenance meaningless.
- **Normative identity encoding (AX-8-B).** Rejected: outside this
  ADR's authority (no transport/storage definition); would convert
  semantic conformance into format-matching, defeating
  cross-language neutrality.

---

## Follow-On Considerations

- **RegistryHub alignment.** The recorded conformance observations —
  canonical-string rendering (D-1), unversioned/un-namespaced defaults
  (D-5), and lineage-bridge enforcement readiness (D-4) — constitute
  the alignment backlog for the reference implementation. Alignment is
  future implementation activity and is not authorised by this ADR.
- **Lattice greenfield.** A from-doctrine implementation should be
  able to satisfy every decision here without reference to RegistryHub
  internals; the semantic-conformance rule (D-8) is the test.
- **Downstream ADRs.** Addressability (locator vs identity boundary),
  Resolution (regimes against fixed identity/reference structures),
  AP-M/INV-2 reconciliation, Trust & Provenance (provenance bound to
  immutable identity objects), Family Governance/Lifecycle (stability
  policy consumed), Family Federation and Mesh Participation (identity
  non-transfer consumed) each consume decisions D-1..D-8.
- **Cross-implementation validation.** Mixed-runtime federation
  validation should include an explicit equivalent-identity-reading
  check (D-7/D-8) alongside visibility, discovery, resolution,
  provenance and trust checks.
- **Future issuance.** If reservation or allocation mechanics are ever
  commissioned, they must preserve IP-5/IP-6 (D-5) and arrive by
  separate authority act.
- **Future retirement lifecycle.** Lifecycle mechanics, when
  commissioned, must treat identity as untouchable (D-6); any deviation
  is an explicit amendment of this ADR.
